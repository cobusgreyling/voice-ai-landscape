"""Find new voice AI players, score how likely they are to belong, and promote the convincing ones."""
from __future__ import annotations

import logging
import re
from datetime import timedelta

from . import classify, funding
from .http import FetchError
from .registry import GENERIC_DOMAINS, Registry
from .sources import github, hn, news, web, yc
from .util import domain_of, norm_name, parse_date, root_domain, slugify, today

log = logging.getLogger("landscape.discover")

_BAD_NAME = re.compile(
    r"^(the|a|an|this|how|why|what|new|top|best|ai|voice|report|exclusive|startup|startups|these|here|inside|"
    r"meet|is|are|why|can|will|openai|google|amazon|microsoft|apple|meta|nvidia|salesforce)\b", re.IGNORECASE)
_NOT_A_COMPANY = re.compile(r"\b(dropout|founders?|former|ex-|veteran|ceo|alumni|students?|university|researchers?)\b", re.IGNORECASE)
_PLACES = {"british", "american", "german", "french", "indian", "chinese", "japanese", "israeli", "canadian", "european", "us", "uk",
           "london", "berlin", "paris", "bengaluru", "singapore", "swedish", "dutch", "finnish", "danish", "spanish", "korean", "australian"}
FALLBACK_SEGMENT = "horizontal-voice-agents"
_SOURCE_BONUS = {"yc": 0.20, "launch-hn": 0.15, "funding": 0.20, "github": 0.15, "news": 0.05}


def plausible_name(name: str) -> bool:
    name = name.strip()
    if not (2 <= len(name) <= 40) or len(name.split()) > 4:
        return False
    if _BAD_NAME.match(name) or name.count(",") or name.count("'") > 1:
        return False
    if _NOT_A_COMPANY.search(name) or name.lower() in _PLACES:
        return False
    return bool(re.match(r"^[A-Z0-9][\w.&\- ]*$", name))


def news_candidates(queries: list[str], days: int) -> list[dict]:
    out = []
    for q in queries:
        try:
            items = news.search(q, days)
        except FetchError as exc:
            log.warning("news discovery query failed: %s", exc)
            continue
        for it in items:
            if not classify.has_voice_term(it["title"]):
                continue
            subject = funding.headline_subject(it["title"])
            if not subject or not plausible_name(subject):
                continue
            ev = None
            m = funding._FUNDING_VERB.search(it["title"])
            if m:
                amt = funding.parse_amount(it["title"][m.end():])
                if amt:
                    ev = {"amount_usd": amt, "round": (lambda r: r.group(1).title() if r else None)(funding._ROUND.search(it["title"]))}
            out.append({
                "name": subject, "description": it["title"], "website": "",
                "funding": {**ev, "link": it["link"], "date": it["date"], "title": it["title"]} if ev else None,
                "source": {"type": "funding" if ev else "news", "url": it["link"], "date": it["date"],
                           "note": f"{it['source']}: {it['title'][:110]}"},
            })
    return out


def gather(cfg: dict, tolerate=True) -> tuple[list[dict], list[str]]:
    d = cfg["discovery"]
    raw, errors = [], []
    for name, fn in (
        ("yc", lambda: yc.discover(d["yc_batches_back"])),
        ("launch-hn", lambda: hn.launches(d["hn_queries"], d["lookback_days"])),
        ("github", lambda: github.discover(d["github_queries"], d["github_min_stars"], d["lookback_days"])),
        ("news", lambda: news_candidates(d["news_queries"], d["lookback_days"])),
    ):
        try:
            found = fn()
            log.info("discovery source %s: %d raw hits", name, len(found))
            raw.extend(found)
        except Exception as exc:
            if not tolerate:
                raise
            errors.append(f"{name}: {exc}"[:200])
    return raw, errors


def resolve_websites(records: list[dict], limit: int = 40, workers: int = 6) -> int:
    """Guess homepages for funded/launched companies that have none, keeping only guesses whose page names the
    company and talks about voice. Returns the number resolved."""
    from concurrent.futures import ThreadPoolExecutor

    def attempt(rec: dict):
        base = re.sub(r"[^a-z0-9]", "", norm_name(rec["name"]) or rec["name"].lower())
        if len(base) < 3:
            return rec, None
        guesses = [f"{base}{t}" for t in (".ai", ".com", ".io", ".co", ".app", ".dev")]
        guesses += [f"{p}{base}{t}" for p in ("get", "try", "use", "hey", "meet") for t in (".com", ".ai")]
        for host in guesses:
            url = f"https://{host}"
            p = web.probe(url, rec["name"])
            if (p.get("reachable") and not p.get("blocked") and p.get("name_on_page")
                    and (p.get("voice_strong", 0) > 0 or p.get("voice_weak", 0) >= 3)):
                return rec, url
        return rec, None

    todo = [r for r in records if not r.get("website") and r.get("confidence", 0) >= 0.5][:limit]
    found = 0
    with ThreadPoolExecutor(max_workers=workers) as pool:
        for rec, url in pool.map(attempt, todo):
            if url:
                rec["website"], found = url, found + 1
    return found


def merge(raw: list[dict], registry: Registry, existing: list[dict]) -> list[dict]:
    """Fold raw hits into one record per company, preserving history from earlier runs."""
    pool: dict[str, dict] = {}
    for c in existing:
        if registry.find(c["name"], c.get("website"), c.get("github")) or registry.is_rejected(c["name"]):
            continue
        pool[norm_name(c["name"])] = c
    for hit in raw:
        name = hit["name"].strip()
        if registry.find(name, hit.get("website"), hit.get("github")) or registry.is_rejected(name):
            continue
        key = norm_name(name)
        if not key:
            continue
        rec = pool.get(key)
        if rec is None:
            rec = {"id": slugify(name), "name": name, "website": "", "description": "", "sources": [],
                   "first_seen": today().isoformat()}
            pool[key] = rec
        site = hit.get("website") or ""
        if site and root_domain(site) not in GENERIC_DOMAINS and not rec.get("website"):
            rec["website"] = site if site.startswith("http") else "https://" + site
        if hit.get("github"):
            rec["github"] = hit["github"]
        if len(hit.get("description", "")) > len(rec.get("description", "")):
            rec["description"] = hit["description"]
        if hit.get("long_description"):
            rec["long_description"] = hit["long_description"]
        if hit.get("funding") and hit["funding"]["amount_usd"] > rec.get("funding", {}).get("amount_usd", 0):
            rec["funding"] = hit["funding"]
        src = hit["source"]
        if not any(s["url"] == src["url"] for s in rec["sources"]):
            rec["sources"].append(src)
        rec["last_seen"] = today().isoformat()
    return list(pool.values())


def score_candidate(rec: dict, probe: dict | None = None) -> dict:
    text = " ".join(filter(None, [rec["name"], rec.get("description"), rec.get("long_description"),
                                  " ".join(s.get("note", "") for s in rec["sources"])]))
    relevance = classify.voice_relevance(text)
    seg, seg_conf, ranked = classify.classify(text)
    if seg is None and relevance >= 0.6:
        seg = FALLBACK_SEGMENT
    types = {s["type"] for s in rec["sources"]}
    if rec.get("github") and not any(s["type"] == "github" and s.get("stars", 0) > 0 for s in rec["sources"]):
        types.discard("github")
    conf = 0.40 * relevance + sum(_SOURCE_BONUS[t] for t in types) + 0.10 * min(max(len(types) - 1, 0), 2)
    if seg:
        conf += 0.05
    web_ok = False
    if probe and probe.get("reachable") and not probe.get("blocked"):
        if probe.get("voice_strong", 0) > 0 or probe.get("voice_weak", 0) >= 3:
            conf += 0.15
            web_ok = True
        if probe.get("name_on_page") is False:
            conf -= 0.10
    rec["relevance"] = round(relevance, 2)
    rec["confidence"] = round(max(0.0, min(1.0, conf)), 2)
    rec["segment_guess"] = seg
    rec["web_verified"] = web_ok
    rec["signals"] = sorted(types)
    rec["kind"] = "oss" if types == {"github"} else "startup"
    if rec["kind"] == "oss":
        rec["confidence"] = round(max(0.0, rec["confidence"] - 0.08), 2)
    return rec


def run(cfg: dict, companies: list[dict], candidates: list[dict], rejected: list[dict], *, promote: bool = True,
        offline_raw: list[dict] | None = None) -> dict:
    """Return {'candidates': [...], 'promoted': [...], 'dropped': [...], 'errors': [...]}."""
    d = cfg["discovery"]
    registry = Registry(companies, rejected)
    raw, errors = ([], []) if offline_raw is not None else gather(cfg)
    raw = (offline_raw or []) + raw
    records = merge(raw, registry, candidates)

    for rec in records:
        score_candidate(rec)
    resolve_websites(sorted(records, key=lambda r: -r["confidence"]))
    # Verify websites for the plausible ones; this is the expensive step so only do it where it can matter.
    for rec in sorted(records, key=lambda r: -r["confidence"])[: d["enrich_top_n"]]:
        if rec.get("website") and rec["confidence"] >= d["min_keep_confidence"]:
            probe = web.probe(rec["website"], rec["name"])
            rec["probe"] = {k: probe.get(k) for k in ("reachable", "voice_strong", "voice_weak", "name_on_page", "title")}
            score_candidate(rec, probe)

    cutoff = today() - timedelta(days=d["stale_days"])
    kept, dropped = [], []
    for rec in records:
        seen = parse_date(rec.get("last_seen")) or today()
        relevant = classify.voice_relevance(rec["name"] + " " + rec.get("description", "")) > 0
        if rec["confidence"] < d["min_keep_confidence"] or seen < cutoff or not relevant:
            dropped.append(rec)
        else:
            rec["sources"] = sorted(rec["sources"], key=lambda s: s.get("date") or "", reverse=True)[:6]
            kept.append(rec)

    promoted = []
    if promote:
        for rec in list(kept):
            strong_source = bool({"yc", "funding", "launch-hn"} & set(rec["signals"])) or len(rec["signals"]) >= 2
            if (rec["confidence"] >= d["promote_confidence"] and rec["segment_guess"] and strong_source
                    and (rec["web_verified"] or not d["promote_requires_website"])
                    and rec.get("website")):
                promoted.append(rec)
                kept.remove(rec)
    return {"candidates": kept, "promoted": promoted, "dropped": dropped, "errors": errors}


def to_company(rec: dict) -> dict:
    c = {
        "id": rec["id"], "name": rec["name"], "website": rec.get("website", ""), "kind": rec.get("kind", "startup"),
        "segments": [rec["segment_guess"]] if rec.get("segment_guess") else [],
    }
    if rec.get("github"):
        c["github"] = rec["github"]
    c.update({"hot": False, "maps": [], "auto": True, "added": today().isoformat(),
              "note": f"Auto-discovered ({', '.join(rec.get('signals', []))}): {rec.get('description', '')[:140]}"})
    return c

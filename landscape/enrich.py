"""Collect market signals (press, HN, GitHub, web, funding) for tracked companies and candidates."""
from __future__ import annotations

import logging
import re
import threading
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import datetime, timedelta, timezone

from . import classify, funding
from .http import FetchError
from .sources import github, hn, news, web
from .util import contains_name, now_iso

log = logging.getLogger("landscape.enrich")

ALL_SOURCES = ("news", "funding", "hn", "github", "web")
FUNDING_KINDS = {"startup", "scaleup", "oss"}
FUNDING_VERSION = 3   # bump when the extractor changes so stale events are not carried forward


def match_terms(entity: dict) -> list[str]:
    terms = entity.get("match") or [entity["name"], *entity.get("aliases", [])]
    seen, out = set(), []
    for t in terms:
        if t.lower() not in seen:
            seen.add(t.lower())
            out.append(t)
    return out


def is_distinctive(term: str) -> bool:
    return " " in term or "." in term or bool(re.search(r"\d", term)) or bool(re.search(r"[a-z][A-Z]", term))


class _Breaker:
    """Stop hammering a source that is rate limiting us; carry old signals forward instead."""

    def __init__(self, limit: int = 8):
        self.limit, self.fails, self.lock = limit, 0, threading.Lock()

    @property
    def open(self) -> bool:
        return self.fails >= self.limit

    def record(self, ok: bool) -> None:
        with self.lock:
            self.fails = 0 if ok else self.fails + 1


def is_fresh(block: dict | None, max_age_hours: float, now: datetime | None = None) -> bool:
    """True when a stored signal block was fetched within `max_age_hours` (0 means always refetch)."""
    if not block or not max_age_hours or not block.get("fetched_at"):
        return False
    try:
        fetched = datetime.fromisoformat(block["fetched_at"])
    except ValueError:
        return False
    return (now or datetime.now(timezone.utc)) - fetched < timedelta(hours=max_age_hours)


def enrich_entity(entity: dict, previous: dict, sources: set[str], breakers: dict[str, _Breaker],
                  refresh: dict[str, float] | None = None) -> tuple[dict, list[str]]:
    """Fetch the requested signal sources. Sources whose stored block is younger than `refresh[source]` hours are reused."""
    sig = dict(previous or {})
    errors: list[str] = []
    terms = match_terms(entity)
    refresh = refresh or {}

    def due(source: str, key: str | None = None) -> bool:
        block = sig.get(key or source)
        if key == "funding" and block and block.get("v") != FUNDING_VERSION:
            return True
        return source in sources and not is_fresh(block, refresh.get(source, 0))

    def guarded(name, fn):
        br = breakers[name]
        if br.open:
            errors.append(f"{name}: skipped (source rate-limited)")
            return None
        try:
            out = fn()
            br.record(True)
            return out
        except (FetchError, ValueError, KeyError) as exc:
            br.record(False)
            errors.append(f"{name}: {exc}"[:200])
            return None

    if due("news"):
        items = guarded("news", lambda: news.company_mentions(terms, 90))
        if items is not None:
            block = news.summarize(items)
            block["fetched_at"] = now_iso()
            sig["news"] = block

    if "funding" in sources and entity.get("kind", "startup") in FUNDING_KINDS and due("funding", "funding"):
        def run_funding():
            q = "(" + " OR ".join(f'"{t}"' for t in terms[:3]) + ") (raises OR raised OR funding OR \"Series A\" OR seed OR \"Series B\")"
            items = news.search(q, 540)
            events = []
            for it in items:
                ev = funding.funding_event(it["title"], terms)
                if not ev:
                    continue
                subject_terms = [t for t in terms if contains_name(it["title"], t)]
                if not (classify.has_voice_term(it["title"]) or any(is_distinctive(t) for t in subject_terms)):
                    continue
                events.append({**ev, "title": it["title"], "link": it["link"], "date": it["date"], "source": it["source"]})
            return events
        found = guarded("funding", run_funding)
        if found is not None:
            prev = sig.get("funding", {})
            merged = {e["link"]: e for e in prev.get("events", [])} if prev.get("v") == FUNDING_VERSION else {}
            for e in found:
                merged[e["link"]] = e
            events = funding.dedupe_events(list(merged.values()))[:12]
            sig["funding"] = {"events": events, "fetched_at": now_iso(), "v": FUNDING_VERSION}

    if due("hn"):
        block = guarded("hn", lambda: hn.company_attention(terms, entity.get("website"), 90))
        if block is not None:
            block["fetched_at"] = now_iso()
            sig["hn"] = block

    if entity.get("github") and due("github"):
        block = guarded("github", lambda: github.org_stats(entity["github"]))
        if block is not None:
            block["fetched_at"] = now_iso()
            sig["github"] = block

    if entity.get("website") and due("web"):
        block = web.probe(entity["website"], entity["name"])
        block["fetched_at"] = now_iso()
        if block.get("reachable") or not sig.get("web", {}).get("reachable"):
            sig["web"] = block
        else:
            errors.append(f"web: unreachable this run ({block.get('error', '')})")

    sig["updated"] = now_iso()
    return sig, errors


def enrich_all(entities: list[dict], signals: dict, sources: set[str] | None = None, workers: int = 6,
               progress=None, refresh: dict[str, float] | None = None) -> tuple[dict, dict[str, list[str]]]:
    sources = sources or set(ALL_SOURCES)
    breakers = {s: _Breaker() for s in ALL_SOURCES}
    out = dict(signals)
    problems: dict[str, list[str]] = {}
    done = 0
    with ThreadPoolExecutor(max_workers=workers) as pool:
        futures = {pool.submit(enrich_entity, e, signals.get(e["id"], {}), sources, breakers, refresh): e for e in entities}
        for fut in as_completed(futures):
            ent = futures[fut]
            try:
                sig, errs = fut.result()
            except Exception as exc:  # one bad entity must never abort the run
                log.exception("enrich failed for %s", ent["id"])
                problems[ent["id"]] = [f"fatal: {exc}"]
                continue
            out[ent["id"]] = sig
            if errs:
                problems[ent["id"]] = errs
            done += 1
            if progress:
                progress(done, len(entities), ent["name"])
    return out, problems

"""Transparent scoring and ranking. Every weight lives in data/scoring.yaml."""
from __future__ import annotations

import math
from datetime import date, timedelta

from .util import parse_date, today

KIND_LABEL = {
    "bigtech": "Big tech", "modellab": "Model lab", "incumbent": "Incumbent",
    "scaleup": "Scale-up", "startup": "Startup", "oss": "Open source",
}


def _log_scale(value: float, cap: float) -> float:
    return min(1.0, math.log1p(max(value, 0)) / math.log1p(cap))


def funding_amount(company: dict, sig: dict, as_of: date) -> tuple[float | None, dict | None]:
    """Largest round on record (manual override wins) and the evidence for it."""
    best, evidence = None, None
    if company.get("funding_usd"):
        best, evidence = float(company["funding_usd"]), {"title": company.get("funding_note", "Curated value"), "link": None, "date": None}
    cutoff = as_of - timedelta(days=730)
    for ev in sig.get("funding", {}).get("events", []):
        d = parse_date(ev.get("date"))
        if d and d >= cutoff and (best is None or ev["amount_usd"] > best):
            best, evidence = ev["amount_usd"], ev
    return best, evidence


def components(company: dict, sig: dict, cfg: dict, as_of: date) -> dict[str, float | None]:
    caps, kind = cfg["caps"], company.get("kind", "startup")
    comp: dict[str, float | None] = {}

    n = sig.get("news")
    if n:
        mix = cfg["news_mix"]
        comp["momentum_news"] = (mix["d30"] * _log_scale(n["mentions_30d"], caps["news_30d"])
                                 + mix["d90"] * _log_scale(n["mentions_90d"], caps["news_90d"]))
    else:
        comp["momentum_news"] = None

    h = sig.get("hn")
    comp["momentum_hn"] = _log_scale(h["points_90d"], caps["hn_points_90d"]) if h else None

    g = sig.get("github")
    if g:
        pushed = parse_date(g.get("last_push"))
        age = (as_of - pushed).days if pushed else 9999
        recency = 1.0 if age <= 30 else 0.5 if age <= 90 else 0.15 if age <= 365 else 0.0
        comp["open_source"] = 0.7 * _log_scale(g["stars"], caps["github_stars"]) + 0.3 * recency
    else:
        comp["open_source"] = None

    if kind in cfg["funding_applies_to"]:
        amount, _ = funding_amount(company, sig, as_of)
        if amount:
            lo, hi = math.log10(caps["funding_floor_usd"]), math.log10(caps["funding_ceiling_usd"])
            comp["funding"] = max(0.0, min(1.0, (math.log10(max(amount, 1)) - lo) / (hi - lo)))
        else:
            comp["funding"] = None
    else:
        comp["funding"] = None

    cc = cfg["consensus"]
    analyst_maps = [m for m in company.get("maps", []) if m != "maintainers"]
    extra_segments = min(max(len(company.get("segments", [])) - 1, 0), cc["max_extra_segments"])
    comp["consensus"] = min(1.0, cc["base"] + cc["per_extra_map"] * max(len(analyst_maps) - 1, 0)
                            + (cc["hot_flag"] if company.get("hot") else 0.0)
                            + cc["per_extra_segment"] * extra_segments) if analyst_maps or company.get("hot") else cc["base"] * 0.5

    comp["scale"] = cfg["kind_prior"].get(kind, 0.25)

    w = sig.get("web")
    if w and company.get("website"):
        pe = 0.4 if w.get("reachable") else 0.0
        if w.get("voice_strong", 0) > 0:
            pe += 0.3
        elif w.get("voice_weak", 0) >= 3:
            pe += 0.15
        pe += 0.1 * sum(1 for k in ("has_pricing", "has_docs", "has_careers") if w.get(k))
        comp["product_evidence"] = min(1.0, pe)
    else:
        comp["product_evidence"] = None
    return comp


def composite(comp: dict[str, float | None], weights: dict[str, float]) -> tuple[float, float]:
    used = {k: w for k, w in weights.items() if comp.get(k) is not None}
    total = sum(used.values())
    if not total:
        return 0.0, 0.0
    score = sum(weights[k] * comp[k] for k in used) / total * 100
    coverage = total / sum(weights.values())
    return round(score, 1), round(coverage, 2)


def score_all(companies: list[dict], signals: dict, cfg: dict, previous: dict | None = None,
              as_of: date | None = None) -> list[dict]:
    """Return one record per company with score, components, ranks, tier and rank movement."""
    as_of = as_of or today()
    previous = previous or {}
    prev_rows = previous.get("companies", {})
    rows = []
    for c in companies:
        sig = signals.get(c["id"], {})
        comp = components(c, sig, cfg, as_of)
        score, coverage = composite(comp, cfg["weights"])
        amount, ev = funding_amount(c, sig, as_of)
        rows.append({"id": c["id"], "score": score, "coverage": coverage, "components": {k: (round(v, 3) if v is not None else None) for k, v in comp.items()},
                     "funding_usd": amount, "funding_evidence": ev})
    rows.sort(key=lambda r: (-r["score"], r["id"]))
    n = len(rows)
    t = cfg["tiers"]
    for i, r in enumerate(rows, 1):
        r["rank"] = i
        pct = i / n
        r["tier"] = "Leader" if pct <= t["leader"] else "Contender" if pct <= t["contender"] else "Emerging" if pct <= t["emerging"] else "Watch"
        prev = prev_rows.get(r["id"])
        r["new"] = bool(prev_rows) and prev is None
        r["rank_change"] = (prev["rank"] - i) if prev else 0
        r["score_change"] = round(r["score"] - prev["score"], 1) if prev else 0.0
    by_id = {c["id"]: c for c in companies}
    seg_members: dict[str, list[dict]] = {}
    for r in rows:
        for s in by_id[r["id"]].get("segments", []):
            seg_members.setdefault(s, []).append(r)
    for s, members in seg_members.items():
        for i, r in enumerate(sorted(members, key=lambda r: (-r["score"], r["id"])), 1):
            r.setdefault("segment_rank", {})[s] = i
    return rows


def segment_stats(companies: list[dict], rows: list[dict], signals: dict, taxonomy: dict, cfg: dict,
                  as_of: date | None = None) -> list[dict]:
    as_of = as_of or today()
    by_row = {r["id"]: r for r in rows}
    cutoff = as_of - timedelta(days=730)
    stats = []
    for seg in taxonomy["segments"]:
        members = [c for c in companies if seg["id"] in c.get("segments", [])]
        if not members:
            continue
        scores = sorted((by_row[c["id"]]["score"] for c in members), reverse=True)
        news30 = sum(signals.get(c["id"], {}).get("news", {}).get("mentions_30d", 0) for c in members)
        fund = 0.0
        for c in members:
            for ev in signals.get(c["id"], {}).get("funding", {}).get("events", []):
                d = parse_date(ev.get("date"))
                if d and d >= cutoff:
                    fund += ev["amount_usd"]
        stats.append({
            "id": seg["id"], "name": seg["name"], "layer": seg["layer"], "companies": len(members),
            "hot": sum(1 for c in members if c.get("hot")),
            "top_score": scores[0], "avg_top5": round(sum(scores[:5]) / min(5, len(scores)), 1),
            "news_30d": news30, "funding_24m_usd": fund,
            "leaders": [c["id"] for c in sorted(members, key=lambda c: by_row[c["id"]]["rank"])[:3]],
        })
    if stats:
        mx_news = max(s["news_30d"] for s in stats) or 1
        mx_fund = max(s["funding_24m_usd"] for s in stats) or 1
        w = cfg["segments"]
        for s in stats:
            s["heat"] = round(100 * (w["heat_news_weight"] * math.sqrt(s["news_30d"] / mx_news)
                                     + w["heat_funding_weight"] * math.sqrt(s["funding_24m_usd"] / mx_fund)), 1)
        heats = sorted(s["heat"] for s in stats)
        sizes = sorted(s["companies"] for s in stats)
        med_heat, med_size = heats[len(heats) // 2], sizes[len(sizes) // 2]
        for s in stats:
            hot, crowded = s["heat"] >= max(med_heat, w["min_hot_heat"]), s["companies"] > med_size
            s["quadrant"] = ("Hot and crowded" if hot and crowded else "Hot and open" if hot
                             else "Mature and crowded" if crowded else "Quiet")
    return sorted(stats, key=lambda s: -s["heat"])

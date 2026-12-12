"""Assemble everything a renderer needs into one JSON-serialisable dict."""
from __future__ import annotations

from datetime import date, timedelta

from . import score as scoring
from .util import now_iso, parse_date


def build(companies: list[dict], candidates: list[dict], signals: dict, rows: list[dict], seg_stats: list[dict],
          taxonomy: dict, cfg: dict, cand_rows: dict[str, dict], day: date, new_funding: list[dict]) -> dict:
    by_row = {r["id"]: r for r in rows}
    seg_names = {s["id"]: s["name"] for s in taxonomy["segments"]}
    out_companies = []
    for c in companies:
        sig, r = signals.get(c["id"], {}), by_row[c["id"]]
        news = sig.get("news", {})
        ev = r.get("funding_evidence")
        web = sig.get("web", {})
        out_companies.append({
            "id": c["id"], "name": c["name"], "website": c.get("website") or "", "kind": c.get("kind", "startup"),
            "kind_label": scoring.KIND_LABEL.get(c.get("kind", "startup"), "Startup"),
            "segments": c.get("segments", []), "segment_names": [seg_names.get(s, s) for s in c.get("segments", [])],
            "hot": bool(c.get("hot")), "maps": c.get("maps", []), "auto": bool(c.get("auto")),
            "products": c.get("products", []), "note": c.get("note"), "github": c.get("github"),
            "score": r["score"], "rank": r["rank"], "tier": r["tier"], "coverage": r["coverage"],
            "rank_change": r["rank_change"], "score_change": r["score_change"], "new": r["new"],
            "components": r["components"], "segment_rank": r.get("segment_rank", {}),
            "news_30d": news.get("mentions_30d"), "news_90d": news.get("mentions_90d"),
            "news_latest": news.get("latest", [])[:3],
            "hn_points": sig.get("hn", {}).get("points_90d"), "hn_top": sig.get("hn", {}).get("top", [])[:2],
            "gh_stars": sig.get("github", {}).get("stars"), "gh_last_push": sig.get("github", {}).get("last_push"),
            "gh_top": sig.get("github", {}).get("top_repos", [])[:3],
            "funding_usd": r["funding_usd"],
            "funding": {"title": ev.get("title"), "link": ev.get("link"), "date": ev.get("date"), "round": ev.get("round")} if ev else None,
            "web": {"reachable": web.get("reachable"), "title": web.get("title"), "description": web.get("description"),
                    "pricing": web.get("has_pricing"), "docs": web.get("has_docs"), "careers": web.get("has_careers")} if web else None,
        })
    out_companies.sort(key=lambda c: c["rank"])

    out_cands = []
    for c in candidates:
        r = cand_rows.get(c["id"], {})
        out_cands.append({
            "id": c["id"], "name": c["name"], "website": c.get("website", ""), "description": c.get("description", ""),
            "confidence": c.get("confidence", 0), "segment": c.get("segment_guess"),
            "segment_name": seg_names.get(c.get("segment_guess") or "", None), "signals": c.get("signals", []),
            "kind": c.get("kind", "startup"), "first_seen": c.get("first_seen"), "last_seen": c.get("last_seen"),
            "sources": c.get("sources", [])[:4], "funding": c.get("funding"),
            "score": r.get("score"), "watch_score": round(0.6 * c.get("confidence", 0) * 100 + 0.4 * (r.get("score") or 0), 1),
        })
    out_cands.sort(key=lambda c: -c["watch_score"])

    cutoff = day - timedelta(days=150)
    recent = []
    for c in out_companies:
        for ev in signals.get(c["id"], {}).get("funding", {}).get("events", []):
            d = parse_date(ev["date"])
            if d and d >= cutoff:
                recent.append({"name": c["name"], "tracked": True, "amount_usd": ev["amount_usd"], "round": ev.get("round"),
                               "date": ev["date"], "title": ev["title"], "link": ev["link"], "segment": (c["segment_names"] or [""])[0]})
    for c in out_cands:
        f = c.get("funding")
        if f and parse_date(f.get("date")) and parse_date(f["date"]) >= cutoff:
            recent.append({"name": c["name"], "tracked": False, "amount_usd": f["amount_usd"], "round": f.get("round"),
                           "date": f["date"], "title": f.get("title", ""), "link": f.get("link"), "segment": c.get("segment_name") or ""})
    recent.sort(key=lambda e: e["date"], reverse=True)

    movers_up = sorted((c for c in out_companies if c["rank_change"] > 0), key=lambda c: -c["rank_change"])[:8]
    movers_down = sorted((c for c in out_companies if c["rank_change"] < 0), key=lambda c: c["rank_change"])[:8]
    analyst_maps = sorted({m for c in companies for m in c.get("maps", []) if m != "maintainers"})
    return {
        "generated": now_iso(), "date": day.isoformat(),
        "stats": {
            "companies": len(out_companies), "segments": len(seg_stats), "hot": sum(1 for c in out_companies if c["hot"]),
            "auto_discovered": sum(1 for c in out_companies if c["auto"]), "candidates": len(out_cands),
            "on_both_maps": sum(1 for c in out_companies if len([m for m in c["maps"] if m != "maintainers"]) >= 2),
            "detected_funding_24m_usd": sum(s["funding_24m_usd"] for s in seg_stats),
            "maps": analyst_maps,
        },
        "layers": taxonomy["layers"], "segments": seg_stats,
        "segment_meta": {s["id"]: {"name": s["name"], "layer": s["layer"], "description": s["description"]} for s in taxonomy["segments"]},
        "companies": out_companies, "candidates": out_cands, "recent_funding": recent,
        "movers": {"up": movers_up, "down": movers_down, "new": [c for c in out_companies if c["new"]],
                   "new_funding": new_funding},
        "weights": cfg["weights"],
    }

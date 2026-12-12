"""Render the bundle into README sections, the full landscape document, CSV/JSON exports and the web app data."""
from __future__ import annotations

import csv
import json
import re

from . import paths, store
from .fmt import arrow, link, md, money

MARK = "<!-- landscape:{name}:{edge} -->"


def _replace_block(text: str, name: str, body: str) -> str:
    start, end = MARK.format(name=name, edge="start"), MARK.format(name=name, edge="end")
    pattern = re.compile(re.escape(start) + r".*?" + re.escape(end), re.DOTALL)
    block = f"{start}\n{body.strip()}\n{end}"
    if pattern.search(text):
        return pattern.sub(lambda _: block, text)
    return text + "\n" + block + "\n"


def _top_segments(c: dict, n: int = 2) -> str:
    names = c["segment_names"][:n]
    extra = len(c["segment_names"]) - n
    return ", ".join(names) + (f" +{extra}" if extra > 0 else "")


def leaderboard_md(b: dict, n: int = 25, kinds: set[str] | None = None) -> str:
    lines = ["| # | Δ | Company | Type | Segments | Score | Tier | Press 30d | Largest round |",
             "|--:|:-:|---|---|---|--:|---|--:|--:|"]
    rows = [c for c in b["companies"] if not kinds or c["kind"] in kinds][:n]
    for c in rows:
        name = link(c["name"], c["website"]) + (" 🔥" if c["hot"] else "")
        lines.append(f"| {c['rank']} | {arrow(c['rank_change'], c['new'])} | {name} | {c['kind_label']} | {md(_top_segments(c))} "
                     f"| **{c['score']:.1f}** | {c['tier']} | {c['news_30d'] if c['news_30d'] is not None else '–'} | {money(c['funding_usd'])} |")
    return "\n".join(lines)


def rising_md(b: dict, n: int = 20) -> str:
    return leaderboard_md(b, n, {"startup", "scaleup", "oss"})


def segments_md(b: dict) -> str:
    names = {c["id"]: c["name"] for c in b["companies"]}
    lines = ["| Segment | Layer | Cos. | 🔥 | Press 30d | Funding detected (24m) | Heat | Position | Current leaders |",
             "|---|---|--:|--:|--:|--:|--:|---|---|"]
    for s in b["segments"]:
        lines.append(f"| {md(s['name'])} | {s['layer'].title()} | {s['companies']} | {s['hot']} | {s['news_30d']} | "
                     f"{money(s['funding_24m_usd'])} | {s['heat']:.0f} | {s['quadrant']} | {', '.join(names[i] for i in s['leaders'])} |")
    return "\n".join(lines)


def watchlist_md(b: dict, n: int = 15) -> str:
    if not b["candidates"]:
        return "_No candidates in the queue yet. Run `python -m landscape discover`._"
    lines = ["| Candidate | Likely segment | Confidence | Evidence | Latest evidence |", "|---|---|--:|---|---|"]
    for c in b["candidates"][:n]:
        src = c["sources"][0] if c["sources"] else {}
        ev = link(md(src.get("note", ""))[:90], src.get("url")) if src else ""
        lines.append(f"| {link(c['name'], c['website'])} | {md(c['segment_name'] or 'unclassified')} | {c['confidence']:.2f} | "
                     f"{', '.join(c['signals'])} | {ev} |")
    return "\n".join(lines)


def funding_md(b: dict, n: int = 15) -> str:
    if not b["recent_funding"]:
        return "_No funding headlines detected yet._"
    lines = ["| Date | Company | Amount | Round | Segment | Source |", "|---|---|--:|---|---|---|"]
    for e in b["recent_funding"][:n]:
        name = md(e["name"]) + ("" if e["tracked"] else " ✦")
        lines.append(f"| {e['date']} | {name} | {money(e['amount_usd'])} | {e.get('round') or '–'} | {md(e['segment'])} | "
                     f"{link(md(e['title'])[:60].rstrip() + ('…' if len(e['title']) > 60 else ''), e['link'])} |")
    return "\n".join(lines) + "\n\n✦ = not yet on the main ranking (watchlist)."


def movers_md(b: dict) -> str:
    m = b["movers"]
    if not (m["up"] or m["down"] or m["new"] or m["new_funding"]):
        return "_First run: movers appear after the next update._"
    parts = []
    if m["new"]:
        parts.append("**New to the ranking:** " + ", ".join(f"{c['name']} (#{c['rank']})" for c in m["new"][:10]))
    if m["up"]:
        parts.append("**Climbing:** " + ", ".join(f"{c['name']} ▲{c['rank_change']}" for c in m["up"][:6]))
    if m["down"]:
        parts.append("**Slipping:** " + ", ".join(f"{c['name']} ▼{-c['rank_change']}" for c in m["down"][:6]))
    if m["new_funding"]:
        parts.append("**New funding signals:** " + "; ".join(
            f"{e['name']} {money(e['amount_usd'])}{' ' + e['round'] if e.get('round') else ''}" for e in m["new_funding"][:6]))
    return "\n\n".join(parts)


def stats_md(b: dict) -> str:
    s = b["stats"]
    return (f"**{s['companies']} companies** across **{s['segments']} segments** · {s['hot']} flagged hot by analysts · "
            f"{s['on_both_maps']} on both source maps · {s['auto_discovered']} auto-discovered · {s['candidates']} candidates on the watchlist · "
            f"{money(s['detected_funding_24m_usd'])} of funding detected in 24 months · last updated **{b['date']}**")


def full_landscape_md(b: dict) -> str:
    out = [f"# Full landscape\n\n_{stats_md(b)}_\n\nCompanies are ranked within each segment by composite score "
           "(see [methodology](docs/METHODOLOGY.md)). 🔥 = flagged hot by an analyst map. Δ is movement in overall rank since the previous run.\n"]
    comp_by_seg: dict[str, list[dict]] = {}
    for c in b["companies"]:
        for sid in c["segments"]:
            comp_by_seg.setdefault(sid, []).append(c)
    stats = {s["id"]: s for s in b["segments"]}
    for layer in b["layers"]:
        out.append(f"\n## {layer['name']}\n\n_{layer['description']}_\n")
        for sid, meta in b["segment_meta"].items():
            if meta["layer"] != layer["id"] or sid not in comp_by_seg:
                continue
            st = stats[sid]
            out.append(f"\n### {meta['name']}\n\n{meta['description']}  \n"
                       f"_{st['companies']} companies · {st['news_30d']} press mentions in 30d · "
                       f"{money(st['funding_24m_usd'])} funding detected (24m) · {st['quadrant']}_\n")
            out.append("| # | Company | Type | Overall | Score | Tier | Press 30d | Largest round | Maps |")
            out.append("|--:|---|---|--:|--:|---|--:|--:|--:|")
            for c in sorted(comp_by_seg[sid], key=lambda c: c["segment_rank"][sid]):
                maps = len([m for m in c["maps"] if m != "maintainers"])
                out.append(f"| {c['segment_rank'][sid]} | {link(c['name'], c['website'])}{' 🔥' if c['hot'] else ''}{' ✦' if c['auto'] else ''} | {c['kind_label']} | "
                           f"#{c['rank']} {arrow(c['rank_change'], c['new'])} | **{c['score']:.1f}** | {c['tier']} | "
                           f"{c['news_30d'] if c['news_30d'] is not None else '–'} | {money(c['funding_usd'])} | {maps or '–'} |")
    out.append("\n✦ = discovered automatically and not yet on an analyst map.\n")
    return "\n".join(out) + "\n"


def write_csv(b: dict) -> None:
    paths.EXPORTS.mkdir(parents=True, exist_ok=True)
    cols = ["rank", "name", "score", "tier", "kind", "segments", "hot", "maps", "website", "news_30d", "news_90d",
            "funding_usd", "hn_points", "gh_stars", "rank_change", "id"]
    with (paths.EXPORTS / "companies.csv").open("w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh)
        w.writerow(cols)
        for c in b["companies"]:
            w.writerow([";".join(c[k]) if isinstance(c[k], list) else ("" if c[k] is None else c[k]) for k in cols])
    cols = ["name", "confidence", "segment", "signals", "website", "first_seen", "last_seen", "description"]
    with (paths.EXPORTS / "candidates.csv").open("w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh)
        w.writerow(cols)
        for c in b["candidates"]:
            w.writerow([";".join(c[k]) if isinstance(c[k], list) else ("" if c[k] is None else c[k]) for k in cols])


def write_all(b: dict) -> None:
    store.dump_json(paths.DOCS / "data" / "landscape.json", b, indent=None)
    (paths.DOCS / "data.js").write_text("window.LANDSCAPE = " + json.dumps(b, ensure_ascii=False, separators=(",", ":")) + ";\n", encoding="utf-8")
    write_csv(b)
    (paths.ROOT / "LANDSCAPE.md").write_text(full_landscape_md(b), encoding="utf-8")
    readme = paths.ROOT / "README.md"
    if readme.exists():
        text = readme.read_text(encoding="utf-8")
        for name, body in (("stats", stats_md(b)), ("leaderboard", leaderboard_md(b)), ("rising", rising_md(b)), ("segments", segments_md(b)),
                           ("watchlist", watchlist_md(b)), ("funding", funding_md(b)), ("movers", movers_md(b))):
            text = _replace_block(text, name, body)
        readme.write_text(text, encoding="utf-8")

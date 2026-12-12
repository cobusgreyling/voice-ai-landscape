"""Human-readable run report written to reports/YYYY-MM-DD.md."""
from __future__ import annotations

from . import paths
from .fmt import arrow, link, md, money


def write(b: dict, disc: dict | None, problems: dict[str, list[str]], source_errors: list[str], missing_sites: list[str]) -> str:
    L = [f"# Landscape update, {b['date']}\n", f"_Generated {b['generated']}_\n"]
    s = b["stats"]
    L.append(f"**{s['companies']}** tracked companies · **{s['candidates']}** candidates · "
             f"**{money(s['detected_funding_24m_usd'])}** funding detected in the last 24 months.\n")
    m = b["movers"]
    if disc:
        L.append("## Discovery\n")
        L.append(f"- Promoted into the ranking: {', '.join(link(r['name'], r.get('website')) for r in disc['promoted']) or 'none'}")
        L.append(f"- New on the watchlist: {len([c for c in disc['candidates'] if c.get('first_seen') == b['date']])}")
        L.append(f"- Dropped as low confidence or stale: {len(disc['dropped'])}\n")
        if disc["promoted"]:
            L.append("| Promoted | Segment | Confidence | Why |\n|---|---|--:|---|")
            for r in disc["promoted"]:
                L.append(f"| {link(r['name'], r.get('website'))} | {r.get('segment_guess')} | {r['confidence']:.2f} | {md(', '.join(r['signals']))}: {md(r.get('description', ''))[:100]} |")
            L.append("")
    L.append("## Movement\n")
    if m["new"]:
        L.append("**New entrants:** " + ", ".join(f"{c['name']} (#{c['rank']})" for c in m["new"]) + "\n")
    if m["up"]:
        L.append("**Biggest climbers**\n")
        L += [f"- {c['name']} {arrow(c['rank_change'])} to #{c['rank']} (score {c['score']:.1f}, {c['score_change']:+.1f})" for c in m["up"]]
        L.append("")
    if m["down"]:
        L.append("**Biggest decliners**\n")
        L += [f"- {c['name']} {arrow(c['rank_change'])} to #{c['rank']} (score {c['score']:.1f}, {c['score_change']:+.1f})" for c in m["down"]]
        L.append("")
    if m["new_funding"]:
        L.append("## New funding signals\n")
        L += [f"- {e['name']}: {money(e['amount_usd'])} {e.get('round') or ''} — [{md(e['title'])}]({e['link']}) ({e['date']})" for e in m["new_funding"]]
        L.append("")
    L.append("## Top 10\n")
    L.append("| # | Company | Score | Tier |\n|--:|---|--:|---|")
    L += [f"| {c['rank']} | {c['name']} | {c['score']:.1f} | {c['tier']} |" for c in b["companies"][:10]]
    L.append("\n## Data quality\n")
    L.append(f"- Companies without a website on file ({len(missing_sites)}): {', '.join(missing_sites) or 'none'}")
    if source_errors:
        L.append("- Source errors this run:")
        L += [f"  - {e}" for e in source_errors]
    if problems:
        L.append(f"- {len(problems)} companies had a signal source fail; previous values were carried forward:")
        for cid, errs in sorted(problems.items())[:25]:
            L.append(f"  - `{cid}`: {'; '.join(errs)[:160]}")
        if len(problems) > 25:
            L.append(f"  - … and {len(problems) - 25} more")
    text = "\n".join(L) + "\n"
    paths.REPORTS.mkdir(exist_ok=True)
    (paths.REPORTS / f"{b['date']}.md").write_text(text, encoding="utf-8")
    (paths.REPORTS / "LATEST.md").write_text(text, encoding="utf-8")
    return text

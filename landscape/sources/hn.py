"""Hacker News via Algolia: developer attention and 'Launch HN' discovery."""
from __future__ import annotations

import re
import time
from urllib.parse import quote_plus

from .. import classify
from ..http import fetch_json
from ..util import contains_name, domain_of

BASE = "https://hn.algolia.com/api/v1/search?query={q}&tags=story&numericFilters=created_at_i>{since}&hitsPerPage=40"
_LAUNCH = re.compile(r"^(?:Launch|Show) HN:\s*(?P<name>.+?)\s*(?:\((?P<yc>YC [^)]+)\))?\s*[–—-]\s*(?P<desc>.+)$")


def search(query: str, days: int = 90) -> list[dict]:
    since = int(time.time()) - days * 86400
    data = fetch_json(BASE.format(q=quote_plus(query), since=since))
    return data.get("hits", [])


def company_attention(match_terms: list[str], website: str | None, days: int = 90) -> dict:
    hits = search('"%s"' % match_terms[0], days)
    dom = domain_of(website)
    kept = []
    for h in hits:
        title = h.get("title") or ""
        if not any(contains_name(title, t) for t in match_terms):
            continue
        url_dom = domain_of(h.get("url"))
        if classify.has_voice_term(title) or (dom and url_dom.endswith(dom)):
            kept.append(h)
    top = sorted(kept, key=lambda h: -(h.get("points") or 0))[:3]
    return {
        "stories_90d": len(kept),
        "points_90d": sum(h.get("points") or 0 for h in kept),
        "top": [{"title": h["title"], "points": h.get("points") or 0,
                 "link": f"https://news.ycombinator.com/item?id={h['objectID']}",
                 "date": (h.get("created_at") or "")[:10]} for h in top],
    }


def launches(queries: list[str], days: int) -> list[dict]:
    """Parse 'Launch HN: Name (YC S26) – description' stories into candidate records."""
    out, seen = [], set()
    for q in queries:
        for h in search(q, days):
            m = _LAUNCH.match(h.get("title") or "")
            if not m or h["objectID"] in seen:
                continue
            seen.add(h["objectID"])
            desc = m.group("desc")
            if not classify.has_voice_term(h["title"]):
                continue
            out.append({
                "name": m.group("name").strip(),
                "description": desc,
                "website": h.get("url") or "",
                "source": {"type": "launch-hn", "url": f"https://news.ycombinator.com/item?id={h['objectID']}",
                           "date": (h.get("created_at") or "")[:10], "note": f"{h.get('points') or 0} points",
                           "yc": m.group("yc")},
            })
    return out

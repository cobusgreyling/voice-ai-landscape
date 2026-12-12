"""Google News RSS: press momentum, funding events and new-name discovery. No API key required."""
from __future__ import annotations

import re
import xml.etree.ElementTree as ET
from datetime import datetime, timezone
from email.utils import parsedate_to_datetime
from urllib.parse import quote_plus

from .. import classify
from ..http import fetch
from ..util import contains_name, norm_name

BASE = "https://news.google.com/rss/search?q={q}&hl=en-US&gl=US&ceid=US:en"


def search(query: str, days: int = 90) -> list[dict]:
    raw = fetch(BASE.format(q=quote_plus(f"{query} when:{days}d")), timeout=30)
    root = ET.fromstring(raw)
    items = []
    for it in root.iter("item"):
        title = (it.findtext("title") or "").strip()
        link = (it.findtext("link") or "").strip()
        src_el = it.find("source")
        source = (src_el.text or "").strip() if src_el is not None else ""
        if source and title.endswith(" - " + source):
            title = title[: -len(source) - 3].strip()
        try:
            published = parsedate_to_datetime(it.findtext("pubDate") or "").astimezone(timezone.utc)
        except (TypeError, ValueError):
            continue
        items.append({"title": title, "link": link, "source": source, "date": published.date().isoformat(),
                      "ts": published.timestamp()})
    return items


def company_query(match_terms: list[str]) -> str:
    names = " OR ".join(f'"{t}"' for t in match_terms[:3])
    return f'({names}) (voice OR "AI agent" OR "phone calls" OR "conversational AI" OR "call center" OR speech)'


def company_mentions(match_terms: list[str], days: int = 90) -> list[dict]:
    """Headlines that name the company AND talk about voice. Deduplicated across syndication."""
    items = search(company_query(match_terms), days)
    seen: set[str] = set()
    out = []
    for it in items:
        if not any(contains_name(it["title"], t) for t in match_terms):
            continue
        if not classify.has_voice_term(it["title"]):
            continue
        key = norm_name(re.sub(r"\W+", " ", it["title"].lower()))[:60]
        if key in seen:
            continue
        seen.add(key)
        out.append(it)
    return out


def summarize(items: list[dict], now: datetime | None = None) -> dict:
    now = now or datetime.now(timezone.utc)
    ts = now.timestamp()
    d30 = [i for i in items if ts - i["ts"] <= 30 * 86400]
    pubs = {i["source"] for i in items if i["source"]}
    items_sorted = sorted(items, key=lambda i: -i["ts"])
    return {
        "mentions_30d": len(d30),
        "mentions_90d": len(items),
        "publishers_90d": len(pubs),
        "latest": [{k: i[k] for k in ("title", "link", "source", "date")} for i in items_sorted[:5]],
    }

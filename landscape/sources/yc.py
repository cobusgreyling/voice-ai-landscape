"""Y Combinator directory (community mirror): early-stage voice AI companies by batch."""
from __future__ import annotations

import re

from .. import classify
from ..http import cached_json

URL = "https://yc-oss.github.io/api/companies/all.json"
_SEASON = {"winter": 0, "spring": 1, "summer": 2, "fall": 3}


def _batch_key(batch: str) -> tuple[int, int]:
    m = re.match(r"(\w+)\s+(\d{4})", batch or "")
    return (int(m.group(2)), _SEASON.get(m.group(1).lower(), 0)) if m else (0, 0)


def _short(batch: str) -> str:
    m = re.match(r"(\w+)\s+(\d{4})", batch or "")
    return f"{m.group(1)[0].upper()}{m.group(2)[2:]}" if m else batch


def discover(batches_back: int, min_relevance: float = 0.6) -> list[dict]:
    data = cached_json(URL)
    batches = sorted({c["batch"] for c in data if c.get("batch")}, key=_batch_key)[-batches_back:]
    out = []
    for c in data:
        if c.get("batch") not in batches or c.get("status") not in ("Active", None):
            continue
        text = " ".join(filter(None, [c.get("name"), c.get("one_liner"), c.get("long_description"), " ".join(c.get("tags") or [])]))
        pitch = " ".join(filter(None, [c.get("one_liner"), " ".join(c.get("tags") or [])]))
        relevance = classify.voice_relevance(text)
        if relevance < min_relevance or classify.voice_relevance(pitch) < 0.3:
            continue
        out.append({
            "name": c["name"],
            "description": (c.get("one_liner") or "").strip(),
            "long_description": (c.get("long_description") or "")[:600],
            "website": c.get("website") or "",
            "source": {"type": "yc", "url": c.get("url"), "date": "", "note": f"YC {_short(c['batch'])}",
                       "team_size": c.get("team_size")},
        })
    return out

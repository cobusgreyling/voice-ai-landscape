"""Per-run snapshots so rank movement and new funding can be reported."""
from __future__ import annotations

from datetime import date

from . import paths, store
from .util import parse_date


def latest_before(day: date) -> dict | None:
    """Most recent snapshot strictly older than `day`; falls back to the newest one if none is older."""
    files = sorted(paths.HISTORY.glob("*.json"))
    older = [f for f in files if (parse_date(f.stem) or day) < day]
    pick = older[-1] if older else None
    return store.load_json(pick) if pick else None


def write(day: date, rows: list[dict], candidates: list[dict], funding_links: list[str]) -> None:
    payload = {
        "date": day.isoformat(),
        "companies": {r["id"]: {"rank": r["rank"], "score": r["score"], "tier": r["tier"]} for r in rows},
        "candidates": sorted(c["id"] for c in candidates),
        "funding_links": sorted(funding_links),
    }
    store.dump_json(paths.HISTORY / f"{day.isoformat()}.json", payload, indent=None)

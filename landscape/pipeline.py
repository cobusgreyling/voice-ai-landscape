"""The update pipeline: discover -> enrich -> score -> snapshot -> render."""
from __future__ import annotations

import logging
import sys
from datetime import date, datetime, timedelta, timezone

from . import bundle, discover, enrich, render, report, score, snapshot, store
from .util import parse_date, today

log = logging.getLogger("landscape")


def _progress(done: int, total: int, name: str) -> None:
    if done % 20 == 0 or done == total:
        print(f"  enriched {done}/{total} (last: {name})", file=sys.stderr)


def _funding_links(signals: dict) -> set[str]:
    return {e["link"] for s in signals.values() for e in s.get("funding", {}).get("events", [])}


def last_update_day(signals: dict) -> date | None:
    stamps = [parse_date(s.get("updated")) for s in signals.values() if s.get("updated")]
    stamps = [d for d in stamps if d]
    return max(stamps) if stamps else None


def update(*, do_discover: bool = True, do_enrich: bool = True, sources: set[str] | None = None, only: set[str] | None = None,
           limit: int | None = None, promote: bool = True, write: bool = True, day: date | None = None,
           write_report: bool = True, max_age_hours: float = 0, force: bool = False) -> dict:
    taxonomy, cfg = store.load_taxonomy(), store.load_scoring()
    companies, candidates, rejected = store.load_companies(), store.load_candidates(), store.load_rejected()
    signals = store.load_signals()
    # An offline re-score keeps the date of the last real update so generated files stay reproducible.
    day = day or (today() if (do_discover or do_enrich) else (last_update_day(signals) or today()))
    disc = None

    if do_discover:
        print("Discovering new players…", file=sys.stderr)
        disc = discover.run(cfg, companies, candidates, rejected, promote=promote)
        taken = {c["id"] for c in companies}
        for rec in disc["promoted"]:
            while rec["id"] in taken:
                rec["id"] += "-2"
            taken.add(rec["id"])
            companies.append(discover.to_company(rec))
        candidates = disc["candidates"]
        print(f"  {len(disc['promoted'])} promoted, {len(candidates)} on watchlist, {len(disc['dropped'])} dropped", file=sys.stderr)

    problems: dict[str, list[str]] = {}
    if do_enrich:
        targets = [c for c in companies if not only or c["id"] in only]
        top_cands = sorted(candidates, key=lambda c: -c.get("confidence", 0))[: cfg["discovery"]["enrich_top_n"]]
        if not only:
            targets += top_cands
        if max_age_hours:
            fresh_after = datetime.now(timezone.utc) - timedelta(hours=max_age_hours)
            def is_fresh(e):
                stamp = signals.get(e["id"], {}).get("updated")
                return bool(stamp) and datetime.fromisoformat(stamp) > fresh_after
            targets = [e for e in targets if not is_fresh(e)]
        if limit:
            targets = targets[:limit]
        print(f"Enriching {len(targets)} entities…", file=sys.stderr)
        signals, problems = enrich.enrich_all(targets, signals, sources, progress=_progress,
                                              refresh=None if force else cfg.get("refresh_hours"))

    tracked_ids = {c["id"] for c in companies}
    signals = {k: v for k, v in signals.items() if k in tracked_ids or k in {c["id"] for c in candidates}}
    previous = snapshot.latest_before(day)
    rows = score.score_all(companies, signals, cfg, previous, day)
    seg_stats = score.segment_stats(companies, rows, signals, taxonomy, cfg, day)

    cand_rows = {}
    for r in score.score_all([{"id": c["id"], "name": c["name"], "kind": c.get("kind", "startup"), "segments": [c["segment_guess"]] if c.get("segment_guess") else [],
                               "maps": [], "website": c.get("website")} for c in candidates], signals, cfg, None, day):
        cand_rows[r["id"]] = r

    name_of = {c["id"]: c["name"] for c in companies}
    new_funding = []
    if previous:
        known = set(previous.get("funding_links", []))
        for cid, sig in signals.items():
            for e in sig.get("funding", {}).get("events", []):
                if e["link"] not in known and cid in name_of:
                    new_funding.append({"name": name_of[cid], **e})
    new_funding.sort(key=lambda e: e["date"], reverse=True)

    b = bundle.build(companies, candidates, signals, rows, seg_stats, taxonomy, cfg, cand_rows, day, new_funding)
    result = {"bundle": b, "discovery": disc, "problems": problems}
    if write:
        store.save_companies(companies)
        store.save_candidates(candidates)
        store.save_signals(signals)
        snapshot.write(day, rows, candidates, list(_funding_links(signals)))
        render.write_all(b)
        if write_report:
            missing = [c["name"] for c in companies if not c.get("website")]
            report.write(b, disc, problems, (disc or {}).get("errors", []), missing)
    return result


def rescore(write: bool = True) -> dict:
    """Re-score and re-render from stored signals without touching the network."""
    return update(do_discover=False, do_enrich=False, write=write, write_report=False)

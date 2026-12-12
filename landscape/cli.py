"""Command line interface: `python -m landscape <command>`."""
from __future__ import annotations

import argparse
import logging
import sys
from concurrent.futures import ThreadPoolExecutor

from . import discover as discover_mod
from . import enrich as enrich_mod
from . import pipeline, store
from .sources import web
from .util import slugify, today
from .validate import validate


def _cmd_update(a) -> int:
    sources = set(a.sources.split(",")) if a.sources else None
    res = pipeline.update(do_discover=not a.no_discover, do_enrich=not a.no_enrich, sources=sources,
                          only=set(a.only.split(",")) if a.only else None, limit=a.limit, promote=not a.no_promote,
                          write=not a.dry_run, max_age_hours=a.max_age_hours, force=a.force)
    b = res["bundle"]
    print(f"\nTop 10 of {b['stats']['companies']} tracked companies:")
    for c in b["companies"][:10]:
        print(f"  {c['rank']:>3}  {c['score']:5.1f}  {c['name']}  [{c['tier']}]")
    if a.dry_run:
        print("(dry run: nothing written)")
    return 0


def _cmd_discover(a) -> int:
    res = pipeline.update(do_discover=True, do_enrich=False, promote=not a.no_promote, write=not a.dry_run)
    d = res["discovery"]
    for r in d["promoted"]:
        print(f"PROMOTED  {r['confidence']:.2f}  {r['name']}  [{r.get('segment_guess')}]  {r.get('website')}")
    for r in d["candidates"][: a.show]:
        print(f"candidate {r['confidence']:.2f}  {r['name']}  [{r.get('segment_guess') or '?'}]  {','.join(r['signals'])}")
    for e in d["errors"]:
        print("source error:", e, file=sys.stderr)
    return 0


def _cmd_score(a) -> int:
    res = pipeline.rescore(write=not a.dry_run)
    print(f"Re-scored {res['bundle']['stats']['companies']} companies from stored signals.")
    return 0


def _cmd_validate(_a) -> int:
    problems = validate()
    for p in problems:
        print("ERROR:", p)
    print("OK" if not problems else f"{len(problems)} problem(s)")
    return 1 if problems else 0


def _cmd_check_sites(_a) -> int:
    companies = [c for c in store.load_companies() if c.get("website")]

    def run(c):
        return c, web.probe(c["website"], c["name"])
    bad = 0
    with ThreadPoolExecutor(max_workers=8) as pool:
        for c, p in pool.map(run, companies):
            flag = "ok " if p.get("reachable") and p.get("name_on_page", True) else "BAD"
            if flag == "BAD":
                bad += 1
            print(f"{flag}  {c['id']:<24} {c['website']:<40} {p.get('title', p.get('error', ''))[:60]}")
    print(f"{bad} of {len(companies)} need attention")
    return 0


def _cmd_add(a) -> int:
    companies = store.load_companies()
    cid = a.id or slugify(a.name)
    if any(c["id"] == cid for c in companies):
        print(f"{cid} already exists", file=sys.stderr)
        return 1
    c = {"id": cid, "name": a.name, "website": a.website or "", "kind": a.kind, "segments": a.segment, "hot": False,
         "maps": [], "added": today().isoformat()}
    if a.github:
        c["github"] = a.github
    if not c["website"]:
        del c["website"]
    companies.append(c)
    store.save_companies(companies)
    problems = validate()
    if problems:
        print("\n".join(problems), file=sys.stderr)
        return 1
    print(f"Added {a.name}. Run `python -m landscape update --only {cid} --no-discover` to score it.")
    return 0


def _cmd_candidates(a) -> int:
    for c in store.load_candidates()[: a.limit]:
        print(f"{c['confidence']:.2f}  {c['id']:<28} [{c.get('segment_guess') or '?':<28}] {c.get('website', '')}")
    return 0


def _cmd_promote(a) -> int:
    candidates, companies = store.load_candidates(), store.load_companies()
    rec = next((c for c in candidates if c["id"] == a.id), None)
    if not rec:
        print("no such candidate", file=sys.stderr)
        return 1
    if a.segment:
        rec["segment_guess"] = a.segment
    if not rec.get("segment_guess"):
        print("candidate has no segment; pass --segment", file=sys.stderr)
        return 1
    company = discover_mod.to_company(rec)
    company["note"] = "Promoted manually. " + company["note"]
    company["auto"] = False
    companies.append(company)
    store.save_companies(companies)
    store.save_candidates([c for c in candidates if c["id"] != a.id])
    print(f"Promoted {rec['name']}.")
    return 0


def _cmd_reject(a) -> int:
    candidates, rejected = store.load_candidates(), store.load_rejected()
    rec = next((c for c in candidates if c["id"] == a.id), None)
    name = rec["name"] if rec else a.id
    rejected.append({"name": name, "reason": a.reason or "not a voice AI company", "date": today().isoformat()})
    store.save_rejected(rejected)
    store.save_candidates([c for c in candidates if c["id"] != a.id])
    print(f"Rejected {name}; discovery will not propose it again.")
    return 0


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(prog="landscape", description="Self-updating voice AI market map.")
    p.add_argument("-v", "--verbose", action="store_true")
    sub = p.add_subparsers(dest="cmd", required=True)

    u = sub.add_parser("update", help="discover, enrich, score and re-render everything")
    u.add_argument("--no-discover", action="store_true", help="skip finding new players")
    u.add_argument("--no-enrich", action="store_true", help="skip fetching fresh signals (re-score only)")
    u.add_argument("--no-promote", action="store_true", help="queue strong candidates instead of auto-promoting them")
    u.add_argument("--sources", help=f"comma list from: {','.join(enrich_mod.ALL_SOURCES)}")
    u.add_argument("--only", help="comma list of company ids to enrich")
    u.add_argument("--limit", type=int, help="cap number of entities enriched (testing)")
    u.add_argument("--max-age-hours", type=float, default=0, help="skip entities enriched more recently than this (resume a run)")
    u.add_argument("--force", action="store_true", help="ignore per-source refresh windows and refetch everything")
    u.add_argument("--dry-run", action="store_true", help="compute but do not write files")
    u.set_defaults(fn=_cmd_update)

    d = sub.add_parser("discover", help="find new players only")
    d.add_argument("--no-promote", action="store_true")
    d.add_argument("--dry-run", action="store_true")
    d.add_argument("--show", type=int, default=25)
    d.set_defaults(fn=_cmd_discover)

    s = sub.add_parser("score", help="re-score and re-render from stored signals (offline)")
    s.add_argument("--dry-run", action="store_true")
    s.set_defaults(fn=_cmd_score)

    sub.add_parser("validate", help="check data integrity").set_defaults(fn=_cmd_validate)
    sub.add_parser("check-sites", help="probe every website on file").set_defaults(fn=_cmd_check_sites)

    ad = sub.add_parser("add", help="add a company by hand")
    ad.add_argument("name")
    ad.add_argument("--segment", action="append", required=True, help="segment id (repeatable)")
    ad.add_argument("--website")
    ad.add_argument("--github")
    ad.add_argument("--kind", default="startup", choices=["bigtech", "modellab", "incumbent", "scaleup", "startup", "oss"])
    ad.add_argument("--id")
    ad.set_defaults(fn=_cmd_add)

    c = sub.add_parser("candidates", help="list the discovery queue")
    c.add_argument("--limit", type=int, default=40)
    c.set_defaults(fn=_cmd_candidates)

    pr = sub.add_parser("promote", help="promote a candidate into the tracked list")
    pr.add_argument("id")
    pr.add_argument("--segment")
    pr.set_defaults(fn=_cmd_promote)

    rj = sub.add_parser("reject", help="reject a candidate permanently")
    rj.add_argument("id")
    rj.add_argument("--reason")
    rj.set_defaults(fn=_cmd_reject)

    a = p.parse_args(argv)
    logging.basicConfig(level=logging.INFO if a.verbose else logging.WARNING, format="%(levelname)s %(name)s: %(message)s")
    return a.fn(a)

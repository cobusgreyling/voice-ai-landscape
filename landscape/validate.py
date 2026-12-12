"""Data integrity checks. Run in CI so contributions cannot silently corrupt the landscape."""
from __future__ import annotations

import re
from collections import Counter, defaultdict

from . import store
from .util import norm_name, root_domain

KINDS = {"bigtech", "modellab", "incumbent", "scaleup", "startup", "oss"}
ID_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
LIST_FIELDS = ("segments", "aliases", "match", "products", "maps")


def _check_company(c: dict, seg_ids: set[str]) -> list[str]:
    cid = c.get("id", "?")
    problems = []
    for key in ("id", "name", "kind", "segments"):
        if not c.get(key):
            problems.append(f"{cid}: missing {key}")
    if c.get("id") and not ID_RE.match(str(c["id"])):
        problems.append(f"{cid}: id must be a lowercase slug (a-z, 0-9, hyphens)")
    if c.get("kind") not in KINDS:
        problems.append(f"{cid}: kind {c.get('kind')!r} not in {sorted(KINDS)}")
    for field in LIST_FIELDS:
        value = c.get(field)
        if value is not None and not (isinstance(value, list) and all(isinstance(v, str) and v.strip() for v in value)):
            problems.append(f"{cid}: {field} must be a list of non-empty strings")
    for s in c.get("segments") or []:
        if s not in seg_ids:
            problems.append(f"{cid}: unknown segment {s!r}")
    if len(set(c.get("segments") or [])) != len(c.get("segments") or []):
        problems.append(f"{cid}: duplicate segment entries")
    if c.get("website") and not re.match(r"^https?://[^\s/]+\.[^\s/]+", str(c["website"])):
        problems.append(f"{cid}: website must be a full http(s):// URL")
    if "hot" in c and not isinstance(c["hot"], bool):
        problems.append(f"{cid}: hot must be true or false")
    if c.get("funding_usd") is not None and not (isinstance(c["funding_usd"], (int, float)) and not isinstance(c["funding_usd"], bool)
                                                 and c["funding_usd"] > 0):
        problems.append(f"{cid}: funding_usd must be a positive number of US dollars")
    if c.get("github") and not re.match(r"^[A-Za-z0-9][A-Za-z0-9-]*$", str(c["github"])):
        problems.append(f"{cid}: github must be an org name, not a URL")
    return problems


def _collisions(companies: list[dict]) -> list[str]:
    """Two companies that share a match term, website domain or GitHub org will steal each other's signals."""
    problems = []
    by_term: dict[str, set[str]] = defaultdict(set)
    by_domain: dict[str, set[str]] = defaultdict(set)
    by_github: dict[str, set[str]] = defaultdict(set)
    for c in companies:
        for term in {c["name"], *c.get("aliases", []), *c.get("match", [])}:
            if norm_name(term):
                by_term[norm_name(term)].add(c["id"])
        if c.get("website"):
            by_domain[root_domain(c["website"])].add(c["id"])
        if c.get("github"):
            by_github[c["github"].lower()].add(c["id"])
    for label, index in (("name/alias/match term", by_term), ("website domain", by_domain), ("GitHub org", by_github)):
        for key, ids in sorted(index.items()):
            if len(ids) > 1:
                problems.append(f"{', '.join(sorted(ids))} share the same {label} ({key}); qualify one of them or merge")
    return problems


def validate() -> list[str]:
    tax = store.load_taxonomy()
    seg_ids = {s["id"] for s in tax["segments"]}
    layer_ids = {layer["id"] for layer in tax["layers"]}
    problems: list[str] = []
    seen_seg = Counter(s["id"] for s in tax["segments"])
    problems += [f"duplicate segment id: {i}" for i, n in seen_seg.items() if n > 1]
    for s in tax["segments"]:
        if s["layer"] not in layer_ids:
            problems.append(f"segment {s['id']}: unknown layer {s['layer']}")
        if not s.get("keywords"):
            problems.append(f"segment {s['id']}: needs keywords for the classifier")

    companies = store.load_companies()
    ids = Counter(c.get("id") for c in companies)
    problems += [f"duplicate company id: {i}" for i, n in ids.items() if n > 1]
    names = Counter(str(c.get("name", "")).lower() for c in companies)
    problems += [f"duplicate company name: {n}" for n, k in names.items() if k > 1]
    for c in companies:
        problems += _check_company(c, seg_ids)
    if not problems:
        problems += _collisions(companies)

    candidates = store.load_candidates()
    cand_ids = {c["id"] for c in candidates}
    problems += [f"{i} is both tracked and a candidate" for i in cand_ids & set(ids)]
    for c in candidates:
        if c.get("segment_guess") and c["segment_guess"] not in seg_ids:
            problems.append(f"candidate {c['id']}: unknown segment_guess {c['segment_guess']!r}")
    tracked = {norm_name(c["name"]) for c in companies}
    problems += [f"rejected name {r['name']!r} is also a tracked company" for r in store.load_rejected() if norm_name(r["name"]) in tracked]

    signals = store.load_signals()
    orphans = sorted(set(signals) - set(ids) - cand_ids)
    if orphans:
        problems.append(f"signals.json has entries for unknown ids: {', '.join(orphans[:5])}{'…' if len(orphans) > 5 else ''}")

    scoring = store.load_scoring()
    if abs(sum(scoring["weights"].values()) - 1.0) > 1e-6:
        problems.append(f"scoring weights must sum to 1, got {sum(scoring['weights'].values()):.3f}")
    missing_kinds = KINDS - set(scoring["kind_prior"])
    if missing_kinds:
        problems.append(f"scoring.kind_prior is missing: {', '.join(sorted(missing_kinds))}")
    return problems

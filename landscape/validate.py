"""Data integrity checks. Run in CI so contributions cannot silently corrupt the landscape."""
from __future__ import annotations

from collections import Counter

from . import store

KINDS = {"bigtech", "modellab", "incumbent", "scaleup", "startup", "oss"}


def validate() -> list[str]:
    tax = store.load_taxonomy()
    seg_ids = {s["id"] for s in tax["segments"]}
    layer_ids = {layer["id"] for layer in tax["layers"]}
    problems: list[str] = []
    for s in tax["segments"]:
        if s["layer"] not in layer_ids:
            problems.append(f"segment {s['id']}: unknown layer {s['layer']}")
    companies = store.load_companies()
    ids = Counter(c["id"] for c in companies)
    problems += [f"duplicate company id: {i}" for i, n in ids.items() if n > 1]
    names = Counter(c["name"].lower() for c in companies)
    problems += [f"duplicate company name: {n}" for n, k in names.items() if k > 1]
    for c in companies:
        for key in ("id", "name", "kind", "segments"):
            if not c.get(key):
                problems.append(f"{c.get('id', '?')}: missing {key}")
        if c.get("kind") not in KINDS:
            problems.append(f"{c['id']}: kind {c.get('kind')!r} not in {sorted(KINDS)}")
        for s in c.get("segments", []):
            if s not in seg_ids:
                problems.append(f"{c['id']}: unknown segment {s!r}")
        if c.get("website") and not str(c["website"]).startswith("http"):
            problems.append(f"{c['id']}: website must start with http(s)://")
    cand_ids = {c["id"] for c in store.load_candidates()}
    problems += [f"{i} is both tracked and a candidate" for i in cand_ids & set(ids)]
    scoring = store.load_scoring()
    if abs(sum(scoring["weights"].values()) - 1.0) > 1e-6:
        problems.append(f"scoring weights must sum to 1, got {sum(scoring['weights'].values()):.3f}")
    return problems

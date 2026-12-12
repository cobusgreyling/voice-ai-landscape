"""Keyword classifier: voice relevance and best-fit segment for free text."""
from __future__ import annotations

from functools import lru_cache

from . import store
from .util import contains_term


@lru_cache(maxsize=1)
def taxonomy() -> dict:
    return store.load_taxonomy()


def segment_index() -> dict[str, dict]:
    return {s["id"]: s for s in taxonomy()["segments"]}


def voice_relevance(text: str) -> float:
    """0..1: how strongly the text is about voice AI. One strong phrase is already convincing."""
    terms = taxonomy()["voice_terms"]
    strong = sum(1 for t in terms["strong"] if contains_term(text, t))
    weak = sum(1 for t in terms["weak"] if contains_term(text, t))
    return min(1.0, 0.6 * min(strong, 2) + 0.12 * min(weak, 4))


def has_voice_term(text: str) -> bool:
    terms = taxonomy()["voice_terms"]
    return any(contains_term(text, t) for t in terms["strong"] + terms["weak"])


def classify(text: str, exclude: set[str] | None = None) -> tuple[str | None, float, list[tuple[str, float]]]:
    """Return (best segment id, confidence 0..1, ranked [(segment, score)])."""
    exclude = exclude or set()
    scored: list[tuple[str, float]] = []
    for seg in taxonomy()["segments"]:
        if seg["id"] in exclude:
            continue
        score = 0.0
        for kw in map(str, seg.get("keywords", [])):
            if contains_term(text, kw):
                score += 1.0 if " " in kw or "-" in kw else 0.6
        if score:
            scored.append((seg["id"], score))
    scored.sort(key=lambda x: -x[1])
    if not scored or scored[0][1] < 0.6:
        return None, 0.0, scored
    best = scored[0][1]
    second = scored[1][1] if len(scored) > 1 else 0.0
    confidence = min(1.0, 0.45 + 0.2 * best) * (0.65 + 0.35 * (best - second) / best)
    return scored[0][0], round(confidence, 3), scored

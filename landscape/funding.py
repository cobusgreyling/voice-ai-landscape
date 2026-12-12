"""Extract funding events from news headlines."""
from __future__ import annotations

import re

from .util import contains_name

_VERB = re.compile(
    r"\b(raises?|raised|secures?|secured|closes?|closed|lands?|bags|nabs|banks|snags|scores|"
    r"completes?|announces?|unveils?|emerges?|launches?|debuts?|nets?|attracts?)\b",
    re.IGNORECASE,
)
_FUNDING_VERB = re.compile(
    r"\b(raises?|raised|secures?|secured|closes?|closed|lands?|bags|nabs|banks|snags|scores|completes?|nets?|attracts?)\b",
    re.IGNORECASE,
)
_AMOUNT = re.compile(
    r"(?P<cur>US\$|\$|USD\s?|€|EUR\s?|£|GBP\s?|₹|Rs\.?\s?|INR\s?)\s?(?P<num>\d+(?:[.,]\d+)?)\s?"
    r"(?P<unit>billion|million|bn|mn|crore|cr|lakh|b|m|k)\b", re.IGNORECASE)
# Approximate FX so a EUR 5M round and a USD 5M round land in the same ballpark; precision is not the goal.
_FX = {"$": 1.0, "us$": 1.0, "usd": 1.0, "€": 1.08, "eur": 1.08, "£": 1.27, "gbp": 1.27, "₹": 0.012, "rs": 0.012, "rs.": 0.012, "inr": 0.012}
_ROUND = re.compile(r"\b(pre-?seed|seed|series\s+[a-h]\d?|growth round|bridge)\b", re.IGNORECASE)
_MULT = {"billion": 1e9, "bn": 1e9, "b": 1e9, "million": 1e6, "mn": 1e6, "m": 1e6, "k": 1e3, "crore": 1e7, "cr": 1e7, "lakh": 1e5}


_VALUATION_BEFORE = re.compile(r"(\bat|\bvalued at|\bvaluation (?:of|at)|\bvaluation|\bworth)\s*$", re.IGNORECASE)
_VALUATION_AFTER = re.compile(r"\s*(?:\w+\s+)?(?:valuation|valued)\b", re.IGNORECASE)
_UNCONFIRMED = re.compile(
    r"\b(in talks|talks to|reportedly|plans? to|seeks?|seeking|eyes?|considering|tender offer|in discussions|"
    r"looking to|set to|about to|could|aims? to|weighs?)\b", re.IGNORECASE)


_NOT_A_ROUND = re.compile(r"\b(tender offer|secondary sale|buyback|acquisition of|acquires|acquired|debt facility|loan)\b", re.IGNORECASE)


def parse_amount(text: str) -> float | None:
    """First dollar amount that is money raised: valuations ('at $4B valuation') are skipped."""
    for m in _AMOUNT.finditer(text):
        if _VALUATION_BEFORE.search(text[max(0, m.start() - 24): m.start()]) or _VALUATION_AFTER.match(text[m.end():]):
            continue
        fx = _FX.get(m.group("cur").strip().lower(), 1.0)
        return float(m.group("num").replace(",", ".")) * _MULT[m.group("unit").lower()] * fx
    return None


_CONJ = re.compile(r"\b(as|after|while|but|and|with|amid|before|following|from|by|says|said)\b", re.IGNORECASE)


def _is_subject(head: str, term: str) -> bool:
    """The term sits right before the verb: only a short appositive (', a voice startup,') may separate them."""
    flags = 0 if (term.isalpha() and len(term) > 2) else re.IGNORECASE
    m = None
    for m in re.finditer(r"(?<![A-Za-z0-9])" + re.escape(term) + r"(?![A-Za-z0-9])", head, flags):
        pass
    if not m:
        return False
    rest = head[m.end():]
    return len(rest.split()) <= 3 and not _CONJ.search(rest) and not re.search(r"['’]s\b|\bex-", rest)


def funding_event(title: str, match_terms: list[str]) -> dict | None:
    """If the headline reports the company raising money, return {amount_usd, round}.

    The company must be the grammatical subject: its name has to appear before the funding verb.
    """
    verb = _FUNDING_VERB.search(title)
    if not verb or _UNCONFIRMED.search(title[: verb.end()]) or _NOT_A_ROUND.search(title):
        return None
    head = title[: verb.start()]
    if not any(_is_subject(head, t) for t in match_terms):
        return None
    tail = title[verb.end():]
    amount = parse_amount(tail)
    rnd = _ROUND.search(tail)
    if amount is None:
        return None
    return {"amount_usd": amount, "round": rnd.group(1).title() if rnd else None}


def dedupe_events(events: list[dict], window_days: int = 45) -> list[dict]:
    """Collapse the same round reported by many outlets into one event (earliest wins)."""
    from .util import parse_date
    kept: list[dict] = []
    for ev in sorted(events, key=lambda e: e["date"]):
        d = parse_date(ev["date"])
        dup = any(abs(k["amount_usd"] - ev["amount_usd"]) <= 0.01 * ev["amount_usd"]
                  and d and parse_date(k["date"]) and abs((d - parse_date(k["date"])).days) <= window_days for k in kept)
        if dup:
            continue
        kept.append(ev)
    return sorted(kept, key=lambda e: e["date"], reverse=True)


def headline_subject(title: str) -> str | None:
    """The proper noun phrase that precedes the first action verb, e.g. 'Speko' in 'Speko raises $5M ...'."""
    m = _VERB.search(title)
    if not m:
        return None
    subject = title[: m.start()].strip(" -–—:,'\"")
    subject = re.sub(r"^(exclusive|breaking|update|watch|report)[: ]+", "", subject, flags=re.IGNORECASE).strip()
    subject = re.sub(r"\s+(startup|start-up|company|firm|unicorn|platform|app|maker|developer)$", "", subject, flags=re.IGNORECASE)
    subject = re.sub(r"^.*?\b\w+-(?:backed|based|led|founded|born)\s+", "", subject, flags=re.IGNORECASE)
    m = re.match(r"^(?:[\w\-]+\s+){0,3}(?:startup|start-up|company|firm|maker|developer|unicorn)\s+(?P<n>[A-Z0-9].*)$", subject, flags=re.IGNORECASE)
    if m:
        subject = m.group("n")
    return subject or None

from __future__ import annotations

import re
import unicodedata
from datetime import date, datetime, timezone
from urllib.parse import urlparse


def today() -> date:
    return datetime.now(timezone.utc).date()


def now_iso() -> str:
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat()


def slugify(text: str) -> str:
    text = unicodedata.normalize("NFKD", text).encode("ascii", "ignore").decode()
    text = text.lower().replace("&", "and")
    return re.sub(r"[^a-z0-9]+", "-", text).strip("-")


def norm_name(text: str) -> str:
    """Aggressive normalisation used to decide whether two names are the same company."""
    text = unicodedata.normalize("NFKD", text).encode("ascii", "ignore").decode().lower()
    text = re.sub(r"\.(ai|io|com|co|app|dev|cx)\b", "", text)
    text = re.sub(r"\b(inc|llc|ltd|corp|labs|ai|technologies|technology|health|the)\b", " ", text)
    return re.sub(r"[^a-z0-9]+", "", text)


def domain_of(url: str | None) -> str:
    if not url:
        return ""
    if "//" not in url:
        url = "https://" + url
    host = (urlparse(url).hostname or "").lower()
    return host[4:] if host.startswith("www.") else host


def root_domain(url: str | None) -> str:
    host = domain_of(url)
    parts = host.split(".")
    if len(parts) >= 3 and parts[-2] in {"co", "com", "org", "net"} and len(parts[-1]) == 2:
        return ".".join(parts[-3:])
    return ".".join(parts[-2:]) if len(parts) >= 2 else host


def contains_term(text: str, term: str) -> bool:
    """Case-insensitive whole-word match, tolerant of punctuation inside the term (e.g. 'Kore.ai')."""
    pattern = r"(?<![A-Za-z0-9])" + re.escape(term) + r"(?![A-Za-z0-9])"
    return re.search(pattern, text, re.IGNORECASE) is not None


def contains_name(text: str, term: str) -> bool:
    """Match a company name in a headline. Plain single words are case-sensitive so 'Notable' never matches 'notable'."""
    flags = 0 if (term.isalpha() and len(term) > 2) else re.IGNORECASE
    return re.search(r"(?<![A-Za-z0-9])" + re.escape(term) + r"(?![A-Za-z0-9])", text, flags) is not None


def parse_date(value) -> date | None:
    if isinstance(value, datetime):
        return value.date()
    if isinstance(value, date):
        return value
    if not value:
        return None
    try:
        return datetime.fromisoformat(str(value).replace("Z", "+00:00")).date()
    except ValueError:
        return None

"""Probe a company's homepage for evidence of a live, voice-relevant product."""
from __future__ import annotations

import re
from html.parser import HTMLParser

from .. import classify
from ..http import FetchError, fetch_text
from ..util import contains_term, norm_name, root_domain

_KEYS = {
    "pricing": re.compile(r"/pricing|/plans", re.I),
    "docs": re.compile(r"/docs|docs\.|/developers?|/api\b|/reference", re.I),
    "careers": re.compile(r"/careers|/jobs|jobs\.|careers\.|/join", re.I),
}


class _Page(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.title = ""
        self.meta: list[str] = []
        self.hrefs: list[str] = []
        self.text: list[str] = []
        self._in_title = False
        self._skip = 0

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "title":
            self._in_title = True
        elif tag in ("script", "style", "noscript", "svg"):
            self._skip += 1
        elif tag == "meta":
            key = (a.get("name") or a.get("property") or "").lower()
            if key in ("description", "og:description", "og:title", "twitter:description", "keywords"):
                self.meta.append(a.get("content") or "")
        elif tag == "a" and a.get("href"):
            self.hrefs.append(a["href"])

    def handle_endtag(self, tag):
        if tag == "title":
            self._in_title = False
        elif tag in ("script", "style", "noscript", "svg") and self._skip:
            self._skip -= 1

    def handle_data(self, data):
        if self._in_title:
            self.title += data
        elif not self._skip and len(self.text) < 4000:
            s = data.strip()
            if s:
                self.text.append(s)


def probe(url: str, name: str) -> dict:
    """Never raises: returns {'reachable': False, ...} on failure."""
    result = {"url": url, "reachable": False, "status": None}
    try:
        html = fetch_text(url, timeout=20, retries=1, browser=True, max_bytes=1_500_000)
    except FetchError as exc:
        result["error"] = str(exc)[:160]
        if exc.status in (401, 403, 429, 503):
            result["reachable"] = True
            result["blocked"] = True
            result["status"] = exc.status
        return result
    page = _Page()
    try:
        page.feed(html)
    except Exception:  # malformed HTML must never kill a run
        pass
    text = " ".join(page.text + page.meta + [page.title])
    terms = classify.taxonomy()["voice_terms"]
    strong = sum(1 for t in terms["strong"] if contains_term(text, t))
    weak = sum(1 for t in terms["weak"] if contains_term(text, t))
    flags = {k: any(rx.search(h) for h in page.hrefs) for k, rx in _KEYS.items()}
    name_hit = norm_name(name) in norm_name(page.title + " " + " ".join(page.meta)) or contains_term(text, name)
    result.update({
        "reachable": True,
        "status": 200,
        "title": page.title.strip()[:140],
        "description": (page.meta[0] if page.meta else "")[:300],
        "voice_strong": strong,
        "voice_weak": weak,
        "name_on_page": bool(name_hit),
        "has_pricing": flags["pricing"],
        "has_docs": flags["docs"],
        "has_careers": flags["careers"],
        "root_domain": root_domain(url),
    })
    return result

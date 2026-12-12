"""Identity resolution: decide whether a name or domain is already tracked, rejected or a duplicate."""
from __future__ import annotations

import re

from .util import norm_name, root_domain

# Domains that say nothing about a specific company.
GENERIC_DOMAINS = {"github.com", "linkedin.com", "twitter.com", "x.com", "youtube.com", "medium.com", "notion.site",
                   "huggingface.co", "ycombinator.com", "news.ycombinator.com", "producthunt.com", "substack.com",
                   "google.com", "apple.com", "facebook.com", "wikipedia.org", "arxiv.org", "readthedocs.io"}


class Registry:
    def __init__(self, companies: list[dict], rejected: list[dict] | None = None):
        self.by_name: dict[str, str] = {}
        self.by_domain: dict[str, str] = {}
        self.by_github: dict[str, str] = {}
        self.rejected = {norm_name(r["name"]) for r in (rejected or [])}
        for c in companies:
            self.add(c)

    def add(self, c: dict) -> None:
        for n in [c["name"], *c.get("aliases", []), *c.get("match", [])]:
            key = norm_name(n)
            if key:
                self.by_name.setdefault(key, c["id"])
        d = root_domain(c.get("website"))
        if d and d not in GENERIC_DOMAINS:
            self.by_domain.setdefault(d, c["id"])
        if c.get("github"):
            self.by_github[c["github"].lower()] = c["id"]

    def find(self, name: str, website: str | None = None, github: str | None = None) -> str | None:
        key = norm_name(name)
        if key in self.by_name:
            return self.by_name[key]
        words = re.split(r"[\s(]+", name.strip())
        if len(words) >= 2:  # "Wispr Flow", "Elbic (formerly X)" resolve to the tracked "Wispr", "Elbic"
            first = norm_name(words[0])
            if len(first) >= 4 and first in self.by_name:
                return self.by_name[first]
        d = root_domain(website)
        if d and d not in GENERIC_DOMAINS and d in self.by_domain:
            return self.by_domain[d]
        if github and github.lower() in self.by_github:
            return self.by_github[github.lower()]
        return None

    def is_rejected(self, name: str) -> bool:
        return norm_name(name) in self.rejected

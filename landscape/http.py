"""Tiny dependency-free HTTP client with retries, per-host throttling and a disk cache."""
from __future__ import annotations

import hashlib
import json
import os
import threading
import time
import urllib.error
import urllib.request
from pathlib import Path

from . import paths

USER_AGENT = "voice-ai-landscape/0.1 (+https://github.com/cobusgreyling/voice-ai-landscape)"
_BROWSER_UA = "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0 Safari/537.36"

MIN_INTERVAL = {
    "news.google.com": 1.0,
    "api.github.com": 0.3,
    "hn.algolia.com": 0.15,
}

_lock = threading.Lock()
_last_hit: dict[str, float] = {}


class FetchError(Exception):
    def __init__(self, message: str, status: int | None = None):
        super().__init__(message)
        self.status = status


def _throttle(host: str) -> None:
    gap = MIN_INTERVAL.get(host, 0.0)
    if not gap:
        return
    with _lock:
        wait = _last_hit.get(host, 0.0) + gap - time.monotonic()
        _last_hit[host] = time.monotonic() + max(wait, 0.0)
    if wait > 0:
        time.sleep(wait)


# Client errors that retrying cannot fix. GitHub's 403 is its rate-limit signal: waiting a few seconds will not help either.
NO_RETRY = frozenset({400, 401, 403, 404, 410, 451})
MAX_RETRY_AFTER = 30.0

_sleep = time.sleep  # indirection so tests can run retries instantly


def _retry_delay(attempt: int, retry_after: str | None) -> float:
    """Exponential backoff, or the server's Retry-After (seconds) when it gives one, capped."""
    if retry_after and retry_after.strip().isdigit():
        return min(float(retry_after), MAX_RETRY_AFTER)
    return min(2 ** attempt * 1.5, 12.0)


def fetch(url: str, *, headers: dict | None = None, timeout: float = 25, retries: int = 3,
          browser: bool = False, max_bytes: int = 4_000_000) -> bytes:
    host = url.split("/")[2] if "//" in url else url
    hdrs = {"User-Agent": _BROWSER_UA if browser else USER_AGENT, "Accept": "*/*"}
    token = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")
    if token and host == "api.github.com":
        hdrs["Authorization"] = f"Bearer {token}"
        hdrs["Accept"] = "application/vnd.github+json"
    hdrs.update(headers or {})
    last: FetchError | None = None
    for attempt in range(retries + 1):
        _throttle(host)
        retry_after = None
        try:
            req = urllib.request.Request(url, headers=hdrs)
            with urllib.request.urlopen(req, timeout=timeout) as resp:
                return resp.read(max_bytes)
        except urllib.error.HTTPError as exc:
            last = FetchError(f"HTTP {exc.code} for {url}", exc.code)
            if exc.code in NO_RETRY:
                break
            retry_after = exc.headers.get("Retry-After") if exc.headers else None
        except (urllib.error.URLError, TimeoutError, ConnectionError, OSError) as exc:
            last = FetchError(f"{type(exc).__name__}: {exc} for {url}")
        if attempt < retries:
            _sleep(_retry_delay(attempt, retry_after))
    assert last is not None
    raise last


def fetch_text(url: str, **kw) -> str:
    return fetch(url, **kw).decode("utf-8", errors="replace")


def fetch_json(url: str, **kw):
    return json.loads(fetch(url, **kw))


def cached_json(url: str, ttl_hours: float = 20, **kw):
    """Cache big, slow-changing downloads (e.g. the YC directory) under .cache/."""
    paths.CACHE.mkdir(exist_ok=True)
    f = Path(paths.CACHE) / (hashlib.sha1(url.encode()).hexdigest()[:16] + ".json")
    if f.exists() and time.time() - f.stat().st_mtime < ttl_hours * 3600:
        return json.loads(f.read_text(encoding="utf-8"))
    data = fetch_json(url, timeout=90, max_bytes=60_000_000, **kw)
    f.write_text(json.dumps(data), encoding="utf-8")
    return data

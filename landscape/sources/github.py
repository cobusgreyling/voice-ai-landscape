"""GitHub: open-source traction for companies and discovery of new open-source voice projects."""
from __future__ import annotations

import os
import time
from datetime import datetime, timedelta, timezone
from urllib.parse import quote_plus

from ..http import FetchError, fetch_json

API = "https://api.github.com"


def _pause() -> None:
    time.sleep(2.2 if (os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")) else 6.5)


def org_stats(org: str) -> dict:
    try:
        repos = fetch_json(f"{API}/orgs/{org}/repos?per_page=100&sort=pushed&type=public")
    except FetchError as exc:
        if exc.status != 404:
            raise
        repos = fetch_json(f"{API}/users/{org}/repos?per_page=100&sort=pushed")
    repos = [r for r in repos if not r.get("fork") and not r.get("archived")]
    top = sorted(repos, key=lambda r: -r.get("stargazers_count", 0))[:5]
    pushed = max((r["pushed_at"] for r in repos if r.get("pushed_at")), default=None)
    return {
        "org": org,
        "stars": sum(r.get("stargazers_count", 0) for r in repos),
        "public_repos": len(repos),
        "last_push": pushed[:10] if pushed else None,
        "top_repos": [{"name": r["name"], "stars": r["stargazers_count"], "link": r["html_url"]} for r in top],
    }


def discover(queries: list[str], min_stars: int, pushed_within_days: int) -> list[dict]:
    since = (datetime.now(timezone.utc) - timedelta(days=pushed_within_days)).date().isoformat()
    out, seen = [], set()
    for q in queries:
        url = f"{API}/search/repositories?q={quote_plus(f'{q} stars:>={min_stars} pushed:>={since}')}&sort=stars&per_page=30"
        try:
            data = fetch_json(url)
        except FetchError:
            _pause()
            continue
        for r in data.get("items", []):
            owner = r["owner"]
            if owner["type"] != "Organization" or owner["login"].lower() in seen:
                continue
            seen.add(owner["login"].lower())
            out.append({
                "name": owner["login"],
                "github": owner["login"],
                "description": r.get("description") or "",
                "website": r.get("homepage") or "",
                "topics": r.get("topics", []),
                "source": {"type": "github", "url": r["html_url"], "date": (r.get("pushed_at") or "")[:10],
                           "note": f"{r['stargazers_count']} stars on {r['name']}", "stars": r["stargazers_count"]},
            })
        _pause()
    return out

from datetime import datetime, timedelta, timezone

import pytest

from landscape import enrich
from landscape.http import FetchError
from landscape.sources import github, hn, news, web

ENTITY = {"id": "acme", "name": "Acme", "kind": "startup", "website": "https://acme.example", "github": "acme-org", "match": ["Acme AI"]}
ALL = set(enrich.ALL_SOURCES)


def _breakers():
    return {s: enrich._Breaker() for s in enrich.ALL_SOURCES}


@pytest.fixture()
def calls(monkeypatch):
    log = []

    def rec(name, value):
        def fn(*a, **k):
            log.append(name)
            if isinstance(value, Exception):
                raise value
            return value
        return fn

    monkeypatch.setattr(news, "company_mentions", rec("news", []))
    monkeypatch.setattr(news, "search", rec("funding", []))
    monkeypatch.setattr(hn, "company_attention", rec("hn", {"stories_90d": 1, "points_90d": 42, "top": []}))
    monkeypatch.setattr(github, "org_stats", rec("github", {"org": "acme-org", "stars": 10, "public_repos": 1, "last_push": "2026-12-01", "top_repos": []}))
    monkeypatch.setattr(web, "probe", rec("web", {"reachable": True, "voice_strong": 2}))
    return log


def _stamp(hours_ago):
    return (datetime.now(timezone.utc) - timedelta(hours=hours_ago)).isoformat()


def test_is_fresh_windows():
    assert enrich.is_fresh({"fetched_at": _stamp(1)}, 20)
    assert not enrich.is_fresh({"fetched_at": _stamp(30)}, 20)
    assert not enrich.is_fresh({"fetched_at": _stamp(1)}, 0)      # 0 = always refetch
    assert not enrich.is_fresh(None, 20)
    assert not enrich.is_fresh({"fetched_at": "garbage"}, 20)


def test_all_sources_fetched_when_nothing_is_stored(calls):
    sig, errors = enrich.enrich_entity(ENTITY, {}, ALL, _breakers())
    assert sorted(calls) == ["funding", "github", "hn", "news", "web"] and not errors
    assert sig["hn"]["points_90d"] == 42 and sig["github"]["stars"] == 10 and sig["web"]["reachable"]


def test_fresh_blocks_are_reused_per_source(calls):
    prev = {"hn": {"points_90d": 7, "fetched_at": _stamp(1)}, "web": {"reachable": True, "fetched_at": _stamp(100)},
            "github": {"stars": 3, "fetched_at": _stamp(30)}}
    refresh = {"news": 0, "hn": 20, "github": 20, "funding": 144, "web": 144}
    sig, _ = enrich.enrich_entity(ENTITY, prev, ALL, _breakers(), refresh)
    assert "hn" not in calls and "web" not in calls            # still fresh
    assert "github" in calls and "news" in calls               # stale / always-refresh
    assert sig["hn"]["points_90d"] == 7                        # reused untouched


def test_stale_funding_extractor_version_forces_refetch(calls):
    prev = {"funding": {"events": [], "fetched_at": _stamp(1), "v": enrich.FUNDING_VERSION - 1}}
    enrich.enrich_entity(ENTITY, prev, ALL, _breakers(), {"funding": 144})
    assert "funding" in calls


def test_failed_source_carries_previous_values_forward(monkeypatch, calls):
    monkeypatch.setattr(hn, "company_attention", lambda *a, **k: (_ for _ in ()).throw(FetchError("boom", 500)))
    prev = {"hn": {"points_90d": 99, "stories_90d": 3, "top": [], "fetched_at": _stamp(500)}}
    sig, errors = enrich.enrich_entity(ENTITY, prev, ALL, _breakers())
    assert sig["hn"]["points_90d"] == 99
    assert any(e.startswith("hn:") for e in errors)


def test_open_breaker_skips_a_rate_limited_source(calls):
    br = _breakers()
    br["news"].fails = br["news"].limit
    _, errors = enrich.enrich_entity(ENTITY, {}, ALL, br)
    assert "news" not in calls and any("rate-limited" in e for e in errors)

"""Parsers for each external source, run against canned payloads so they stay verified without the network."""
import json
import time
from datetime import datetime, timezone
from email.utils import format_datetime

from landscape import discover
from landscape.sources import github, hn, news, web, yc


def _rss(items):
    body = "".join(
        f"<item><title>{t}</title><link>{link}</link><pubDate>{format_datetime(d)}</pubDate><source>{s}</source></item>"
        for t, link, d, s in items)
    return f"<?xml version='1.0'?><rss><channel>{body}</channel></rss>".encode()


NOW = datetime.now(timezone.utc)


def test_news_search_parses_rss_and_strips_publisher_suffix(monkeypatch):
    monkeypatch.setattr(news, "fetch", lambda url, **k: _rss([("Vapi raises $50M - TechCrunch", "https://n/1", NOW, "TechCrunch")]))
    [item] = news.search("vapi")
    assert item["title"] == "Vapi raises $50M" and item["source"] == "TechCrunch" and item["date"] == NOW.date().isoformat()


def test_news_search_skips_items_with_unparseable_dates(monkeypatch):
    raw = b"<rss><channel><item><title>x</title><link>l</link><pubDate>not a date</pubDate></item></channel></rss>"
    monkeypatch.setattr(news, "fetch", lambda url, **k: raw)
    assert news.search("x") == []


def test_company_mentions_requires_name_voice_term_and_dedupes(monkeypatch):
    items = [
        ("Vapi launches new voice agent platform", "https://n/1", NOW, "A"),
        ("Vapi launches new voice agent platform!", "https://n/2", NOW, "B"),       # syndicated duplicate
        ("Vapi quarterly gardening tips", "https://n/3", NOW, "C"),                 # name but no voice term
        ("Unrelated voice AI story", "https://n/4", NOW, "D"),                      # voice but no name
    ]
    monkeypatch.setattr(news, "fetch", lambda url, **k: _rss(items))
    hits = news.company_mentions(["Vapi"])
    assert [h["link"] for h in hits] == ["https://n/1"]


def test_news_summary_counts_windows():
    now = datetime.now(timezone.utc)
    items = [{"title": "a", "link": "l", "source": "S1", "date": "d", "ts": now.timestamp() - 5 * 86400},
             {"title": "b", "link": "l", "source": "S2", "date": "d", "ts": now.timestamp() - 60 * 86400}]
    s = news.summarize(items, now)
    assert (s["mentions_30d"], s["mentions_90d"], s["publishers_90d"]) == (1, 2, 2)


def test_company_query_quotes_up_to_three_names():
    q = news.company_query(["A", "B", "C", "D"])
    assert '"A" OR "B" OR "C"' in q and '"D"' not in q


def test_hn_launch_parsing(monkeypatch):
    hits = [
        {"objectID": "1", "title": "Launch HN: Speko (YC S26) – OpenRouter for Voice AI", "url": "https://speko.example", "points": 118, "created_at": "2026-08-17T10:00:00Z"},
        {"objectID": "2", "title": "Launch HN: Gardenly (YC S26) – Smart plant watering", "url": "https://g.example", "points": 5, "created_at": "2026-08-18T10:00:00Z"},
        {"objectID": "3", "title": "Ask HN: what voice stack do you use?", "points": 9, "created_at": "2026-08-19T10:00:00Z"},
    ]
    monkeypatch.setattr(hn, "search", lambda q, days=90: hits)
    out = hn.launches(["q1", "q2"], 120)
    assert [o["name"] for o in out] == ["Speko"]            # dedupes across queries, drops non-voice and non-launch
    assert out[0]["source"]["yc"] == "YC S26" and out[0]["source"]["type"] == "launch-hn"


def test_hn_company_attention_filters_and_sums(monkeypatch):
    hits = [
        {"objectID": "1", "title": "Retell AI voice agents are here", "points": 100, "url": "https://x.com", "created_at": "2026-12-01T00:00:00Z"},
        {"objectID": "2", "title": "Retell shuts down", "points": 50, "url": "https://retellai.com/blog", "created_at": "2026-12-02T00:00:00Z"},
        {"objectID": "3", "title": "Retell a story about cats", "points": 900, "url": "https://cats.example", "created_at": "2026-12-03T00:00:00Z"},
    ]
    monkeypatch.setattr(hn, "search", lambda q, days=90: hits)
    out = hn.company_attention(["Retell AI", "Retell"], "https://retellai.com", 90)
    assert out["stories_90d"] == 2 and out["points_90d"] == 150


def test_yc_discover_filters_batches_status_and_relevance(monkeypatch):
    def co(name, batch, line, status="Active"):
        return {"name": name, "batch": batch, "one_liner": line, "long_description": line, "tags": [], "status": status,
                "website": f"https://{name.lower()}.example", "url": f"https://yc/{name}", "team_size": 3}
    data = [co("Voicey", "Summer 2026", "Voice agents for dental clinics"), co("OldVoice", "Winter 2020", "Voice agents for dental clinics"),
            co("Gardenly", "Summer 2026", "Plant watering"), co("DeadVoice", "Summer 2026", "Voice agents for clinics", "Inactive"),
            co("Newer", "Fall 2026", "Voice AI phone agent platform")]
    monkeypatch.setattr(yc, "cached_json", lambda url: data)
    names = {c["name"] for c in yc.discover(batches_back=2)}
    assert names == {"Voicey", "Newer"}


def test_yc_batch_ordering():
    assert yc._batch_key("Winter 2027") > yc._batch_key("Fall 2026") > yc._batch_key("Summer 2026") > yc._batch_key("Winter 2026")
    assert yc._short("Summer 2026") == "S26"


def test_github_discover_keeps_orgs_only_once(monkeypatch):
    def repo(owner, typ, stars):
        return {"owner": {"login": owner, "type": typ}, "name": "r", "html_url": f"https://github.com/{owner}/r", "description": "voice agent",
                "homepage": "", "topics": [], "stargazers_count": stars, "pushed_at": "2026-12-01T00:00:00Z"}
    monkeypatch.setattr(github, "fetch_json", lambda url: {"items": [repo("acme", "Organization", 500), repo("acme", "Organization", 400), repo("bob", "User", 900)]})
    monkeypatch.setattr(github, "_pause", lambda: None)
    out = github.discover(["q"], 100, 90)
    assert [o["name"] for o in out] == ["acme"] and out[0]["source"]["stars"] == 500


def test_github_org_stats_ignores_forks_and_archived(monkeypatch):
    repos = [{"name": "a", "stargazers_count": 10, "fork": False, "archived": False, "pushed_at": "2026-12-01T00:00:00Z", "html_url": "u"},
             {"name": "b", "stargazers_count": 999, "fork": True, "archived": False, "pushed_at": "2026-12-05T00:00:00Z", "html_url": "u"},
             {"name": "c", "stargazers_count": 999, "fork": False, "archived": True, "pushed_at": "2026-12-05T00:00:00Z", "html_url": "u"}]
    monkeypatch.setattr(github, "fetch_json", lambda url: repos)
    s = github.org_stats("acme")
    assert s["stars"] == 10 and s["public_repos"] == 1 and s["last_push"] == "2026-12-01"


PAGE = """<html><head><title>Acme | Voice AI agents</title><meta name="description" content="Voice agents that answer calls">
<script>var voice = 'voice agent voice agent';</script></head>
<body><a href="/pricing">Pricing</a><a href="https://docs.acme.example/">Docs</a><a href="/careers">Join us</a>
<h1>Acme builds voice AI for every phone call</h1></body></html>"""


def test_web_probe_extracts_evidence(monkeypatch):
    monkeypatch.setattr(web, "fetch_text", lambda url, **k: PAGE)
    p = web.probe("https://acme.example", "Acme")
    assert p["reachable"] and p["name_on_page"] and p["voice_strong"] >= 1
    assert p["has_pricing"] and p["has_docs"] and p["has_careers"]
    assert p["title"].startswith("Acme") and p["root_domain"] == "acme.example"


def test_web_probe_treats_bot_walls_as_reachable_but_blocked(monkeypatch):
    def boom(url, **k):
        raise web.FetchError("HTTP 403", 403)
    monkeypatch.setattr(web, "fetch_text", boom)
    p = web.probe("https://acme.example", "Acme")
    assert p["reachable"] and p["blocked"] and p["status"] == 403


def test_web_probe_reports_unreachable_sites(monkeypatch):
    def boom(url, **k):
        raise web.FetchError("dns failure")
    monkeypatch.setattr(web, "fetch_text", boom)
    assert web.probe("https://nope.example", "Nope")["reachable"] is False


def test_news_candidates_extract_names_and_funding(monkeypatch):
    items = [
        ("Iceland-based Treble raises $18 million for its voice simulation platform", "https://n/1", NOW, "EU"),
        ("How voice AI is changing banks", "https://n/2", NOW, "X"),
        ("Guava secures $12.5 million seed to scale AI voice agent platform", "https://n/3", NOW, "Y"),
    ]
    monkeypatch.setattr(news, "fetch", lambda url, **k: _rss(items))
    out = discover.news_candidates(["voice ai startup raises"], 90)
    by_name = {o["name"]: o for o in out}
    assert set(by_name) == {"Treble", "Guava"}
    assert by_name["Treble"]["funding"]["amount_usd"] == 18e6 and by_name["Guava"]["source"]["type"] == "funding"


def test_cached_json_roundtrip(tmp_path, monkeypatch):
    from landscape import http, paths
    monkeypatch.setattr(paths, "CACHE", tmp_path)
    calls = []
    monkeypatch.setattr(http, "fetch_json", lambda url, **k: calls.append(url) or {"n": len(calls)})
    assert http.cached_json("https://x/y.json") == {"n": 1}
    assert http.cached_json("https://x/y.json") == {"n": 1} and len(calls) == 1      # served from disk
    assert json.loads(next(tmp_path.iterdir()).read_text()) == {"n": 1}
    old = time.time() - 48 * 3600
    import os
    os.utime(next(tmp_path.iterdir()), (old, old))
    assert http.cached_json("https://x/y.json") == {"n": 2}                         # expired -> refetched

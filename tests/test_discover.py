from landscape import discover
from landscape.registry import Registry
from landscape.util import norm_name

TRACKED = [{"id": "vapi", "name": "Vapi", "website": "https://vapi.ai", "match": ["Vapi"], "aliases": []},
           {"id": "kore-ai", "name": "Kore.ai", "website": "https://kore.ai", "match": ["Kore.ai"], "aliases": [], "github": "Koredotcom"}]
CFG = {"discovery": {"enrich_top_n": 0, "min_keep_confidence": 0.3, "stale_days": 150, "promote_confidence": 0.8, "promote_requires_website": False}}


def test_norm_name_collapses_variants():
    assert norm_name("Skit.ai") == norm_name("Skit AI") == norm_name("skit")
    assert norm_name("Retell AI") == norm_name("Retell")


def test_registry_resolves_names_domains_github():
    r = Registry(TRACKED, [{"name": "Spam Corp"}])
    assert r.find("VAPI") == "vapi"
    assert r.find("Totally Different", "https://www.vapi.ai/pricing") == "vapi"
    assert r.find("Other", None, "koredotcom") == "kore-ai"
    assert r.find("Brand New") is None
    assert r.is_rejected("spam corp")
    assert r.find("Foo", "https://github.com/foo") is None


def test_plausible_name():
    assert discover.plausible_name("Speko")
    assert discover.plausible_name("Foo Labs")
    assert not discover.plausible_name("How this startup")
    assert not discover.plausible_name("a very long sentence that is clearly not a company name")


def _hit(name, **kw):
    base = {"name": name, "description": "Voice agents for dental clinics that answer patient calls", "website": "https://newco.example.io",
            "source": {"type": "yc", "url": f"https://yc/{name}", "date": "2026-12-01", "note": "YC S26"}}
    base.update(kw)
    return base


def test_run_dedupes_tracked_and_promotes_strong_candidates():
    hits = [_hit("Vapi"), _hit("NewCo"), _hit("NewCo", source={"type": "launch-hn", "url": "https://hn/1", "date": "2026-12-02", "note": "x"}),
            _hit("Gardening Bot", description="A bot that waters plants", source={"type": "news", "url": "u", "date": "2026-12-01", "note": "n"})]
    res = discover.run(CFG, TRACKED, [], [], promote=True, offline_raw=hits)
    names = {r["name"] for r in res["promoted"]} | {r["name"] for r in res["candidates"]}
    assert "Vapi" not in names
    assert "Gardening Bot" not in names
    promoted = {r["name"]: r for r in res["promoted"]}
    assert "NewCo" in promoted and promoted["NewCo"]["segment_guess"] == "healthcare-front-office"
    assert len(promoted["NewCo"]["sources"]) == 2
    company = discover.to_company(promoted["NewCo"])
    assert company["auto"] is True and company["segments"] == ["healthcare-front-office"]


def test_rejected_names_never_return():
    res = discover.run(CFG, TRACKED, [], [{"name": "NewCo"}], promote=True, offline_raw=[_hit("NewCo")])
    assert res["promoted"] == [] and res["candidates"] == []


def test_product_suffix_names_resolve_to_tracked_company():
    r = Registry(TRACKED)
    assert r.find("Vapi Labs") == "vapi"
    assert r.find("Vapi (formerly Foo)") == "vapi"
    assert r.find("Va") is None

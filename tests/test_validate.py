from landscape import store
from landscape.validate import validate


def _with(sandbox, mutate):
    rows = store.load_companies()
    mutate(rows)
    store.save_companies(rows)
    return validate()


def test_clean_sandbox_is_valid(sandbox):
    assert validate() == []


def test_bad_types_and_formats_are_reported(sandbox):
    def mutate(rows):
        rows[0].update({"id": "Bad ID", "website": "alpha.example", "hot": "yes", "funding_usd": -5, "github": "https://github.com/x",
                        "aliases": "not-a-list"})
    msgs = "\n".join(_with(sandbox, mutate))
    for expected in ("lowercase slug", "full http(s)://", "hot must be", "funding_usd", "org name", "aliases must be a list"):
        assert expected in msgs


def test_shared_match_terms_domains_and_github_orgs_collide(sandbox):
    def mutate(rows):
        rows[1]["match"] = ["Alpha Voice"]
        rows[1]["website"] = "https://www.alpha.example/x"
        rows[0]["github"] = rows[1]["github"] = "SameOrg"
    msgs = "\n".join(_with(sandbox, mutate))
    assert "share the same name/alias/match term" in msgs
    assert "share the same website domain" in msgs
    assert "share the same GitHub org" in msgs


def test_orphan_signals_and_tracked_rejections_are_reported(sandbox):
    signals = store.load_signals()
    signals["ghost"] = {"updated": "2026-01-01"}
    store.save_signals(signals)
    store.save_rejected([{"name": "Alpha Voice", "reason": "x"}])
    msgs = "\n".join(validate())
    assert "unknown ids: ghost" in msgs and "also a tracked company" in msgs


def test_candidate_with_unknown_segment_is_reported(sandbox):
    store.save_candidates([{"id": "c1", "name": "C1", "confidence": 0.5, "segment_guess": "nope"}])
    assert any("unknown segment_guess" in m for m in validate())


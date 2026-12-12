import json

from landscape import cli, paths, store


def run(*argv):
    return cli.main(list(argv))


def test_paths_follow_use_root(sandbox):
    assert paths.COMPANIES == sandbox / "data" / "companies.yaml"
    assert paths.DOCS == sandbox / "docs"


def test_add_creates_a_valid_company_and_rejects_duplicates(sandbox, capsys):
    assert run("add", "Delta Calls", "--segment", "home-services", "--website", "https://delta.example") == 0
    added = {c["id"]: c for c in store.load_companies()}["delta-calls"]
    assert added["segments"] == ["home-services"] and added["kind"] == "startup"
    assert run("add", "Delta Calls", "--segment", "home-services") == 1
    assert "already exists" in capsys.readouterr().err


def test_add_with_unknown_segment_fails_validation(sandbox, capsys):
    assert run("add", "Epsilon", "--segment", "nonsense") == 1
    assert "unknown segment" in capsys.readouterr().err


def test_promote_moves_a_candidate_into_the_tracked_list(sandbox):
    store.save_candidates([{"id": "newco", "name": "NewCo", "website": "https://newco.example", "confidence": 0.6,
                            "segment_guess": "insurance", "signals": ["yc"], "description": "voice agents"}])
    assert run("promote", "newco") == 0
    assert "newco" in {c["id"] for c in store.load_companies()}
    assert store.load_candidates() == []


def test_promote_without_a_segment_asks_for_one(sandbox, capsys):
    store.save_candidates([{"id": "x", "name": "X", "confidence": 0.5, "signals": []}])
    assert run("promote", "x") == 1
    assert run("promote", "x", "--segment", "india") == 0


def test_reject_is_remembered(sandbox):
    store.save_candidates([{"id": "spam", "name": "Spam Corp", "confidence": 0.5}])
    assert run("reject", "spam", "--reason", "not voice") == 0
    assert store.load_candidates() == []
    assert store.load_rejected()[0]["name"] == "Spam Corp"


def test_validate_reports_problems_with_a_nonzero_exit(sandbox, capsys):
    assert run("validate") == 0
    rows = store.load_companies()
    rows[0]["segments"] = ["nope"]
    store.save_companies(rows)
    assert run("validate") == 1
    assert "unknown segment" in capsys.readouterr().out


def test_score_renders_every_artifact(sandbox):
    assert run("score") == 0
    readme = (sandbox / "README.md").read_text()
    assert "Alpha Voice" in readme and "<!-- landscape:leaderboard:end -->" in readme
    assert (sandbox / "LANDSCAPE.md").read_text().startswith("# Full landscape")
    data = json.loads((sandbox / "docs" / "data" / "landscape.json").read_text())
    assert [c["id"] for c in data["companies"]][0] in {"alpha", "beta", "gamma"}
    assert (sandbox / "docs" / "data.js").read_text().startswith("window.LANDSCAPE = ")
    assert (sandbox / "data" / "exports" / "companies.csv").exists()
    assert list((sandbox / "data" / "history").glob("*.json"))


def test_score_is_idempotent(sandbox):
    run("score")
    first = {p.name: p.read_text() for p in (sandbox / "data" / "exports").iterdir()} | {"README": (sandbox / "README.md").read_text()}
    run("score")
    second = {p.name: p.read_text() for p in (sandbox / "data" / "exports").iterdir()} | {"README": (sandbox / "README.md").read_text()}
    assert first == second


def test_rescore_uses_the_date_of_the_last_update(sandbox):
    run("score")
    data = json.loads((sandbox / "docs" / "data" / "landscape.json").read_text())
    assert data["date"] == "2026-12-10"

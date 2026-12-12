from datetime import date

from landscape import score, store

CFG = store.load_scoring()
DAY = date(2026, 12, 12)


def _company(**kw):
    base = {"id": "x", "name": "X", "kind": "startup", "segments": ["india"], "maps": ["a"], "hot": False, "website": "https://x.com"}
    base.update(kw)
    return base


def test_more_press_scores_higher():
    quiet = {"news": {"mentions_30d": 0, "mentions_90d": 1}}
    loud = {"news": {"mentions_30d": 25, "mentions_90d": 70}}
    a = score.composite(score.components(_company(), quiet, CFG, DAY), CFG["weights"])[0]
    b = score.composite(score.components(_company(), loud, CFG, DAY), CFG["weights"])[0]
    assert b > a


def test_missing_data_is_not_penalised():
    comp = score.components(_company(kind="bigtech"), {}, CFG, DAY)
    assert comp["funding"] is None and comp["open_source"] is None
    s, coverage = score.composite(comp, CFG["weights"])
    assert 0 < coverage < 1 and s > 0


def test_funding_only_applies_to_startups_and_scaleups():
    sig = {"funding": {"events": [{"amount_usd": 100e6, "date": "2026-06-01", "title": "t", "link": "l"}]}}
    assert score.components(_company(kind="startup"), sig, CFG, DAY)["funding"] > 0.5
    assert score.components(_company(kind="incumbent"), sig, CFG, DAY)["funding"] is None


def test_old_funding_expires():
    sig = {"funding": {"events": [{"amount_usd": 100e6, "date": "2023-01-01", "title": "t", "link": "l"}]}}
    assert score.components(_company(), sig, CFG, DAY)["funding"] is None


def test_ranking_tiers_and_movement():
    cos = [_company(id=f"c{i}", name=f"C{i}") for i in range(10)]
    sigs = {f"c{i}": {"news": {"mentions_30d": i * 3, "mentions_90d": i * 8}} for i in range(10)}
    rows = score.score_all(cos, sigs, CFG, None, DAY)
    assert [r["id"] for r in rows][0] == "c9" and rows[0]["rank"] == 1 and rows[0]["tier"] == "Leader"
    assert rows[-1]["tier"] == "Watch"
    prev = {"companies": {r["id"]: {"rank": r["rank"], "score": r["score"]} for r in rows}}
    prev["companies"].pop("c9")
    prev["companies"]["c0"]["rank"] = 1
    again = {r["id"]: r for r in score.score_all(cos, sigs, CFG, prev, DAY)}
    assert again["c9"]["new"] and again["c0"]["rank_change"] < 0


def test_weights_sum_to_one():
    assert abs(sum(CFG["weights"].values()) - 1) < 1e-9

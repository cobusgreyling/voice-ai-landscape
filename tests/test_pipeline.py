from landscape import pipeline


def test_offline_rescore_builds_a_consistent_bundle():
    b = pipeline.rescore(write=False)["bundle"]
    cos = b["companies"]
    assert len(cos) == b["stats"]["companies"] >= 170
    assert [c["rank"] for c in cos] == list(range(1, len(cos) + 1))
    assert all(0 <= c["score"] <= 100 for c in cos)
    assert {c["tier"] for c in cos} <= {"Leader", "Contender", "Emerging", "Watch"}
    seg_ids = {s["id"] for s in b["segments"]}
    assert all(set(c["segments"]) <= seg_ids for c in cos)
    for c in cos:
        for sid, r in c["segment_rank"].items():
            assert 1 <= r <= sum(1 for x in cos if sid in x["segments"])
    assert {s["quadrant"] for s in b["segments"]} <= {"Hot and open", "Hot and crowded", "Mature and crowded", "Quiet"}


def test_offline_rescore_is_deterministic():
    a = pipeline.rescore(write=False)["bundle"]
    b = pipeline.rescore(write=False)["bundle"]
    a.pop("generated"), b.pop("generated")
    assert a == b

from landscape import store
from landscape.validate import validate


def test_seed_data_is_valid():
    assert validate() == []


def test_seed_covers_both_source_maps():
    companies = store.load_companies()
    maps = {m for c in companies for m in c.get("maps", [])}
    assert {"dealroom-2026", "superbryn-2026-12"} <= maps
    assert len(companies) >= 170


def test_every_segment_has_members():
    tax = store.load_taxonomy()
    used = {s for c in store.load_companies() for s in c["segments"]}
    # the fallback segment only fills when discovery finds companies it cannot place
    assert {s["id"] for s in tax["segments"]} - {"horizontal-voice-agents"} <= used


def test_hot_flags_survive_from_dealroom_map():
    hot = {c["name"] for c in store.load_companies() if c.get("hot")}
    assert {"Retell AI", "Rime", "Krisp", "Coval", "Gnani.ai", "Loman.ai"} <= hot

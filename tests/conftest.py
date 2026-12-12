import shutil
import sys
from pathlib import Path

import pytest

REPO = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO))

from landscape import classify, paths, store  # noqa: E402

README = """# T
<!-- landscape:stats:start -->
<!-- landscape:stats:end -->
<!-- landscape:leaderboard:start -->
<!-- landscape:leaderboard:end -->
<!-- landscape:rising:start -->
<!-- landscape:rising:end -->
<!-- landscape:movers:start -->
<!-- landscape:movers:end -->
<!-- landscape:funding:start -->
<!-- landscape:funding:end -->
<!-- landscape:segments:start -->
<!-- landscape:segments:end -->
<!-- landscape:watchlist:start -->
<!-- landscape:watchlist:end -->
"""

SEED = [
    {"id": "alpha", "name": "Alpha Voice", "website": "https://alpha.example", "kind": "startup", "segments": ["home-services"], "hot": True, "maps": ["m1"]},
    {"id": "beta", "name": "Beta Speech", "website": "https://beta.example", "kind": "scaleup", "segments": ["text-to-speech", "speech-recognition"], "hot": False, "maps": ["m1", "m2"]},
    {"id": "gamma", "name": "Gamma Cloud", "website": "https://gamma.example", "kind": "bigtech", "segments": ["telephony-transport"], "hot": False, "maps": ["m2"]},
]
SIGNALS = {
    "alpha": {"news": {"mentions_30d": 5, "mentions_90d": 12, "publishers_90d": 3, "latest": [], "fetched_at": "2026-12-01T00:00:00+00:00"}, "updated": "2026-12-10T00:00:00+00:00"},
    "beta": {"news": {"mentions_30d": 1, "mentions_90d": 2, "publishers_90d": 1, "latest": [], "fetched_at": "2026-12-01T00:00:00+00:00"},
             "funding": {"events": [{"amount_usd": 20e6, "round": "Series A", "title": "Beta Speech raises $20M", "link": "https://x/1", "date": "2026-11-01", "source": "x"}], "v": 3, "fetched_at": "2026-12-01T00:00:00+00:00"},
             "updated": "2026-12-10T00:00:00+00:00"},
    "gamma": {"updated": "2026-12-10T00:00:00+00:00"},
}


@pytest.fixture()
def sandbox(tmp_path):
    """An isolated copy of the engine's data directory with three companies; restores the real paths afterwards."""
    original = paths.ROOT
    (tmp_path / "data").mkdir()
    for name in ("taxonomy.yaml", "scoring.yaml"):
        shutil.copy(REPO / "data" / name, tmp_path / "data" / name)
    (tmp_path / "README.md").write_text(README, encoding="utf-8")
    paths.use_root(tmp_path)
    classify.taxonomy.cache_clear()
    store.save_companies([dict(c) for c in SEED])
    store.save_signals(SIGNALS)
    yield tmp_path
    paths.use_root(original)
    classify.taxonomy.cache_clear()

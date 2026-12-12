"""Filesystem layout. Everything is derived from one root so the engine can run against any checkout.

Set LANDSCAPE_ROOT to point the CLI at another data directory (a fork, or a scratch copy for experiments).
"""
import os
from pathlib import Path

ROOT = DATA = DOCS = REPORTS = CACHE = Path()
TAXONOMY = SCORING = COMPANIES = CANDIDATES = REJECTED = SIGNALS = HISTORY = EXPORTS = Path()


def use_root(root: Path | str) -> Path:
    """(Re)point every path constant at `root`. Used at import time and by tests."""
    global ROOT, DATA, DOCS, REPORTS, CACHE
    global TAXONOMY, SCORING, COMPANIES, CANDIDATES, REJECTED, SIGNALS, HISTORY, EXPORTS
    ROOT = Path(root).resolve()
    DATA, DOCS, REPORTS, CACHE = ROOT / "data", ROOT / "docs", ROOT / "reports", ROOT / ".cache"
    TAXONOMY, SCORING = DATA / "taxonomy.yaml", DATA / "scoring.yaml"
    COMPANIES, CANDIDATES, REJECTED = DATA / "companies.yaml", DATA / "candidates.yaml", DATA / "rejected.yaml"
    SIGNALS, HISTORY, EXPORTS = DATA / "signals.json", DATA / "history", DATA / "exports"
    return ROOT


use_root(os.environ.get("LANDSCAPE_ROOT") or Path(__file__).resolve().parent.parent)

from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
DOCS = ROOT / "docs"
REPORTS = ROOT / "reports"
CACHE = ROOT / ".cache"

TAXONOMY = DATA / "taxonomy.yaml"
SCORING = DATA / "scoring.yaml"
COMPANIES = DATA / "companies.yaml"
CANDIDATES = DATA / "candidates.yaml"
REJECTED = DATA / "rejected.yaml"
SIGNALS = DATA / "signals.json"
HISTORY = DATA / "history"
EXPORTS = DATA / "exports"

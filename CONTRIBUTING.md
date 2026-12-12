# Contributing

The landscape is only as good as its data. Corrections are the most valuable contribution.

## Add or fix a company

Edit [`data/companies.yaml`](data/companies.yaml) (field reference: [docs/DATA_SCHEMA.md](docs/DATA_SCHEMA.md); or run `python -m landscape add "Name" --segment <id> --website https://...`):

```yaml
- id: acme-voice            # lowercase slug, unique
  name: Acme Voice
  website: https://acme.example
  kind: startup             # bigtech | modellab | incumbent | scaleup | startup | oss
  segments: [home-services] # ids from data/taxonomy.yaml
  github: acme-voice        # optional GitHub org
  match: [Acme Voice]       # strings a headline must contain; qualify generic names ("Air AI", not "Air")
  funding_usd: 25000000     # optional curated largest recent round
  funding_note: Series A, announced on the company blog
  hot: false
  maps: []
```

Then run:

```bash
pip install -r requirements.txt pytest
python -m landscape validate
python -m pytest
python -m landscape update --no-discover --only acme-voice   # optional: pull its signals
```

## Develop

`make setup`, then `make test`, `make lint`, `make score` (offline re-render), `make serve` (preview the site). The test suite never touches the real data: `tests/conftest.py` builds an isolated sandbox via `landscape.paths.use_root`. You can do the same by hand with `LANDSCAPE_ROOT=/path/to/copy python -m landscape ...`.

## Review the discovery queue

`python -m landscape candidates` lists what the engine found. `promote` and `reject` move entries; rejections are remembered in `data/rejected.yaml` so they never come back.

## Change the scoring

All weights and caps are in [`data/scoring.yaml`](data/scoring.yaml). After editing, `python -m landscape score` re-ranks offline. Please explain the reasoning in the PR; scoring changes shift every rank.

## Add a data source

Sources live in `landscape/sources/`. A signal source returns a plain dict that `landscape/enrich.py` stores under the company id; a discovery source returns candidate dicts (`name`, `description`, `website`, `source`). Keep sources keyless where possible and make failures non-fatal: a failing source must carry old values forward, never zero them.

## Automated updates

The weekly workflow commits data changes to `main`. If you are editing `companies.yaml` while it runs, expect a trivial rebase.

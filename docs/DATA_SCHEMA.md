# Data schema

Every file under `data/` is plain YAML or JSON. `python -m landscape validate` (run in CI) enforces the rules below.

## `data/companies.yaml` (hand-curated source of truth)

| Field | Type | Required | Notes |
|---|---|---|---|
| `id` | slug | yes | lowercase `a-z0-9-`, unique. Also the key in `signals.json`. |
| `name` | string | yes | Display name, unique (case-insensitive). |
| `kind` | enum | yes | `bigtech`, `modellab`, `incumbent`, `scaleup`, `startup`, `oss`. Drives the scale prior and whether funding applies. |
| `segments` | list | yes | Ids from `data/taxonomy.yaml`. A company may sit in several. |
| `website` | URL | no | Full `http(s)://` URL. Powers the product-evidence signal. Unique per company by root domain. |
| `github` | string | no | GitHub **org name** (not a URL). Unique per company. |
| `match` | list | no | Strings a headline must contain to count as this company. Qualify generic names ("Air AI", not "Air"). Defaults to `name` plus `aliases`. |
| `aliases`, `products` | list | no | Other names / product names. Aliases take part in de-duplication. |
| `hot` | bool | no | Analyst "hot" flag. |
| `maps` | list | no | Analyst maps that list the company. Each extra map raises the consensus score. |
| `funding_usd`, `funding_note` | number, string | no | Curated largest recent round in USD; overrides headline detection. |
| `auto` | bool | no | Set by discovery on auto-promoted companies. |
| `added`, `note` | string | no | Provenance. |

No two companies may share a normalised name/alias/match term, website root domain or GitHub org; otherwise they would steal each other's signals.

## `data/taxonomy.yaml`

`layers` (id, name, description), `segments` (id, layer, name, description, `keywords` for the classifier) and `voice_terms` (`strong` / `weak`) used to decide whether text is about voice AI at all.

## `data/scoring.yaml`

Weights (must sum to 1), log-scale caps, the kind prior (every kind must be present), tier cut-offs, segment heat settings, per-source `refresh_hours`, and the `discovery` thresholds. See [METHODOLOGY.md](METHODOLOGY.md).

## `data/candidates.yaml` (generated)

Discovery queue: `id`, `name`, `website`, `description`, `confidence`, `segment_guess`, `signals` (source types), `sources` (evidence with URLs), `first_seen`, `last_seen`, optional `funding`. Promote or reject with the CLI rather than editing by hand.

## `data/rejected.yaml`

`name`, `reason`, `date`. A rejected name is never proposed again and may not also be a tracked company.

## `data/signals.json` (generated)

Keyed by company or candidate id. Blocks: `news`, `funding` (with extractor version `v`), `hn`, `github`, `web`, each with `fetched_at`, plus `updated`. A source that fails keeps its previous block. Entries for ids that no longer exist are flagged by `validate`.

## `data/history/YYYY-MM-DD.json` (generated)

Per-run snapshot (`companies` rank/score/tier, candidate ids, funding links) used for rank movement and "new funding" detection.

## Outputs (generated, do not edit)

`README.md` blocks between `<!-- landscape:NAME:start/end -->`, `LANDSCAPE.md`, `docs/data.js`, `docs/data/landscape.json`, `data/exports/*.csv`, `reports/*.md`.

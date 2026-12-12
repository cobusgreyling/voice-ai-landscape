# Methodology

Everything below is implemented in [`landscape/`](../landscape) and configured in [`data/scoring.yaml`](../data/scoring.yaml). Change a number there and `python -m landscape score` re-ranks the whole landscape offline.

## What is tracked

- **Companies** live in `data/companies.yaml`, grouped into **29 segments** (`data/taxonomy.yaml`) in two layers: *infrastructure* (orchestration, speech-to-speech, reasoning, TTS, ASR, audio/turn detection, telephony, evaluation) and *application* (verticals and horizontals).
- A company can sit in several segments. A *kind* places it on a rough maturity scale: `bigtech`, `modellab`, `incumbent`, `scaleup`, `startup`, `oss`.
- Seed data comes from two analyst maps. `maps` records which ones list the company; `hot` carries the Dealroom flame marker.

## Signals collected (no API keys required)

| Signal | Source | What is measured |
|---|---|---|
| Press | Google News RSS | Headlines in the last 30 and 90 days that name the company **and** contain a voice-AI term. Syndicated duplicates are collapsed. Ambiguous names (Air, Kea, Alta ...) use a qualified `match` list. |
| Funding | Google News RSS | Headlines of the form "*Company* raises $X ..." where the company is the grammatical subject. Events accumulate across runs and expire after 24 months. A curated `funding_usd` field overrides detection. |
| Developer attention | Hacker News (Algolia) | Points on stories in the last 90 days that name the company (and mention voice or link to its domain). |
| Open source | GitHub API | Stars across the org's non-fork repositories and recency of the latest push. Only for companies with a `github` org. |
| Product evidence | Company website | Reachable, voice-relevant copy, links to pricing, docs and careers. Sites that block bots count as reachable. |
| Consensus | The data itself | How many analyst maps list the company, the hot flag, and how many segments it spans. |

## Score (0-100)

Each component is scaled 0..1 on a **log scale with fixed caps**, so one viral week cannot dominate and scores stay comparable across runs:

| Component | Default weight | Notes |
|---|--:|---|
| Press momentum | 0.28 | 65% weight on 30-day mentions, 35% on 90-day |
| Funding | 0.20 | Largest round in 24 months, log-scaled between $0.5M and $3B. Startups and scale-ups only |
| Analyst consensus | 0.15 | Base 0.20, +0.35 per extra map, +0.25 if hot, +0.12 per extra segment (max 3) |
| Product evidence | 0.12 | Live site 0.4, voice copy 0.3, pricing/docs/careers 0.1 each |
| Open source | 0.10 | 70% stars (log), 30% recency. Only with a GitHub org |
| Scale prior | 0.10 | Bigtech 1.0, model lab 0.9, incumbent 0.85, scale-up 0.6, OSS 0.4, startup 0.25 |
| Hacker News | 0.05 | Points over 90 days, log-scaled |

**Missing data is never a penalty.** If a component does not apply (funding for Microsoft, GitHub for a company with no public org) or has no data yet, it is dropped and the remaining weights are re-normalised. Each company's `coverage` shows how much of the weight was backed by real data; the interactive map displays it.

**Tiers** are percentile bands of the overall rank: Leader (top 10%), Contender (next 20%), Emerging (next 35%), Watch (rest).

## Segment dynamics

For each segment: company count, hot count, 30-day press total, and funding detected over 24 months. **Heat** = 100 x (0.6 x sqrt(press / max) + 0.4 x sqrt(funding / max)). Segments are *hot* when heat is above the median and at least 20 (so a quiet field is never called hot just because everything is quiet); above the median company count are *crowded*. A company that spans several segments (ElevenLabs sits in three) is counted in each, so segment funding totals overlap; the headline funding figure on the site de-duplicates nothing and is a rough size indicator. That yields the four positions on the market map: *Hot and open*, *Hot and crowded*, *Mature and crowded*, *Quiet*.

## Discovery of new players

Four independent sources are scanned each run:

1. **Y Combinator directory** (community mirror): companies in the most recent batches whose pitch is about voice AI.
2. **Launch HN / Show HN**: stories titled `Launch HN: Name (YC ..) - description` with voice terms.
3. **GitHub**: organisation-owned repositories matching voice-agent queries with a minimum star count and recent pushes.
4. **Funding headlines**: Google News queries for "voice AI startup raises" and variants; the company is the subject phrase before the funding verb.

Hits are de-duplicated against tracked companies (by normalised name, alias, domain and GitHub org) and against `data/rejected.yaml`, then merged so one company seen by several sources becomes one candidate with several pieces of evidence.

**Confidence (0..1)** = 0.40 x voice relevance of the description + source bonuses (YC 0.20, funding headline 0.20, Launch HN 0.15, GitHub 0.15, press 0.05) + 0.10 per additional independent source (max 2) + 0.05 for a classifiable segment + 0.15 if the website itself talks about voice (-0.10 if the name is absent from the page).

A candidate is **auto-promoted** when confidence is at least 0.70, its website verifies, a segment can be inferred, and it has a strong source (YC, funding headline, Launch HN) or at least two independent sources. Promoted companies carry `auto: true` and a note naming their evidence, so humans can audit them. Everything else waits in `data/candidates.yaml`; candidates unseen for 150 days or below 0.30 confidence are dropped.

## Known limitations (read before betting a strategy on this)

- **Press volume is a proxy for attention, not revenue.** Quiet, profitable companies rank low; heavily covered ones rank high. Add `funding_usd` or open an issue when you know better.
- **Funding detection is headline-based.** It misses undisclosed rounds, can miss rounds reported without an amount, and cannot see total funding raised, only the largest recent round it found.
- **Name collisions.** Generic names are guarded by qualified match terms and voice co-occurrence, but errors are possible. Check the evidence links in the company drawer.
- **Segment classification of discovered companies is keyword-based.** It is right often enough to be useful and wrong often enough that humans should skim `data/candidates.yaml` and the auto-promoted entries.
- **The analyst maps are samples.** Dealroom's map claims 301 companies but publishes a subset; discovery exists to close that gap, not to claim completeness.
- **Relative, not absolute.** Scores say who is ahead within this universe, today.

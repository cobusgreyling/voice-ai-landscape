.PHONY: help setup test lint fmt validate score update refresh serve

PY ?= python3

help:  ## list targets
	@grep -E '^[a-z-]+:.*##' $(MAKEFILE_LIST) | awk -F':.*## ' '{printf "  %-10s %s\n", $$1, $$2}'

setup:  ## install runtime and dev dependencies
	$(PY) -m pip install -r requirements.txt pytest ruff

test:  ## run the unit tests
	$(PY) -m pytest -q

lint:  ## static checks (ruff)
	ruff check landscape tests

fmt:  ## apply safe auto-fixes (imports, upgrades)
	ruff check --fix landscape tests

validate:  ## data integrity checks
	$(PY) -m landscape validate

score:  ## re-score and re-render offline from stored signals (seconds)
	$(PY) -m landscape score

update:  ## full refresh: discover + enrich + score + render (10-15 min)
	$(PY) -m landscape update

refresh:  ## quick refresh: skip anything fetched in the last 20 hours
	$(PY) -m landscape update --max-age-hours 20

serve:  ## preview the interactive site at http://localhost:8000
	$(PY) -m http.server 8000 --directory docs

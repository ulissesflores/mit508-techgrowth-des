# Contributing

**English** · [Português (Brasil)](docs/community/CONTRIBUTING.pt-BR.md) · [Español](docs/community/CONTRIBUTING.es.md) · [Italiano](docs/community/CONTRIBUTING.it.md) · [עברית](docs/community/CONTRIBUTING.he.md)

Thank you for looking. This is a simulation study whose published numbers come from seeded runs, so a few rules differ from an ordinary project.

## Setup

```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt   # Python 3.10, 3.11 or 3.12; ruff is pinned in this file
```

## The gate

Every change must leave all of these green (they are what the CI runs):

```bash
ruff check src/ tests/ scripts/ assets/
pytest tests/ assets/brand -v --tb=short
python -m src.main   # the full run; the CI runs a 5-second version of it
```

## Rules

1. **Every published number is traceable to a seeded run.** The table in the README comes from `output/multi_seed.json`, written by `python scripts/multi_seed.py` (seeds 42 to 51). Regenerate it; never edit it by hand. If a number changes, say why in the pull request. New functionality (a script, a check, a figure) comes with a test in `tests/`, added in the same pull request; the CI runs the suite on every pull request.
2. **Never rewrite the archived release.** Version 1.0.0 (tag `v1.0.0`, DOI 10.5281/zenodo.19244059) stays as it was archived; a correction goes in a new commit with the reason, not in place.
3. **Keep runs deterministic.** A change to the simulation must keep the same seed giving the same result, and a behaviour change needs a test in `tests/test_simulation.py`.
4. **No private data.** No personal paths, tokens or private e-mail addresses; the author's public metadata is the only exception.

## Welcome

A command from the documentation that fails; a figure or a number that does not match what the code produces; a dependency problem; a modelling disagreement, as a public issue.

## Pull requests

Describe what changed and why in a few lines. Keep commits small; commit messages are in English, imperative, with a title of at most 50 characters. Changes reach `main` only through a pull request that passes the CI checks.

By contributing you agree that your contribution is licensed under Apache-2.0, as stated in `LICENSE`.

## Security

Report vulnerabilities privately; see `SECURITY.md`.

Participation is governed by the [Code of Conduct](CODE_OF_CONDUCT.md).

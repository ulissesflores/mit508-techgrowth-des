<!--
SPDX-License-Identifier: CC-BY-4.0
SPDX-FileCopyrightText: 2026 Carlos Ulisses Flores (Codex Hash Ltda.)
-->

# 3. The README pictures are drawn from the results and locked by a test

- Status: accepted
- Date: 2026-12-22

## Context

The README had no picture and gave the results as a table only, in English only. A reader who looks at one picture should
see the finding, and that finding is easy to overstate: one seed gives a very different p99 from another. The numbers
in a picture must therefore come from the results file, never be typed.

## Decision

1. `assets/brand/make_brand.py` reads `output/multi_seed.json` and `src/config.py` and draws, for each of the five
   languages (English, Portuguese, Spanish, Italian, Hebrew, right to left) and each theme (light, dark), a banner, four
   cards and a chart of the p99 of each seed. It also writes `assets/brand/facts.json`, the numbers it printed.
2. `assets/brand/test_brand_numbers.py` recomputes each number from the ten per-seed rows and from the configuration by
   another route and checks that the banner tag, the cards and the chart print it, and that each chart label names the
   seed whose p99 follows it. `assets/brand/test_readme_numbers.py` checks that the README tables and sentences state the
   numbers of `output/multi_seed.json` and `src/config.py` and that the five READMEs carry the same numbers. The CI runs
   both with `tests/`. They do not check the wording of the translations.
3. `assets/demo/*.tape` are the scripts of the two terminal recordings (light and dark), made with `vhs`; the recording
   runs the tests and the multi-seed script and compares the regenerated table with the committed one (`git diff` against `HEAD`).
4. The README is written in English first and translated into four languages; a second model read each translation
   against the English text.
5. Nothing here changes the simulation, its configuration or `output/`.

## Alternatives considered

- Draw the pictures by hand or in a design tool: rejected, a number could drift from the data without any test noticing.
- Keep the README as a single English table: rejected, it hides the spread between seeds, which is the main result.

## Consequences

- A change to the results file or to the configuration fails the picture tests until the pictures are redrawn
  (`python assets/brand/make_brand.py`) and the README is updated.
- The pictures and recordings add about 0.4 MB of text and image files to the repository.

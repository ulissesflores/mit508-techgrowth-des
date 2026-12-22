# SPDX-License-Identifier: Apache-2.0
# Copyright 2026 Carlos Ulisses Flores (Codex Hash Ltda.)
"""Lock the numbers drawn in the README pictures to the committed results.

Purpose
-------
``assets/brand/make_brand.py`` reads ``output/multi_seed.json`` and ``src/config.py`` and draws the
banner, the cards and the chart. This test recomputes each drawn number from the same files by an
independent route and checks that every picture prints it.

How to run
----------
``python -m pytest assets/brand`` from the repository root.

Status
------
Presentation checks; the simulation itself is covered by ``tests/``.

Author
------
Carlos Ulisses Flores, ORCID 0000-0002-6034-7765.
https://github.com/ulissesflores/mit508-techgrowth-des
"""

import json
import math
import re
import statistics
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(HERE))

import make_brand


def _per_seed() -> list[dict]:
    """Return the per-seed rows of the committed ``output/multi_seed.json``."""
    data = json.loads((ROOT / "output" / "multi_seed.json").read_text(encoding="utf-8"))
    return data["per_seed"]


def test_card_numbers_come_from_the_per_seed_rows() -> None:
    """Mean compliance, mean p99 and their spread, recomputed from the ten rows."""
    f = make_brand.measure()
    rows = _per_seed()
    assert [r["seed"] for r in rows] == list(range(42, 52)) == f["seeds"]
    sla = [r["sla_compliance_pct"] for r in rows]
    p99 = [r["p99_latency_ms"] / 1000 for r in rows]
    assert math.isclose(f["sla_mean"], statistics.fmean(sla))
    assert (round(f["sla_mean"], 1), round(min(sla), 1), round(max(sla), 1)) == (
        19.1,
        17.0,
        21.8,
    )
    assert math.isclose(f["p99_mean_s"], statistics.fmean(p99))
    assert (round(f["p99_mean_s"], 1), round(min(p99), 1), round(max(p99), 1)) == (
        3.9,
        2.5,
        6.0,
    )
    assert round(max(p99) / min(p99), 1) == 2.4 == round(f["p99_spread_x"], 1)


def test_utilisation_is_the_burst_rate_over_the_capacity() -> None:
    """The 1.08 of card 3 is arrivals over capacity, from the service-time mean of the config."""
    f = make_brand.measure()
    cfg = make_brand.ExperimentConfig()
    mean_ms = (8.0 * math.exp(0.5**2 / 2) + 15.0 * math.exp(0.3**2 / 2)) * (
        1 + 0.003 * 19
    )
    assert round(mean_ms, 2) == 26.17
    capacity = cfg.num_cells * cfg.consumers_per_cell * 1000 / mean_ms
    assert round(capacity, -1) == 5350 and abs(f["capacity_eps"] - capacity) < 1e-6
    assert round(cfg.burst_rate_eps / capacity, 2) == 1.08 == round(f["rho"], 2)


def test_chart_rows_are_the_target_and_the_ten_seeds() -> None:
    """One bar for the 0.3 s target, then the p99 of each seed in seconds."""
    f = make_brand.measure()
    rows = [r["value"](f) for r in make_brand.SPEC["chart"]["rows"]]
    assert len(rows) == 11 and rows[0] == 0.3
    assert rows[1:] == [r["p99_latency_ms"] / 1000 for r in _per_seed()]


def test_committed_facts_are_current() -> None:
    """``facts.json`` equals what ``measure()`` returns now."""
    committed = json.loads((HERE / "facts.json").read_text(encoding="utf-8"))
    assert committed == make_brand.measure()


def test_images_show_the_numbers() -> None:
    """Every card and chart row, in every language and theme, prints the number it claims."""
    f = make_brand.measure()
    for lang in make_brand.LANGS:
        for theme in make_brand.THEMES:
            cards = (HERE / f"cards-{lang}-{theme}.svg").read_text(encoding="utf-8")
            for card in make_brand.SPEC["cards"]:
                assert card["value"](f, lang) in cards
            chart = (HERE / f"chart-{lang}-{theme}.svg").read_text(encoding="utf-8")
            for row in make_brand.SPEC["chart"]["rows"]:
                assert make_brand.fmt(row["value"](f), lang, 1) in chart


def _texts(path: Path) -> list[str]:
    """Return the text elements of one SVG in drawing order, without the direction marks."""
    raw = path.read_text(encoding="utf-8")
    return [
        t.replace("\u200e", "") for t in re.findall(r"<text[^>]*>([^<]*)</text>", raw)
    ]


def test_banner_prints_the_numbers_of_its_tag() -> None:
    """The tag of every banner carries the compliance, the mean p99, its range and the utilisation."""
    f = make_brand.measure()
    for lang in make_brand.LANGS:
        want = make_brand.SPEC["vars"](f, lang)
        for theme in make_brand.THEMES:
            banner = " ".join(_texts(HERE / f"banner-{lang}-{theme}.svg"))
            for key in ("sla", "p99", "lo", "hi", "rho"):
                assert want[key].replace("\u200e", "") in banner, (lang, theme, key)


def test_each_chart_label_is_followed_by_its_own_value() -> None:
    """Row ``i`` names the seed of row ``i`` of the results file and is followed by that seed's p99."""
    f = make_brand.measure()
    rows = make_brand.SPEC["chart"]["rows"]
    for lang in make_brand.LANGS:
        for theme in make_brand.THEMES:
            texts = _texts(HERE / f"chart-{lang}-{theme}.svg")[1 : 1 + 2 * len(rows)]
            labels, values = texts[0::2], texts[1::2]
            assert labels[0] == rows[0]["label"][lang]
            assert values[0] == make_brand.fmt(f["target_s"], lang, 1).replace(
                "\u200e", ""
            )
            for i, seed in enumerate(f["seeds"], start=1):
                assert labels[i].endswith(f" {seed}"), (lang, theme, labels[i], seed)
                assert values[i] == make_brand.fmt(
                    f["p99_by_seed_s"][i - 1], lang, 1
                ).replace("\u200e", "")

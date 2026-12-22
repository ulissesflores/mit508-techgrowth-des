# SPDX-License-Identifier: Apache-2.0
# Copyright 2026 Carlos Ulisses Flores (Codex Hash Ltda.)
"""Lock the numbers of the five README files and their pictures to the results.

Purpose
-------
Checks that the README tables and sentences state the numbers of ``output/multi_seed.json`` and of
``src/config.py``, that the numeric tokens agree among the five languages, and that the language
selector, the pictures and the recordings are present in every README.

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
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

from src.config import ExperimentConfig

FILES = {
    "en": "README.md",
    "pt-BR": "README.pt-BR.md",
    "es": "README.es.md",
    "it": "README.it.md",
    "he": "README.he.md",
}
ISOLATES = dict.fromkeys(map(ord, "\u2066\u2067\u2068\u2069\u200e\u200f"))


def _text(lang: str) -> str:
    """Return one README with the bidirectional isolates removed."""
    return (ROOT / FILES[lang]).read_text(encoding="utf-8").translate(ISOLATES)


def _numbers(lang: str) -> set[str]:
    """Return the numeric tokens of one README (link targets removed, point as decimal)."""
    t = re.sub(r"\]\([^)]*\)", "](x)", _text(lang))
    t = re.sub(r"(?<=\d)[,.](?=\d{3}\b)", "", t)
    if lang not in ("en", "he"):
        t = re.sub(r"(?<=\d),(?=\d)", ".", t)
    return set(re.findall(r"\d+(?:\.\d+)?", t))


def _data() -> dict:
    """Return the committed ``output/multi_seed.json``."""
    return json.loads((ROOT / "output" / "multi_seed.json").read_text(encoding="utf-8"))


def test_results_table_states_the_committed_summary() -> None:
    """Each row of the English results table is built from the summary of the results file."""
    s = _data()["summary"]
    raw = _text("en")

    def ms(m: dict, k: str) -> str:
        return f"{m[k]:,.0f}"

    for name, key in (
        ("p50 latency", "p50_latency_ms"),
        ("p99 latency", "p99_latency_ms"),
    ):
        m = s[key]
        row = (
            f"| {name} | {ms(m, 'mean')} ms | {ms(m, 'ci95_low')} to {ms(m, 'ci95_high')} ms "
            f"| {ms(m, 'min')} to {ms(m, 'max')} ms |"
        )
        assert row in raw, row
    m = s["sla_compliance_pct"]
    row = (
        f"| Compliance with 300 ms SLA | {m['mean']:.1f}% | {m['ci95_low']:.1f} to "
        f"{m['ci95_high']:.1f}% | {m['min']:.1f} to {m['max']:.1f}% |"
    )
    assert row in raw, row


def test_sentences_state_the_computed_numbers() -> None:
    """The finding, the provenance note and the model paragraph agree with the data and the config."""
    d, cfg = _data(), ExperimentConfig()
    t = re.sub(r"\s*\n(?:> )?\s*", " ", _text("en"))
    s = d["summary"]
    p99_lo, p99_hi = (
        s["p99_latency_ms"]["min"] / 1000,
        s["p99_latency_ms"]["max"] / 1000,
    )
    assert (round(p99_lo, 1), round(p99_hi, 1)) == (2.5, 6.0)
    assert f"from {p99_lo:.1f} s to {p99_hi:.1f} s" in t  # provenance note
    assert f"p99 from {p99_lo:.1f} s to {p99_hi:.1f} s depending only on the seed" in t
    assert round(p99_hi / p99_lo, 1) == 2.4 and "2.4-fold spread" in t
    assert (
        f"{s['sla_compliance_pct']['mean']:.1f}% of the completed events meet the 300 ms SLA"
        in t
    )
    assert f"p99 latency averages {s['p99_latency_ms']['mean'] / 1000:.1f} s" in t
    rho_burst, rho_nominal = (
        cfg.utilization(cfg.burst_rate_eps),
        cfg.utilization(cfg.nominal_rate_eps),
    )
    assert (round(rho_burst, 2), round(rho_nominal, 2)) == (1.08, 0.11)
    assert "utilisation is 0.11 in nominal operation and 1.08 during the burst" in t
    assert round(cfg.mean_service_ms(), 2) == 26.17 and "is 26.17 ms" in t
    capacity = cfg.num_cells * cfg.consumers_per_cell * 1000 / cfg.mean_service_ms()
    assert math.isclose(capacity, 5350, abs_tol=1) and "about 5,350 events/s" in t
    unfinished = [r["unfinished_events"] for r in d["per_seed"]]
    assert (min(unfinished), max(unfinished)) == (11, 111)
    assert t.count("11 to 111") == 2 and "(11 to 111 per seed)" in t
    assert d["sla_target_ms"] == cfg.sla_target_ms == 300.0
    assert (cfg.num_cells, cfg.consumers_per_cell) == (10, 14)
    assert (cfg.partition_duration_ms, cfg.partition_latency_multiplier) == (
        2000.0,
        50.0,
    )
    assert (cfg.tail_latency_probability, cfg.tail_latency_multiplier) == (0.003, 20.0)
    assert (cfg.burst_start_ms, cfg.burst_end_ms, cfg.sim_duration_ms) == (
        15000,
        45000,
        60000,
    )


def test_the_test_count_in_the_readme_is_the_real_one() -> None:
    """``15 tests`` and ``15 passed`` equal the number of test functions in ``tests/``."""
    n = sum(
        len(re.findall(r"^\s+def test_", p.read_text(encoding="utf-8"), re.MULTILINE))
        for p in (ROOT / "tests").glob("test_*.py")
    )
    t = _text("en")
    assert n == 15 and "# 15 passed" in t and "15 tests of the configuration" in t


def test_the_five_languages_carry_the_same_numbers() -> None:
    """Same numeric tokens in every README (decimal marks normalised)."""
    base = _numbers("en")
    for lang in ("pt-BR", "es", "it", "he"):
        other = _numbers(lang)
        assert not base - other, (lang, sorted(base - other))
        assert not other - base, (lang, sorted(other - base))


def test_every_readme_has_the_selector_and_the_pictures() -> None:
    """Language selector, banner, cards, chart and recordings in each README."""
    for lang, name in FILES.items():
        t = (ROOT / name).read_text(encoding="utf-8")
        for target in FILES.values():
            if target != name:
                assert f"]({target})" in t, (lang, target)
        for kind in ("banner", "cards", "chart"):
            for theme in ("light", "dark"):
                assert f"assets/brand/{kind}-{lang}-{theme}.svg" in t, (
                    lang,
                    kind,
                    theme,
                )
        assert (
            "assets/demo/verify-light.gif" in t and "assets/demo/verify-dark.gif" in t
        ), lang


def test_every_referenced_picture_exists() -> None:
    """Each ``assets/`` path that a README names is a file of the repository."""
    for name in FILES.values():
        t = (ROOT / name).read_text(encoding="utf-8")
        for rel in set(re.findall(r'(?:src|srcset)="(assets/[^"]+)"', t)):
            assert (ROOT / rel).is_file(), (name, rel)

#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
# Copyright 2026 Carlos Ulisses Flores (Codex Hash Ltda.)
"""
Run the default experiment across several seeds.

Writes per-seed p50, p99 and SLA compliance, with the across-seed mean and
95% confidence interval, to ``output/multi_seed.json``. Metrics cover events
completed within the simulation horizon.

Examples
--------
::

    python scripts/multi_seed.py
"""

from __future__ import annotations

import contextlib
import io
import json
import sys
from pathlib import Path

import numpy as np
from scipy import stats

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from src.config import ExperimentConfig
from src.simulation import TechGrowthPipelineSimulation

SEEDS = range(42, 52)
METRICS = ("p50_latency_ms", "p99_latency_ms", "sla_compliance_pct")


def run_seed(seed: int) -> dict:
    """
    Run one simulation with the default configuration.

    Parameters
    ----------
    seed : int
        Random seed of the run.

    Returns
    -------
    dict
        Seed, event counts, partitions, p50, p99 and SLA compliance.
    """
    sim = TechGrowthPipelineSimulation(ExperimentConfig(seed=seed))
    with contextlib.redirect_stdout(io.StringIO()):
        metrics = sim.run()
    row = {
        "seed": seed,
        "completed_events": metrics["total_events"],
        "unfinished_events": sim._event_counter - metrics["total_events"],
        "partitions_injected": metrics["partitions_injected"],
    }
    row.update({name: metrics[name] for name in METRICS})
    return row


def summarize(values: list[float]) -> dict:
    """
    Summarize a sample with its mean and Student t 95% interval.

    Parameters
    ----------
    values : list of float
        One observation per seed; at least two are required.

    Returns
    -------
    dict
        Mean, interval bounds, half-width, minimum and maximum.
    """
    sample = np.asarray(values, dtype=float)
    mean = float(sample.mean())
    half = float(
        stats.t.ppf(0.975, sample.size - 1)
        * sample.std(ddof=1)
        / np.sqrt(sample.size)
    )
    return {
        "mean": mean,
        "ci95_low": mean - half,
        "ci95_high": mean + half,
        "ci95_half_width": half,
        "min": float(sample.min()),
        "max": float(sample.max()),
    }


def main() -> None:
    """Run all seeds and write ``output/multi_seed.json``."""
    runs = [run_seed(seed) for seed in SEEDS]
    result = {
        "sla_target_ms": ExperimentConfig().sla_target_ms,
        "seeds": list(SEEDS),
        "per_seed": runs,
        "summary": {
            name: summarize([run[name] for run in runs]) for name in METRICS
        },
    }
    path = ROOT / "output" / "multi_seed.json"
    path.parent.mkdir(exist_ok=True)
    path.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    for row in runs:
        print(
            f"seed={row['seed']} p50={row['p50_latency_ms']:.1f} "
            f"p99={row['p99_latency_ms']:.1f} "
            f"sla={row['sla_compliance_pct']:.2f}% "
            f"partitions={row['partitions_injected']} "
            f"unfinished={row['unfinished_events']}"
        )
    for name, s in result["summary"].items():
        print(
            f"{name}: mean={s['mean']:.2f} "
            f"ci95=[{s['ci95_low']:.2f}, {s['ci95_high']:.2f}] "
            f"range=[{s['min']:.2f}, {s['max']:.2f}]"
        )


if __name__ == "__main__":
    main()

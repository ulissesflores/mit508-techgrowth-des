"""
Testes unitários da simulação TechGrowth DES.

Verifica configuração, distribuição celular, taxas de chegada,
Lei de Little e conformidade SLA.
"""

from __future__ import annotations

import numpy as np
import pytest

from src.config import ExperimentConfig
from src.simulation import TechGrowthPipelineSimulation


class TestConfigDefaults:
    """Verifica valores padrão do ExperimentConfig."""

    def test_seed(self) -> None:
        cfg = ExperimentConfig()
        assert cfg.seed == 42

    def test_nominal_rate(self) -> None:
        cfg = ExperimentConfig()
        assert cfg.nominal_rate_eps == 578.0

    def test_burst_rate(self) -> None:
        cfg = ExperimentConfig()
        assert cfg.burst_rate_eps == 5_800.0

    def test_num_cells(self) -> None:
        cfg = ExperimentConfig()
        assert cfg.num_cells == 10

    def test_consumers_per_cell(self) -> None:
        cfg = ExperimentConfig()
        assert cfg.consumers_per_cell == 14

    def test_sla_target(self) -> None:
        cfg = ExperimentConfig()
        assert cfg.sla_target_ms == 300.0


class TestCellAssignment:
    """Verifica que a atribuição round-robin distribui uniformemente."""

    def test_uniform_distribution(self) -> None:
        cfg = ExperimentConfig()
        sim = TechGrowthPipelineSimulation(cfg)

        cell_counts = [0] * cfg.num_cells
        for event_id in range(1, 10_001):
            cell_id = sim._assign_cell(event_id)
            cell_counts[cell_id] += 1

        expected = 10_000 / cfg.num_cells
        for count in cell_counts:
            assert abs(count - expected) / expected < 0.05

    def test_deterministic(self) -> None:
        cfg = ExperimentConfig()
        sim = TechGrowthPipelineSimulation(cfg)
        assert sim._assign_cell(42) == sim._assign_cell(42)


class TestArrivalRate:
    """Verifica taxa de chegada nominal e burst."""

    def test_nominal_before_burst(self) -> None:
        cfg = ExperimentConfig()
        sim = TechGrowthPipelineSimulation(cfg)
        assert sim._get_arrival_rate(0) == cfg.nominal_rate_eps

    def test_nominal_after_burst(self) -> None:
        cfg = ExperimentConfig()
        sim = TechGrowthPipelineSimulation(cfg)
        assert sim._get_arrival_rate(50_000) == cfg.nominal_rate_eps

    def test_burst_during_window(self) -> None:
        cfg = ExperimentConfig()
        sim = TechGrowthPipelineSimulation(cfg)
        assert sim._get_arrival_rate(20_000) == cfg.burst_rate_eps

    def test_burst_at_boundaries(self) -> None:
        cfg = ExperimentConfig()
        sim = TechGrowthPipelineSimulation(cfg)
        assert sim._get_arrival_rate(15_000) == cfg.burst_rate_eps
        assert sim._get_arrival_rate(45_000) == cfg.burst_rate_eps


class TestLittleLaw:
    """
    Verifica L = λW em regime estável (tolerância 5%).

    L é a média no tempo do número de eventos no sistema, amostrada do
    estado do simulador; λ e W vêm dos registros dos eventos que chegaram
    na mesma janela.
    """

    def test_little_law(self) -> None:
        warmup_ms, window_end_ms, step_ms = 1_000.0, 9_000.0, 0.5
        cfg = ExperimentConfig(
            sim_duration_ms=10_000,
            nominal_rate_eps=3_500.0,
            burst_start_ms=20_000,
            burst_end_ms=30_000,
            partition_enabled=False,
        )
        assert cfg.utilization(cfg.nominal_rate_eps) < 0.8

        sim = TechGrowthPipelineSimulation(cfg)
        samples = []

        def sampler():
            yield sim.env.timeout(warmup_ms)
            while sim.env.now < window_end_ms:
                samples.append(sim._pending_events)
                yield sim.env.timeout(step_ms)

        sim.env.process(sampler())
        sim.run()

        latencies_s = [
            r.end_to_end_latency_ms / 1000.0
            for r in sim.results
            if warmup_ms <= r.arrival_time_ms < window_end_ms
        ]
        lambda_eps = len(latencies_s) / ((window_end_ms - warmup_ms) / 1000.0)
        l_measured = float(np.mean(samples))

        assert l_measured == pytest.approx(
            lambda_eps * float(np.mean(latencies_s)), rel=0.05
        )


class TestSLACompliance:
    """Executa mini-simulação e verifica conformidade SLA > 95%."""

    def test_sla_above_threshold(self) -> None:
        cfg = ExperimentConfig(
            sim_duration_ms=5_000,
            partition_enabled=False,
        )
        sim = TechGrowthPipelineSimulation(cfg)
        metrics = sim.run()

        assert metrics["sla_compliance_pct"] > 95.0, (
            f"SLA compliance {metrics['sla_compliance_pct']:.1f}% < 95%"
        )

    def test_events_processed(self) -> None:
        cfg = ExperimentConfig(
            sim_duration_ms=5_000,
            partition_enabled=False,
        )
        sim = TechGrowthPipelineSimulation(cfg)
        metrics = sim.run()

        assert metrics["total_events"] > 0

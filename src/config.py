"""
Configuração e dataclasses do experimento TechGrowth DES.

Parâmetros calibrados para validação do pipeline Kafka → Flink → Iceberg
sob burst de Black Friday (5.800 eps) com injeção de partições PACELC.

References
----------
.. [1] Little, J. D. C. (1961). DOI: 10.1287/opre.9.3.383
.. [2] Abadi, D. J. (2012). DOI: 10.1109/MC.2012.33
.. [3] Wang, G. et al. (2021). DOI: 10.1145/3448016.3457556
.. [4] Dean, J. & Barroso, L. A. (2013). DOI: 10.1145/2408776.2408794
"""

import math
from dataclasses import dataclass


@dataclass
class ExperimentConfig:
    """
    Parâmetros de proveniência experimental.

    O tempo de serviço médio, incluindo a média das lognormais e a cauda,
    é ~26,17 ms. Com 14 consumers/célula × 10 células = 140 no total, a
    capacidade é ~5.350 eps → ρ ≈ 1,084 sob λ_burst = 5.800 eps. O pico roda
    acima da capacidade: a fila cresce durante todo o burst.

    References
    ----------
    .. [1] Little (1961). DOI: 10.1287/opre.9.3.383
    .. [2] Abadi (2012). DOI: 10.1109/MC.2012.33
    """

    seed: int = 42
    sim_duration_ms: int = 60_000
    nominal_rate_eps: float = 578.0
    burst_rate_eps: float = 5_800.0
    burst_start_ms: int = 15_000
    burst_end_ms: int = 45_000
    num_cells: int = 10
    consumers_per_cell: int = 14
    flink_latency_mean_ms: float = 8.0
    flink_latency_sigma: float = 0.5
    iceberg_commit_ms: float = 15.0
    iceberg_latency_sigma: float = 0.3
    sla_target_ms: float = 300.0
    partition_enabled: bool = True
    partition_probability: float = 0.033
    partition_duration_ms: float = 2_000.0
    partition_latency_multiplier: float = 50.0
    tail_latency_probability: float = 0.003
    tail_latency_multiplier: float = 20.0
    throughput_bin_ms: int = 1_000

    def mean_service_ms(self) -> float:
        """
        Tempo de serviço médio esperado, sem partições.

        Returns
        -------
        float
            Soma das médias lognormais (Flink e Iceberg) com a cauda, em ms.
        """
        flink = self.flink_latency_mean_ms * math.exp(
            self.flink_latency_sigma**2 / 2
        )
        iceberg = self.iceberg_commit_ms * math.exp(
            self.iceberg_latency_sigma**2 / 2
        )
        tail = 1 + self.tail_latency_probability * (
            self.tail_latency_multiplier - 1
        )
        return (flink + iceberg) * tail

    def utilization(self, rate_eps: float) -> float:
        """
        Utilização ρ = λ × serviço médio / número de consumers.

        Parameters
        ----------
        rate_eps : float
            Taxa de chegada em eventos por segundo.

        Returns
        -------
        float
            Utilização esperada, sem partições.
        """
        servers = self.num_cells * self.consumers_per_cell
        return rate_eps * self.mean_service_ms() / 1000.0 / servers


@dataclass
class EventRecord:
    """Registro de um evento processado pelo pipeline."""

    event_id: int
    cell_id: int
    arrival_time_ms: float
    processing_start_ms: float
    completion_time_ms: float
    end_to_end_latency_ms: float
    was_during_partition: bool
    was_tail_latency: bool


@dataclass
class PartitionEvent:
    """Registro de uma partição de rede injetada."""

    start_ms: float
    end_ms: float
    affected_cell: int

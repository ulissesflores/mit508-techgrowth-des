# TechGrowth DES

> [!NOTE]
> **Provenance and correction.** This repository started as a graduate coursework simulation (version 1.0.0,
> archived at [10.5281/zenodo.19244059](https://doi.org/10.5281/zenodo.19244059)). In that version the 100% SLA
> compliance was guaranteed by configuration (a 300 s target inside a 60 s horizon), the burst regime ran above
> capacity (utilisation 1.08, not "stable"), the component described as shuffle sharding was round-robin by event,
> and every figure came from one seed (across seeds 42–51 the p99 ranged from 2.5 s to 6.0 s). The cell and
> partitioning question is now studied with equal capacity and metric in the pre-registered paper
> *The price of isolation: when splitting a service into cells pays off*
> (DOI [10.5281/zenodo.25533200](https://doi.org/10.5281/zenodo.25533200); replication package
> [mit507-yape-architecture-sim](https://github.com/ulissesflores/mit507-yape-architecture-sim), concept DOI
> [10.5281/zenodo.18641335](https://doi.org/10.5281/zenodo.18641335)). The original code
> remains in this repository's git history (tag `v1.0.0`), as do the paper and appendix, which were added after that
> tag.

Discrete-event simulation of a Kafka → Flink → Iceberg pipeline under PACELC-style network partitions and Black Friday burst load.

[![License](https://img.shields.io/badge/License-Apache%202.0-blue.svg)](https://opensource.org/licenses/Apache-2.0)
[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.19244059.svg)](https://doi.org/10.5281/zenodo.19244059)
[![Python 3.10+](https://img.shields.io/badge/python-3.10+-blue.svg)](https://www.python.org/downloads/)
[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ulissesflores/mit508-techgrowth-des/blob/main/colab/TechGrowth_DES.ipynb)
[![OpenSSF Best Practices](https://www.bestpractices.dev/projects/18571/badge)](https://www.bestpractices.dev/projects/18571)

This repository packages a reproducible simulation study for a high-growth e-commerce data platform. It models burst traffic, queueing pressure, and PACELC-induced latency under a Kafka/Flink/Iceberg architecture and produces publication-quality outputs for analysis and citation.

## At a glance

- Domain: data platform engineering, distributed systems, and resilience analysis
- Method: SimPy-based discrete-event simulation
- Experimental focus: latency against a 300 ms SLA under Black Friday burst conditions
- Archived release: [v1.0.0 — TechGrowth DES Simulation](https://github.com/ulissesflores/mit508-techgrowth-des/releases/tag/v1.0.0)
- DOI: [10.5281/zenodo.19244059](https://doi.org/10.5281/zenodo.19244059)
- Zero-setup run: [Google Colab notebook](https://colab.research.google.com/github/ulissesflores/mit508-techgrowth-des/blob/main/colab/TechGrowth_DES.ipynb)

## What this repository demonstrates

- burst-load behavior in a Kafka → Flink → Iceberg pipeline
- PACELC-aware network partition injection and latency amplification
- queue growth when arrivals exceed capacity, and a Little's Law check in a stable regime
- cells with round-robin assignment of events
- reproducible report generation from a single simulation entrypoint

## Key outputs

- Six publication-quality figures generated programmatically into `output/`
- Per-seed results for seeds 42–51 in `output/multi_seed.json`
- Versioned archival release with DOI-backed citation metadata

## Quick start

### Option 1: Google Colab

Use the Colab notebook for the fastest zero-configuration run:

[Open `TechGrowth_DES.ipynb`](https://colab.research.google.com/github/ulissesflores/mit508-techgrowth-des/blob/main/colab/TechGrowth_DES.ipynb)

### Option 2: Local execution

```bash
git clone https://github.com/ulissesflores/mit508-techgrowth-des.git
cd mit508-techgrowth-des

python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python -m src.main
python scripts/multi_seed.py
```

### Option 3: Docker

```bash
docker build -t techgrowth-des .
docker run -v "$(pwd)/output:/app/output" techgrowth-des
```

## Repository layout

```text
src/        simulation, configuration, and report generation
colab/      notebook-based reproducible execution
scripts/    multi-seed runs
output/     generated figures and outputs
tests/      regression checks for simulation behavior
```

## Experimental setup

Two traffic regimes are simulated across a 60-second horizon with deterministic seed control:

1. Nominal operation: 578 events/s
2. Black Friday burst: 5,800 events/s

The simulation includes:

- Poisson-like arrival behavior
- 10 cells × 14 consumers per cell
- log-normal service and commit latency
- PACELC partition events
- tail-latency perturbation

The mean service time, including the lognormal means and the tail, is 26.17 ms. With 140 consumers, capacity is about
5,350 events/s, so utilisation is 0.11 in nominal operation and 1.08 during the burst: the queue grows for the whole
burst. Each event is assigned to a cell by round-robin (`event_id % 10`).

## Results

Seeds 42–51, latency SLA of 300 ms, events completed within the 60-second horizon:

| Metric | Mean | 95% CI (Student t, n = 10) | Range across seeds |
|---|---|---|---|
| p50 latency | 1,164 ms | 1,087 to 1,240 ms | 1,020 to 1,364 ms |
| p99 latency | 3,865 ms | 2,927 to 4,803 ms | 2,479 to 5,982 ms |
| Compliance with 300 ms SLA | 19.1% | 18.0 to 20.1% | 17.0 to 21.8% |

Events still unfinished at the end of the horizon (11 to 111 per seed) are not included. The figures and
`output/relatorio_des.md` describe seed 42.

## Citation

If you use this repository in academic or technical work, cite the released software artifact:

- DOI of all versions (resolves to the latest): [10.5281/zenodo.19244058](https://doi.org/10.5281/zenodo.19244058); the archived v1.0.0 is [10.5281/zenodo.19244059](https://doi.org/10.5281/zenodo.19244059)
- Citation metadata: [CITATION.cff](./CITATION.cff), [codemeta.json](./codemeta.json), [.zenodo.json](./.zenodo.json)

```bibtex
@misc{flores2026techgrowth,
  author    = {Flores, Carlos Ulisses},
  title     = {TechGrowth DES: Stochastic Simulation of Kafka-Flink-Iceberg Pipeline with PACELC Network Partition Injection},
  year      = {2026},
  publisher = {Zenodo},
  doi       = {10.5281/zenodo.19244058},
  url       = {https://github.com/ulissesflores/mit508-techgrowth-des}
}
```

## References

Core references include Little's Law, PACELC trade-offs, tail-latency literature, and lakehouse/data-mesh architectural work. The references used by the simulation are listed in `output/relatorio_des.md`.

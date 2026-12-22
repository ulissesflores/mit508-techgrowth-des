<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/banner-en-dark.svg">
  <img src="assets/brand/banner-en-light.svg" alt="TechGrowth DES: under a burst above capacity, most events miss the 300 ms SLA; the burst runs at 1.08 utilisation, 19.1% of events meet the SLA and the p99 averages 3.9 s, from 2.5 to 6.0 s by seed" width="900">
</picture>

**English** · [Português (Brasil)](README.pt-BR.md) · [Español](README.es.md) · [Italiano](README.it.md) · [עברית](README.he.md)

**A discrete-event simulation of a Kafka → Flink → Iceberg pipeline under a Black Friday burst and PACELC-style network partitions, with ten seeds that show how little one run proves.**

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.19244058.svg)](https://doi.org/10.5281/zenodo.19244058)
[![License: Apache-2.0](https://img.shields.io/badge/License-Apache_2.0-blue.svg)](https://opensource.org/licenses/Apache-2.0)
[![Python 3.10+](https://img.shields.io/badge/python-3.10+-blue.svg)](https://www.python.org/downloads/)
[![CI](https://github.com/ulissesflores/mit508-techgrowth-des/actions/workflows/ci.yml/badge.svg)](https://github.com/ulissesflores/mit508-techgrowth-des/actions/workflows/ci.yml)
[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ulissesflores/mit508-techgrowth-des/blob/main/colab/TechGrowth_DES.ipynb)
[![OpenSSF Best Practices](https://www.bestpractices.dev/projects/18571/badge)](https://www.bestpractices.dev/projects/18571)

</div>

> [!IMPORTANT]
> **Finding.** In this model the burst runs above capacity (utilisation 1.08), so the backlog tends to grow
> during the burst. Over the 60-second scenario 19.1% of the completed events meet the 300 ms SLA (mean of seeds
> 42 to 51), and the p99 latency averages 3.9 s. The same configuration gives a p99 from 2.5 s to 6.0 s depending
> only on the seed, a 2.4-fold spread: a number from one seed is not a result. The model does not separate how
> much of the miss comes from the overload, the partitions and the service-time variability.

<p align="center">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/cards-en-dark.svg">
  <img src="assets/brand/cards-en-light.svg" alt="Four cells: 19.1% of completed events meet the 300 ms SLA over the 60 s scenario; 3.9 s mean p99 latency; 1.08 expected utilisation in the burst; 2.4x ratio of the largest to the smallest p99 among 10 seeds" width="900">
</picture>
</p>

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

## What this contributes

1. **A small, runnable model of a burst against a cell-based pipeline**: Poisson arrivals, log-normal Flink and
   Iceberg service times added together, round-robin assignment to 10 cells of 14 consumers, a tail-latency
   perturbation and injected partitions (`src/`).
2. **Results that carry their own variability**: per-seed p50, p99 and SLA compliance for seeds 42 to 51, with the
   across-seed mean and a Student-t 95% interval of that mean, in `output/multi_seed.json`.
3. **Checks you can run in one command**: 15 tests of the configuration, the assignment, the arrival rate, Little's
   Law in a stable regime and the SLA metric, and a rerun that regenerates the table byte for byte.

## Model at a glance

```mermaid
flowchart LR
    A["Kafka producer<br/>Poisson arrivals<br/>578 events/s, burst 5,800"] --> B["round-robin<br/>cell = event_id mod 10"]
    B --> C["cell: 14 consumers<br/>queue, then Flink<br/>(log-normal)"]
    C --> D["Iceberg commit<br/>(log-normal)"]
    D --> E["latency = arrival to commit<br/>compared with the 300 ms SLA"]
    P["partition: one cell, 2 s,<br/>service time x 50 for work<br/>that starts in it"] -.-> C
    T["tail: 0.3% of events,<br/>service time x 20"] -.-> C
```

The scenario lasts 60 s: nominal load, a burst from 15 s to 45 s, nominal load again. The mean service time,
including the log-normal means and the tail, is 26.17 ms. With 140 consumers the capacity is about 5,350 events/s,
so the utilisation is 0.11 in nominal operation and 1.08 during the burst. This is the capacity without
partitions; during a partition the effective capacity is lower. Most events arrive during the burst, which is why
the compliance over the whole scenario is low. The arrival rate is piecewise constant; an interval that crosses 15 s
or 45 s keeps the rate it was drawn with, a small approximation.

## Quick start

### Option 1: Google Colab

[Open `TechGrowth_DES.ipynb`](https://colab.research.google.com/github/ulissesflores/mit508-techgrowth-des/blob/main/colab/TechGrowth_DES.ipynb)
runs it with no setup.

### Option 2: local

```bash
git clone https://github.com/ulissesflores/mit508-techgrowth-des.git
cd mit508-techgrowth-des

python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python -m pytest -q tests          # 15 passed
python -m src.main                 # seed 42: six figures and a report in output/
python scripts/multi_seed.py       # seeds 42-51: regenerates output/multi_seed.json
```

Running the last command and then `git diff HEAD -- output/multi_seed.json` shows no difference: the committed table is
what the code produces. It was checked on 2026-12-22 with Python 3.12.12, NumPy 2.5.5, SciPy 1.18.1, SimPy 4.1.2 and
Matplotlib 3.11.2; `requirements.txt` gives lower bounds only, and `output/experiment_provenance.json` lists version
bounds, not the installed versions.

<p align="center">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/demo/verify-dark.gif">
  <img src="assets/demo/verify-light.gif" alt="Terminal recording: pytest reports 15 passed, multi_seed.py prints the means and ranges, and git diff against HEAD finds the committed multi_seed.json identical" width="800">
</picture>
</p>

### Option 3: Docker

The image runs the seed-42 simulation (`python -m src.main`), not the ten-seed table.

```bash
docker build -t techgrowth-des .
docker run -v "$(pwd)/output:/app/output" techgrowth-des
```

## Results

Seeds 42–51, latency SLA of 300 ms, events completed within the 60-second horizon:

| Metric | Mean | 95% CI (Student t, n = 10) | Range across seeds |
|---|---|---|---|
| p50 latency | 1,164 ms | 1,087 to 1,240 ms | 1,020 to 1,364 ms |
| p99 latency | 3,865 ms | 2,927 to 4,803 ms | 2,479 to 5,982 ms |
| Compliance with 300 ms SLA | 19.1% | 18.0 to 20.1% | 17.0 to 21.8% |

The percentiles exclude the events still unfinished at the end of the horizon (11 to 111 per seed), which include
events in service; including them could move the percentiles in either direction. The figures and
`output/relatorio_des.md` describe seed 42.

<p align="center">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/chart-en-dark.svg">
  <img src="assets/brand/chart-en-light.svg" alt="p99 latency of each seed in the Black Friday scenario against the 0.3 s event-level SLA threshold, in seconds: seeds 42 to 51 between 2.5 and 6.0" width="900">
</picture>
</p>

## What is and isn't claimed

| Claimed | Not claimed |
|---|---|
| In this configuration the burst exceeds capacity and 19.1% of completed events meet the 300 ms SLA (mean of 10 seeds). | That the overload alone causes the misses: partitions, tail events and service-time variability are not separated. |
| The seed alone moves the p99 between 2.5 s and 6.0 s, so one run is not a result. | A sensitivity analysis: one configuration was run; the ten seeds show sampling variability, not parameter uncertainty. |
| The interval is a Student-t 95% interval of the mean over 10 seeds. | Disjoint random streams: the partition stream of seed `s` has the same initial state as the main stream of seed `s + 7`. |
| Events are assigned to cells by round-robin on the event number. | Shuffle sharding, key affinity or any claim about cell isolation: the paper cited above studies that question. |
| A partition multiplies by 50 the service time of work that starts in one cell during 2 s. | A consistency or availability choice: nothing here models the PACELC trade-off itself. |
| Latencies cover the events completed inside the horizon. | Latencies of the 11 to 111 events per seed unfinished at 60 s, which include events in service. |

## Repository layout

```text
src/        simulation, configuration, and report generation
scripts/    multi-seed runs
tests/      regression checks of the simulation
output/     generated figures, per-seed results and the seed-42 report
colab/      notebook-based reproducible execution
assets/     README pictures drawn from the results (assets/brand) and terminal recordings (assets/demo)
docs/       architecture decision records and translated community files
```

## Documentation

- [`CONTRIBUTING.md`](CONTRIBUTING.md), [`CODE_OF_CONDUCT.md`](CODE_OF_CONDUCT.md) and [`SECURITY.md`](SECURITY.md), with translations in [`docs/community/`](docs/community/).
- Decision records: [`docs/adr/`](docs/adr/) (community and supply-chain baseline, best-practices answers, [README pictures drawn from the results](docs/adr/0003-readme-pictures-drawn-from-the-results.md)).
- The pictures are redrawn from the results by `python assets/brand/make_brand.py`; `python -m pytest assets/brand` checks that every number they print comes from `output/multi_seed.json` and `src/config.py`.

## Author

**Carlos Ulisses Flores**, Codex Hash Research Laboratory.

[![ORCID](https://img.shields.io/badge/ORCID-0000--0002--6034--7765-A6CE39.svg?logo=orcid&logoColor=white)](https://orcid.org/0000-0002-6034-7765)
[![Website](https://img.shields.io/badge/website-ulissesflores.com-black.svg)](https://ulissesflores.com)
[![Lattes](https://img.shields.io/badge/Lattes-6905246706890561-blue.svg)](https://lattes.cnpq.br/6905246706890561)

## Citation

If you use this repository in academic or technical work, cite the released software artifact:

- DOI of all versions (resolves to the latest release): [10.5281/zenodo.19244058](https://doi.org/10.5281/zenodo.19244058); the only release so far is v1.0.0, [10.5281/zenodo.19244059](https://doi.org/10.5281/zenodo.19244059), the version this README corrects. The corrected state (version 1.1.0 in the metadata) has no release or DOI of its own yet: until it does, cite the concept DOI together with the commit you used.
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

## License

Code and generated pictures under [Apache-2.0](LICENSE); the decision records in `docs/adr/` carry a CC BY 4.0 notice in their header.

## References

Core references include Little's Law, PACELC trade-offs, tail-latency literature, and lakehouse/data-mesh architectural work. The references used by the simulation are listed in `output/relatorio_des.md`.

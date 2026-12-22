<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/banner-es-dark.svg">
  <img src="assets/brand/banner-es-light.svg" alt="TechGrowth DES: durante un pico que supera la capacidad, la mayoría de los eventos incumplen el SLA de 300 ms. La utilización durante el pico es de 1,08, el 19,1% de los eventos cumplen el SLA y el p99 medio es de 3,9 s, de 2,5 a 6,0 s según la semilla" width="900">
</picture>

[English](README.md) · [Português (Brasil)](README.pt-BR.md) · **Español** · [Italiano](README.it.md) · [עברית](README.he.md)

**Una simulación de eventos discretos de una canalización Kafka → Flink → Iceberg sometida a un pico de Black Friday y a particiones de red al estilo de PACELC, con diez semillas que muestran lo poco que demuestra una sola ejecución.**

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.19244058.svg)](https://doi.org/10.5281/zenodo.19244058)
[![License: Apache-2.0](https://img.shields.io/badge/License-Apache_2.0-blue.svg)](https://opensource.org/licenses/Apache-2.0)
[![Python 3.10+](https://img.shields.io/badge/python-3.10+-blue.svg)](https://www.python.org/downloads/)
[![CI](https://github.com/ulissesflores/mit508-techgrowth-des/actions/workflows/ci.yml/badge.svg)](https://github.com/ulissesflores/mit508-techgrowth-des/actions/workflows/ci.yml)
[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ulissesflores/mit508-techgrowth-des/blob/main/colab/TechGrowth_DES.ipynb)
[![OpenSSF Best Practices](https://www.bestpractices.dev/projects/18571/badge)](https://www.bestpractices.dev/projects/18571)

</div>

> [!IMPORTANT]
> **Hallazgo.** En este modelo, el pico supera la capacidad (utilización de 1,08), por lo que la cola acumulada tiende a crecer
> durante el pico. En el escenario de 60 segundos, el 19,1% de los eventos completados cumplen el SLA de 300 ms (media de las semillas
> 42 a 51) y la latencia p99 media es de 3,9 s. Con la misma configuración, el p99 varía entre 2,5 s y 6,0 s al cambiar
> solo la semilla, una diferencia de un factor de 2,4. Una cifra de una sola semilla no constituye un resultado. El modelo no distingue
> cuánto contribuyen al incumplimiento la sobrecarga, las particiones y la variabilidad del tiempo de servicio.

<p align="center">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/cards-es-dark.svg">
  <img src="assets/brand/cards-es-light.svg" alt="Cuatro celdas: el 19,1% de los eventos completados cumplen el SLA de 300 ms en el escenario de 60 s. Latencia p99 media de 3,9 s. Utilización esperada de 1,08 durante el pico. Relación de 2,4x entre el mayor y el menor p99 de 10 semillas" width="900">
</picture>
</p>

> [!NOTE]
> **Origen y corrección.** Este repositorio comenzó como una simulación para un curso de posgrado (versión 1.0.0,
> archivada en [10.5281/zenodo.19244059](https://doi.org/10.5281/zenodo.19244059)). En esa versión, la configuración garantizaba un cumplimiento del SLA del 100%
> (un objetivo de 300 s dentro de un horizonte de 60 s), el régimen de pico superaba la
> capacidad (utilización de 1,08, no «estable»), el componente descrito como shuffle sharding era round-robin por evento
> y todas las cifras procedían de una sola semilla (entre las semillas 42–51 el p99 oscilaba entre 2,5 s y 6,0 s). La cuestión de las celdas
> y el particionamiento se estudia ahora con la misma capacidad y la misma métrica en el artículo prerregistrado
> *The price of isolation: when splitting a service into cells pays off*
> (DOI [10.5281/zenodo.25533200](https://doi.org/10.5281/zenodo.25533200), paquete de replicación
> [mit507-yape-architecture-sim](https://github.com/ulissesflores/mit507-yape-architecture-sim), DOI de concepto
> [10.5281/zenodo.18641335](https://doi.org/10.5281/zenodo.18641335)). El código original
> se conserva en el historial de git de este repositorio (etiqueta `v1.0.0`), al igual que el artículo y el apéndice, añadidos después de esa
> etiqueta.

## Aportaciones

1. **Un modelo pequeño y ejecutable de un pico en una canalización basada en celdas**: llegadas de Poisson, suma de los tiempos de servicio lognormales de Flink
   e Iceberg, asignación round-robin a 10 celdas de 14 consumidores, una perturbación en la cola de la distribución de latencia
   y particiones inyectadas (`src/`).
2. **Resultados que incluyen su propia variabilidad**: p50, p99 y cumplimiento del SLA por semilla para las semillas 42 a 51, con la
   media entre semillas y un intervalo del 95% para esa media basado en la t de Student, en `output/multi_seed.json`.
3. **Comprobaciones que se ejecutan con un solo comando**: 15 pruebas de la configuración, la asignación, la tasa de llegada, la ley
   de Little en régimen estable y la métrica del SLA, y una nueva ejecución que regenera la tabla byte por byte.

## El modelo de un vistazo

```mermaid
flowchart LR
    A["Kafka producer<br/>Poisson arrivals<br/>578 events/s, burst 5,800"] --> B["round-robin<br/>cell = event_id mod 10"]
    B --> C["cell: 14 consumers<br/>queue, then Flink<br/>(log-normal)"]
    C --> D["Iceberg commit<br/>(log-normal)"]
    D --> E["latency = arrival to commit<br/>compared with the 300 ms SLA"]
    P["partition: one cell, 2 s,<br/>service time x 50 for work<br/>that starts in it"] -.-> C
    T["tail: 0.3% of events,<br/>service time x 20"] -.-> C
```

El escenario dura 60 s: carga nominal, un pico de 15 s a 45 s y de nuevo carga nominal. El tiempo medio de servicio,
incluidas las medias lognormales y la cola de la distribución, es de 26,17 ms. Con 140 consumidores, la capacidad es de unos 5.350 eventos/s,
por lo que la utilización es de 0,11 en régimen nominal y de 1,08 durante el pico. Esta es la capacidad sin
particiones. Durante una partición, la capacidad efectiva es menor. La mayoría de los eventos llegan durante el pico, lo que explica
el bajo cumplimiento en el conjunto del escenario. La tasa de llegada es constante por tramos. Un intervalo que cruza los 15 s
o los 45 s conserva la tasa con la que se generó, una pequeña aproximación.

## Inicio rápido

### Opción 1: Google Colab

[Abrir `TechGrowth_DES.ipynb`](https://colab.research.google.com/github/ulissesflores/mit508-techgrowth-des/blob/main/colab/TechGrowth_DES.ipynb)
permite ejecutarlo sin configuración previa.

### Opción 2: local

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

Al ejecutar el último comando y luego `git diff HEAD -- output/multi_seed.json` no se observa ninguna diferencia. La tabla del repositorio
coincide con la que genera el código. Se comprobó el 2026-12-22 con Python 3.12.12, NumPy 2.5.5, SciPy 1.18.1, SimPy 4.1.2 y
Matplotlib 3.11.2. `requirements.txt` solo indica límites inferiores y `output/experiment_provenance.json` enumera los límites
de las versiones, no las versiones instaladas.

<p align="center">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/demo/verify-dark.gif">
  <img src="assets/demo/verify-light.gif" alt="Grabación del terminal: pytest informa de 15 pruebas superadas, multi_seed.py muestra las medias y los rangos y git diff frente a HEAD confirma que el archivo multi_seed.json del repositorio es idéntico" width="800">
</picture>
</p>

### Opción 3: Docker

La imagen ejecuta la simulación con la semilla 42 (`python -m src.main`), no genera la tabla de diez semillas.

```bash
docker build -t techgrowth-des .
docker run -v "$(pwd)/output:/app/output" techgrowth-des
```

## Resultados

Semillas 42–51, SLA de latencia de 300 ms, eventos completados dentro del horizonte de 60 segundos:

| Métrica | Media | CI del 95% (t de Student, n = 10) | Rango entre semillas |
|---|---|---|---|
| Latencia p50 | 1.164 ms | 1.087 a 1.240 ms | 1.020 a 1.364 ms |
| Latencia p99 | 3.865 ms | 2.927 a 4.803 ms | 2.479 a 5.982 ms |
| Cumplimiento del SLA de 300 ms | 19,1% | 18,0 a 20,1% | 17,0 a 21,8% |

Los percentiles excluyen los eventos que siguen sin completar al final del horizonte (de 11 a 111 por semilla), entre ellos
los eventos en servicio. Incluirlos podría desplazar los percentiles en cualquier dirección. Las figuras y
`output/relatorio_des.md` describen la semilla 42.

<p align="center">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/chart-es-dark.svg">
  <img src="assets/brand/chart-es-light.svg" alt="Latencia p99 de cada semilla en el escenario de Black Friday frente al umbral del SLA de 0,3 s por evento, en segundos: semillas 42 a 51 entre 2,5 y 6,0" width="900">
</picture>
</p>

## Qué se afirma y qué no

| Se afirma | No se afirma |
|---|---|
| En esta configuración el pico supera la capacidad y el 19,1% de los eventos completados cumplen el SLA de 300 ms (media de 10 semillas). | Que la sobrecarga sea la única causa de los incumplimientos. No se separan las particiones, los eventos de la cola de la distribución y la variabilidad del tiempo de servicio. |
| Cambiar solo la semilla hace variar el p99 entre 2,5 s y 6,0 s, por lo que una sola ejecución no constituye un resultado. | Que se haya realizado un análisis de sensibilidad. Se ejecutó una configuración y las diez semillas muestran la variabilidad del muestreo, no la incertidumbre de los parámetros. |
| El intervalo es un intervalo del 95% basado en la t de Student para la media de 10 semillas. | Que los flujos aleatorios sean disjuntos. El flujo de particiones de la semilla `s` tiene el mismo estado inicial que el flujo principal de la semilla `s + 7`. |
| Los eventos se asignan a las celdas mediante round-robin según el número de evento. | Que se use shuffle sharding o afinidad de claves, ni se afirma nada sobre el aislamiento de las celdas. El artículo citado anteriormente estudia esa cuestión. |
| Una partición multiplica por 50 el tiempo de servicio del trabajo que comienza en una celda durante 2 s. | Que se elija entre consistencia y disponibilidad. Aquí no se modela el compromiso de PACELC en sí. |
| Las latencias cubren los eventos completados dentro del horizonte. | Las latencias de los 11 a 111 eventos por semilla sin completar a los 60 s, que incluyen eventos en servicio. |

## Estructura del repositorio

```text
src/        simulation, configuration, and report generation
scripts/    multi-seed runs
tests/      regression checks of the simulation
output/     generated figures, per-seed results and the seed-42 report
colab/      notebook-based reproducible execution
assets/     README pictures drawn from the results (assets/brand) and terminal recordings (assets/demo)
docs/       architecture decision records and translated community files
```

## Documentación

- [`CONTRIBUTING.md`](CONTRIBUTING.md), [`CODE_OF_CONDUCT.md`](CODE_OF_CONDUCT.md) y [`SECURITY.md`](SECURITY.md), con traducciones en [`docs/community/`](docs/community/).
- Registros de decisiones: [`docs/adr/`](docs/adr/) (base de referencia para la comunidad y la cadena de suministro, respuestas sobre buenas prácticas, [imágenes del README generadas a partir de los resultados](docs/adr/0003-readme-pictures-drawn-from-the-results.md)).
- Las imágenes se vuelven a dibujar a partir de los resultados con `python assets/brand/make_brand.py`. `python -m pytest assets/brand` comprueba que cada cifra que muestran proceda de `output/multi_seed.json` y `src/config.py`.

## Autoría

**Carlos Ulisses Flores**, Codex Hash Research Laboratory.

[![ORCID](https://img.shields.io/badge/ORCID-0000--0002--6034--7765-A6CE39.svg?logo=orcid&logoColor=white)](https://orcid.org/0000-0002-6034-7765)
[![Website](https://img.shields.io/badge/website-ulissesflores.com-black.svg)](https://ulissesflores.com)
[![Lattes](https://img.shields.io/badge/Lattes-6905246706890561-blue.svg)](https://lattes.cnpq.br/6905246706890561)

## Cita

Si utilizas este repositorio en un trabajo académico o técnico, cita el artefacto de software publicado:

- DOI de todas las versiones (redirige a la última publicación): [10.5281/zenodo.19244058](https://doi.org/10.5281/zenodo.19244058). La única versión publicada hasta ahora es v1.0.0, [10.5281/zenodo.19244059](https://doi.org/10.5281/zenodo.19244059), la versión que corrige este README. El estado corregido (versión 1.1.0 en los metadatos) aún no tiene publicación ni DOI propios. Hasta que los tenga, cita el DOI de concepto junto con el commit que utilizaste.
- Metadatos de la cita: [CITATION.cff](./CITATION.cff), [codemeta.json](./codemeta.json), [.zenodo.json](./.zenodo.json)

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

## Licencia

El código y las imágenes generadas se distribuyen bajo [Apache-2.0](LICENSE). Los registros de decisiones de `docs/adr/` llevan un aviso de CC BY 4.0 en el encabezado.

## Referencias

Las referencias principales incluyen la ley de Little, los compromisos de PACELC, la literatura sobre la latencia en la cola de la distribución y trabajos de arquitectura sobre lakehouse y data mesh. Las referencias utilizadas en la simulación se enumeran en `output/relatorio_des.md`.

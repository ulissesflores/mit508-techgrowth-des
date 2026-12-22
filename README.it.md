<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/banner-it-dark.svg">
  <img src="assets/brand/banner-it-light.svg" alt="TechGrowth DES: durante un picco oltre la capacità, la maggior parte degli eventi non rispetta lo SLA di 300 ms. Durante il picco l’utilizzo è di 1,08, il 19,1% degli eventi rispetta lo SLA e il p99 medio è di 3,9 s, da 2,5 a 6,0 s a seconda del seme" width="900">
</picture>

[English](README.md) · [Português (Brasil)](README.pt-BR.md) · [Español](README.es.md) · **Italiano** · [עברית](README.he.md)

**Una simulazione a eventi discreti di una pipeline Kafka → Flink → Iceberg sottoposta a un picco del Black Friday e a partizioni di rete in stile PACELC, con dieci semi che mostrano quanto poco dimostri una singola esecuzione.**

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.19244058.svg)](https://doi.org/10.5281/zenodo.19244058)
[![License: Apache-2.0](https://img.shields.io/badge/License-Apache_2.0-blue.svg)](https://opensource.org/licenses/Apache-2.0)
[![Python 3.10+](https://img.shields.io/badge/python-3.10+-blue.svg)](https://www.python.org/downloads/)
[![CI](https://github.com/ulissesflores/mit508-techgrowth-des/actions/workflows/ci.yml/badge.svg)](https://github.com/ulissesflores/mit508-techgrowth-des/actions/workflows/ci.yml)
[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ulissesflores/mit508-techgrowth-des/blob/main/colab/TechGrowth_DES.ipynb)
[![OpenSSF Best Practices](https://www.bestpractices.dev/projects/18571/badge)](https://www.bestpractices.dev/projects/18571)

</div>

> [!IMPORTANT]
> **Riscontro.** In questo modello il picco supera la capacità (utilizzo di 1,08), quindi l’arretrato tende a crescere
> durante il picco. Nello scenario di 60 secondi il 19,1% degli eventi completati rispetta lo SLA di 300 ms (media dei semi
> da 42 a 51) e la latenza p99 media è di 3,9 s. Con la stessa configurazione il p99 varia da 2,5 s a 6,0 s cambiando
> solo il seme, con un rapporto di 2,4 tra gli estremi. Un valore ottenuto da un solo seme non costituisce un risultato. Il modello non distingue
> quanto incidano sul mancato rispetto dello SLA il sovraccarico, le partizioni e la variabilità del tempo di servizio.

<p align="center">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/cards-it-dark.svg">
  <img src="assets/brand/cards-it-light.svg" alt="Quattro celle: il 19,1% degli eventi completati rispetta lo SLA di 300 ms nello scenario di 60 s. Latenza p99 media di 3,9 s. Utilizzo atteso di 1,08 durante il picco. Rapporto di 2,4x tra il p99 massimo e quello minimo su 10 semi" width="900">
</picture>
</p>

> [!NOTE]
> **Origine e correzione.** Questo repository è nato come simulazione per un corso post-laurea (versione 1.0.0,
> archiviata su [10.5281/zenodo.19244059](https://doi.org/10.5281/zenodo.19244059)). In quella versione la configurazione garantiva il rispetto dello SLA al 100%
> (un obiettivo di 300 s entro un orizzonte di 60 s), il regime di picco superava la
> capacità (utilizzo di 1,08, non «stabile»), il componente descritto come shuffle sharding era un round-robin per evento
> e ogni dato proveniva da un solo seme (tra i semi 42–51 il p99 variava da 2,5 s a 6,0 s). La questione delle celle
> e del partizionamento è ora studiata a parità di capacità e di metrica nell’articolo preregistrato
> *The price of isolation: when splitting a service into cells pays off*
> (DOI [10.5281/zenodo.25533200](https://doi.org/10.5281/zenodo.25533200), pacchetto di replicazione
> [mit507-yape-architecture-sim](https://github.com/ulissesflores/mit507-yape-architecture-sim), DOI del concetto
> [10.5281/zenodo.18641335](https://doi.org/10.5281/zenodo.18641335)). Il codice originale
> rimane nella cronologia git di questo repository (tag `v1.0.0`), così come l’articolo e l’appendice, aggiunti dopo quel
> tag.

## Contributi

1. **Un piccolo modello eseguibile di un picco su una pipeline a celle**: arrivi di Poisson, somma dei tempi di servizio lognormali di Flink e
   Iceberg, assegnazione round-robin a 10 celle da 14 consumer, una perturbazione nella coda della distribuzione della latenza
   e partizioni iniettate (`src/`).
2. **Risultati che includono la propria variabilità**: p50, p99 e rispetto dello SLA per ciascun seme da 42 a 51, con la
   media tra i semi e un intervallo al 95% per tale media basato sulla t di Student, in `output/multi_seed.json`.
3. **Verifiche eseguibili con un solo comando**: 15 test sulla configurazione, sull’assegnazione, sul tasso di arrivo, sulla legge
   di Little in regime stabile e sulla metrica dello SLA, e una nuova esecuzione che rigenera la tabella byte per byte.

## Il modello in sintesi

```mermaid
flowchart LR
    A["Kafka producer<br/>Poisson arrivals<br/>578 events/s, burst 5,800"] --> B["round-robin<br/>cell = event_id mod 10"]
    B --> C["cell: 14 consumers<br/>queue, then Flink<br/>(log-normal)"]
    C --> D["Iceberg commit<br/>(log-normal)"]
    D --> E["latency = arrival to commit<br/>compared with the 300 ms SLA"]
    P["partition: one cell, 2 s,<br/>service time x 50 for work<br/>that starts in it"] -.-> C
    T["tail: 0.3% of events,<br/>service time x 20"] -.-> C
```

Lo scenario dura 60 s: carico nominale, un picco da 15 s a 45 s, poi di nuovo carico nominale. Il tempo medio di servizio,
incluse le medie lognormali e la coda della distribuzione, è di 26,17 ms. Con 140 consumer la capacità è di circa 5.350 eventi/s,
quindi l’utilizzo è di 0,11 in regime nominale e di 1,08 durante il picco. Questa è la capacità in assenza di
partizioni. Durante una partizione la capacità effettiva è inferiore. La maggior parte degli eventi arriva durante il picco, il che spiega
il basso livello di rispetto dello SLA nell’intero scenario. Il tasso di arrivo è costante a tratti. Un intervallo che attraversa i 15 s
o i 45 s mantiene il tasso con cui è stato estratto, una piccola approssimazione.

## Avvio rapido

### Opzione 1: Google Colab

[Apri `TechGrowth_DES.ipynb`](https://colab.research.google.com/github/ulissesflores/mit508-techgrowth-des/blob/main/colab/TechGrowth_DES.ipynb)
per eseguirlo senza configurazione.

### Opzione 2: in locale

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

Eseguendo l’ultimo comando e poi `git diff HEAD -- output/multi_seed.json` non emerge alcuna differenza. La tabella nel repository
coincide con quella generata dal codice. La verifica è stata effettuata il 2026-12-22 con Python 3.12.12, NumPy 2.5.5, SciPy 1.18.1, SimPy 4.1.2 e
Matplotlib 3.11.2. `requirements.txt` indica solo i limiti inferiori e `output/experiment_provenance.json` elenca i vincoli
di versione, non le versioni installate.

<p align="center">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/demo/verify-dark.gif">
  <img src="assets/demo/verify-light.gif" alt="Registrazione del terminale: pytest segnala 15 test superati, multi_seed.py stampa le medie e gli intervalli e git diff rispetto a HEAD conferma che il file multi_seed.json nel repository è identico" width="800">
</picture>
</p>

### Opzione 3: Docker

L’immagine esegue la simulazione con il seme 42 (`python -m src.main`), non genera la tabella dei dieci semi.

```bash
docker build -t techgrowth-des .
docker run -v "$(pwd)/output:/app/output" techgrowth-des
```

## Risultati

Semi 42–51, SLA di latenza di 300 ms, eventi completati entro l’orizzonte di 60 secondi:

| Metrica | Media | CI al 95% (t di Student, n = 10) | Intervallo tra i semi |
|---|---|---|---|
| Latenza p50 | 1.164 ms | da 1.087 a 1.240 ms | da 1.020 a 1.364 ms |
| Latenza p99 | 3.865 ms | da 2.927 a 4.803 ms | da 2.479 a 5.982 ms |
| Rispetto dello SLA di 300 ms | 19,1% | da 18,0 a 20,1% | da 17,0 a 21,8% |

I percentili escludono gli eventi non completati alla fine dell’orizzonte (da 11 a 111 per seme), tra cui
gli eventi in servizio. Includerli potrebbe spostare i percentili in entrambe le direzioni. Le figure e
`output/relatorio_des.md` descrivono il seme 42.

<p align="center">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/chart-it-dark.svg">
  <img src="assets/brand/chart-it-light.svg" alt="Latenza p99 di ciascun seme nello scenario del Black Friday rispetto alla soglia dello SLA di 0,3 s per evento, in secondi: semi da 42 a 51 tra 2,5 e 6,0" width="900">
</picture>
</p>

## Cosa si afferma e cosa no

| Si afferma | Non si afferma |
|---|---|
| In questa configurazione il picco supera la capacità e il 19,1% degli eventi completati rispetta lo SLA di 300 ms (media di 10 semi). | Che il solo sovraccarico causi le violazioni. Non si distinguono gli effetti delle partizioni, degli eventi nella coda della distribuzione e della variabilità del tempo di servizio. |
| Cambiando solo il seme il p99 varia tra 2,5 s e 6,0 s, quindi una sola esecuzione non costituisce un risultato. | Che sia stata svolta un’analisi di sensibilità. È stata eseguita una sola configurazione e i dieci semi mostrano la variabilità campionaria, non l’incertezza dei parametri. |
| L’intervallo è un intervallo al 95% basato sulla t di Student per la media su 10 semi. | Che i flussi casuali siano disgiunti. Il flusso delle partizioni del seme `s` ha lo stesso stato iniziale del flusso principale del seme `s + 7`. |
| Gli eventi sono assegnati alle celle con round-robin in base al numero dell’evento. | Che si usino shuffle sharding o affinità per chiave, né si afferma alcunché sull’isolamento delle celle. L’articolo citato sopra studia tale questione. |
| Una partizione moltiplica per 50 il tempo di servizio del lavoro che inizia in una cella nell’arco di 2 s. | Che si scelga tra coerenza e disponibilità. Qui non si modella il compromesso PACELC in sé. |
| Le latenze riguardano gli eventi completati entro l’orizzonte. | Quali siano le latenze degli eventi non completati a 60 s, da 11 a 111 per seme, tra cui gli eventi in servizio. |

## Struttura del repository

```text
src/        simulation, configuration, and report generation
scripts/    multi-seed runs
tests/      regression checks of the simulation
output/     generated figures, per-seed results and the seed-42 report
colab/      notebook-based reproducible execution
assets/     README pictures drawn from the results (assets/brand) and terminal recordings (assets/demo)
docs/       architecture decision records and translated community files
```

## Documentazione

- [`CONTRIBUTING.md`](CONTRIBUTING.md), [`CODE_OF_CONDUCT.md`](CODE_OF_CONDUCT.md) e [`SECURITY.md`](SECURITY.md), con traduzioni in [`docs/community/`](docs/community/).
- Registri delle decisioni: [`docs/adr/`](docs/adr/) (base di riferimento per la comunità e la catena di fornitura, risposte sulle buone pratiche, [immagini del README ricavate dai risultati](docs/adr/0003-readme-pictures-drawn-from-the-results.md)).
- Le immagini vengono ridisegnate a partire dai risultati con `python assets/brand/make_brand.py`. `python -m pytest assets/brand` verifica che ogni numero visualizzato provenga da `output/multi_seed.json` e `src/config.py`.

## Crediti

**Carlos Ulisses Flores**, Codex Hash Research Laboratory.

[![ORCID](https://img.shields.io/badge/ORCID-0000--0002--6034--7765-A6CE39.svg?logo=orcid&logoColor=white)](https://orcid.org/0000-0002-6034-7765)
[![Website](https://img.shields.io/badge/website-ulissesflores.com-black.svg)](https://ulissesflores.com)
[![Lattes](https://img.shields.io/badge/Lattes-6905246706890561-blue.svg)](https://lattes.cnpq.br/6905246706890561)

## Citazione

Se utilizzi questo repository in un lavoro accademico o tecnico, cita l’artefatto software pubblicato:

- DOI di tutte le versioni (rimanda all’ultima versione pubblicata): [10.5281/zenodo.19244058](https://doi.org/10.5281/zenodo.19244058). L’unica versione pubblicata finora è v1.0.0, [10.5281/zenodo.19244059](https://doi.org/10.5281/zenodo.19244059), la versione che questo README corregge. Lo stato corretto (versione 1.1.0 nei metadati) non ha ancora una pubblicazione né un DOI propri. Fino ad allora, cita il DOI del concetto insieme al commit che hai utilizzato.
- Metadati della citazione: [CITATION.cff](./CITATION.cff), [codemeta.json](./codemeta.json), [.zenodo.json](./.zenodo.json)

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

## Licenza

Codice e immagini generate sono distribuiti sotto licenza [Apache-2.0](LICENSE). I registri delle decisioni in `docs/adr/` riportano un avviso CC BY 4.0 nell’intestazione.

## Riferimenti

I riferimenti principali includono la legge di Little, i compromessi PACELC, la letteratura sulla latenza nella coda della distribuzione e gli studi sulle architetture lakehouse e data mesh. I riferimenti utilizzati dalla simulazione sono elencati in `output/relatorio_des.md`.

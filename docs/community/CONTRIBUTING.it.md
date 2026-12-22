<!--
SPDX-License-Identifier: CC-BY-4.0
SPDX-FileCopyrightText: 2026 Carlos Ulisses Flores (Codex Hash Ltda.)
-->

# Come contribuire

[English](../../CONTRIBUTING.md) · [Português (Brasil)](CONTRIBUTING.pt-BR.md) · [Español](CONTRIBUTING.es.md) · **Italiano** · [עברית](CONTRIBUTING.he.md)

Grazie per l'interesse. Questo è uno studio di simulazione i cui numeri pubblicati derivano da esecuzioni con seme fisso, quindi alcune regole differiscono da quelle di un progetto comune.

## Preparazione

```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt   # Python 3.10, 3.11 o 3.12; la versione di ruff è fissata in questo file
```

## Il controllo di qualità

Ogni modifica deve lasciare verdi tutti i passaggi seguenti (è ciò che esegue la CI):

```bash
ruff check src/ tests/ scripts/ assets/
pytest tests/ assets/brand -v --tb=short
python -m src.main   # l'esecuzione completa; la CI ne esegue una versione di 5 secondi
```

## Regole

1. **Ogni numero pubblicato è riconducibile a un'esecuzione con seme fisso.** La tabella del README deriva da `output/multi_seed.json`, generato da `python scripts/multi_seed.py` (semi da 42 a 51). Rigeneralo; non modificarlo mai a mano. Se un numero cambia, spiega il motivo nella pull request. Una funzionalità nuova (uno script, un controllo, una figura) arriva con un test in `tests/`, aggiunto nella stessa pull request; la CI esegue la suite a ogni pull request.
2. **Non riscrivere mai la versione archiviata.** La versione 1.0.0 (tag `v1.0.0`, DOI 10.5281/zenodo.19244059) resta com'è stata archiviata; una correzione va in un nuovo commit, con il motivo, senza modificare la versione archiviata.
3. **Mantieni le esecuzioni deterministiche.** Una modifica alla simulazione deve dare lo stesso risultato con lo stesso seme, e un cambiamento di comportamento richiede un test in `tests/test_simulation.py`.
4. **Nessun dato privato.** Nessun percorso personale, token o indirizzo e-mail privato; l'unica eccezione sono i metadati pubblici dell'autore.

## Cosa è gradito

Un comando della documentazione che fallisce; una figura o un numero che non corrisponde a ciò che il codice produce; un problema di dipendenze; un disaccordo sulla modellazione, come issue pubblica.

## Pull request

Descrivi in poche righe cosa è cambiato e perché. Mantieni i commit piccoli; i messaggi di commit sono in inglese, all'imperativo, con un titolo di al massimo 50 caratteri. Le modifiche arrivano su `main` solo tramite una pull request che superi i controlli della CI.

Contribuendo accetti che il tuo contributo sia concesso con licenza Apache-2.0, come indicato in `LICENSE`.

## Sicurezza

Segnala le vulnerabilità in privato; vedi `SECURITY.md`.

La partecipazione è disciplinata dal [Codice di condotta](CODE_OF_CONDUCT.it.md).

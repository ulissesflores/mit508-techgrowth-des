<!--
SPDX-License-Identifier: CC-BY-4.0
SPDX-FileCopyrightText: 2026 Carlos Ulisses Flores (Codex Hash Ltda.)
-->

# Cómo contribuir

[English](../../CONTRIBUTING.md) · [Português (Brasil)](CONTRIBUTING.pt-BR.md) · **Español** · [Italiano](CONTRIBUTING.it.md) · [עברית](CONTRIBUTING.he.md)

Gracias por tu interés. Este es un estudio de simulación cuyos números publicados provienen de ejecuciones con semilla fija, por lo que algunas reglas difieren de las de un proyecto común.

## Preparación

```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt   # Python 3.10, 3.11 o 3.12; ruff está fijado en este archivo
```

## Las verificaciones obligatorias

Todo cambio debe dejar en verde todos los pasos siguientes (es lo que ejecuta el CI):

```bash
ruff check src/ tests/ scripts/ assets/
pytest tests/ assets/brand -v --tb=short
python -m src.main   # la ejecución completa; el CI corre una versión de 5 segundos
```

## Reglas

1. **Todo número publicado es rastreable hasta una ejecución con semilla fija.** La tabla del README proviene de `output/multi_seed.json`, generado por `python scripts/multi_seed.py` (semillas 42 a 51). Vuelve a generarlo; nunca lo edites a mano. Si un número cambia, explica el motivo en el pull request. Una funcionalidad nueva (un script, una verificación, una figura) llega con una prueba en `tests/`, añadida en el mismo pull request; el CI ejecuta la suite en cada pull request.
2. **Nunca reescribas la versión archivada.** La versión 1.0.0 (etiqueta `v1.0.0`, DOI 10.5281/zenodo.19244059) permanece tal como se archivó; una corrección va en un commit nuevo, con el motivo, sin modificar la versión archivada.
3. **Mantén las ejecuciones deterministas.** Un cambio en la simulación debe conservar el mismo resultado para la misma semilla, y un cambio de comportamiento necesita una prueba en `tests/test_simulation.py`.
4. **Sin datos privados.** Sin rutas personales, tokens ni correos electrónicos privados; la única excepción son los metadatos públicos de autoría.

## Qué se agradece

Un comando de la documentación que falla; una figura o un número que no coincide con lo que produce el código; un problema de dependencias; un desacuerdo sobre el modelado, como issue público.

## Pull requests

Describe en pocas líneas qué cambió y por qué. Mantén los commits pequeños; los mensajes de commit van en inglés, en imperativo, con un título de 50 caracteres como máximo. Los cambios llegan a `main` solo mediante un pull request que pase las verificaciones del CI.

Al contribuir aceptas que tu contribución se licencie bajo Apache-2.0, como se indica en `LICENSE`.

## Seguridad

Reporta las vulnerabilidades de forma privada; consulta `SECURITY.md`.

La participación se rige por el [Código de conducta](CODE_OF_CONDUCT.es.md).

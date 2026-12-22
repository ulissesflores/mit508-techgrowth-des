<!--
SPDX-License-Identifier: CC-BY-4.0
SPDX-FileCopyrightText: 2026 Carlos Ulisses Flores (Codex Hash Ltda.)
-->

# Como contribuir

[English](../../CONTRIBUTING.md) · **Português (Brasil)** · [Español](CONTRIBUTING.es.md) · [Italiano](CONTRIBUTING.it.md) · [עברית](CONTRIBUTING.he.md)

Obrigado pelo interesse. Este é um estudo de simulação cujos números publicados vêm de execuções com semente fixa, então algumas regras diferem das de um projeto comum.

## Preparação

```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt   # Python 3.10, 3.11 ou 3.12; o ruff está fixado neste arquivo
```

## As verificações obrigatórias

Toda mudança deve deixar todos os itens abaixo verdes (é o que o CI executa):

```bash
ruff check src/ tests/ scripts/ assets/
pytest tests/ assets/brand -v --tb=short
python -m src.main   # a execução completa; o CI roda uma versão de 5 segundos dela
```

## Regras

1. **Todo número publicado é rastreável até uma execução com semente fixa.** A tabela do README vem de `output/multi_seed.json`, gerado por `python scripts/multi_seed.py` (sementes 42 a 51). Gere-o de novo; nunca o edite à mão. Se um número mudar, explique o motivo no pull request. Funcionalidade nova (um script, uma verificação, uma figura) vem com um teste em `tests/`, adicionado no mesmo pull request; o CI roda a suíte em todo pull request.
2. **Nunca reescreva a versão arquivada.** A versão 1.0.0 (tag `v1.0.0`, DOI 10.5281/zenodo.19244059) permanece como foi arquivada; uma correção entra em um novo commit, com o motivo, sem alterar a versão arquivada.
3. **Mantenha as execuções determinísticas.** Uma mudança na simulação deve manter o mesmo resultado para a mesma semente, e uma mudança de comportamento precisa de um teste em `tests/test_simulation.py`.
4. **Nenhum dado privado.** Nenhum caminho pessoal, token ou e-mail privado; a única exceção são os metadados públicos de autoria.

## O que é bem-vindo

Um comando da documentação que falha; uma figura ou um número que não corresponde ao que o código produz; um problema de dependência; uma discordância sobre a modelagem, como issue pública.

## Pull requests

Descreva em poucas linhas o que mudou e por quê. Mantenha os commits pequenos; as mensagens de commit são em inglês, no imperativo, com título de no máximo 50 caracteres. As mudanças chegam à `main` somente por um pull request que passe nas verificações do CI.

Ao contribuir, você concorda que sua contribuição seja licenciada sob Apache-2.0, conforme indicado em `LICENSE`.

## Segurança

Relate vulnerabilidades de forma privada; veja `SECURITY.md`.

A participação é regida pelo [Código de Conduta](CODE_OF_CONDUCT.pt-BR.md).

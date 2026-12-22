<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/banner-pt-BR-dark.svg">
  <img src="assets/brand/banner-pt-BR-light.svg" alt="TechGrowth DES: em um pico acima da capacidade, a maioria dos eventos descumpre o SLA de 300 ms. Durante o pico, a utilização é de 1,08, 19,1% dos eventos cumprem o SLA e o p99 médio é de 3,9 s, variando de 2,5 a 6,0 s conforme a semente" width="900">
</picture>

[English](README.md) · **Português (Brasil)** · [Español](README.es.md) · [Italiano](README.it.md) · [עברית](README.he.md)

**Uma simulação de eventos discretos de um pipeline Kafka → Flink → Iceberg sob um pico de Black Friday e partições de rede no estilo PACELC, com dez sementes que mostram quão pouco uma única execução comprova.**

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.19244058.svg)](https://doi.org/10.5281/zenodo.19244058)
[![License: Apache-2.0](https://img.shields.io/badge/License-Apache_2.0-blue.svg)](https://opensource.org/licenses/Apache-2.0)
[![Python 3.10+](https://img.shields.io/badge/python-3.10+-blue.svg)](https://www.python.org/downloads/)
[![CI](https://github.com/ulissesflores/mit508-techgrowth-des/actions/workflows/ci.yml/badge.svg)](https://github.com/ulissesflores/mit508-techgrowth-des/actions/workflows/ci.yml)
[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ulissesflores/mit508-techgrowth-des/blob/main/colab/TechGrowth_DES.ipynb)
[![OpenSSF Best Practices](https://www.bestpractices.dev/projects/18571/badge)](https://www.bestpractices.dev/projects/18571)

</div>

> [!IMPORTANT]
> **Resultado.** Neste modelo, o pico excede a capacidade (utilização de 1,08), de modo que a fila acumulada tende a crescer
> durante o pico. Ao longo do cenário de 60 segundos, 19,1% dos eventos concluídos cumprem o SLA de 300 ms (média das sementes
> 42 a 51), e a latência p99 média é de 3,9 s. A mesma configuração produz um p99 de 2,5 s a 6,0 s quando se altera
> apenas a semente, uma variação por um fator de 2,4. Um número obtido com uma única semente não constitui um resultado.
> O modelo não distingue quanto do descumprimento se deve à sobrecarga, às partições e à variabilidade do tempo de serviço.

<p align="center">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/cards-pt-BR-dark.svg">
  <img src="assets/brand/cards-pt-BR-light.svg" alt="Quatro células: 19,1% dos eventos concluídos cumprem o SLA de 300 ms no cenário de 60 s. Latência p99 média de 3,9 s. Utilização esperada de 1,08 no pico. Razão de 2,4x entre o maior e o menor p99 entre 10 sementes" width="900">
</picture>
</p>

> [!NOTE]
> **Origem e correção.** Este repositório surgiu como uma simulação para uma disciplina de pós-graduação (versão 1.0.0,
> arquivada em [10.5281/zenodo.19244059](https://doi.org/10.5281/zenodo.19244059)). Nessa versão, o cumprimento de 100% do SLA
> era garantido pela configuração (uma meta de 300 s em um horizonte de 60 s), o regime de pico excedia a
> capacidade (utilização de 1,08, não "estável"), o componente descrito como shuffle sharding usava round-robin por evento
> e todos os números vinham de uma única semente (entre as sementes 42–51, o p99 variou de 2,5 s a 6,0 s). A questão das células e
> do particionamento é agora estudada com a mesma capacidade e a mesma métrica no artigo pré-registrado
> *The price of isolation: when splitting a service into cells pays off*
> (DOI [10.5281/zenodo.25533200](https://doi.org/10.5281/zenodo.25533200); pacote de replicação
> [mit507-yape-architecture-sim](https://github.com/ulissesflores/mit507-yape-architecture-sim), DOI de conceito
> [10.5281/zenodo.18641335](https://doi.org/10.5281/zenodo.18641335)). O código original
> permanece no histórico git deste repositório (tag `v1.0.0`), assim como o artigo e o apêndice, ambos adicionados após essa
> tag.

## Contribuições

1. **Um modelo pequeno e executável de um pico em um pipeline baseado em células**: chegadas de Poisson, soma dos tempos
   de serviço log-normais do Flink e do Iceberg, distribuição round-robin entre 10 células de 14 consumidores,
   uma perturbação na cauda da distribuição de latência e injeção de partições (`src/`).
2. **Resultados que mostram a própria variabilidade**: p50, p99 e cumprimento do SLA por semente, de 42 a 51, com a
   média entre sementes e um intervalo de confiança de 95% para essa média com a distribuição t de Student, em `output/multi_seed.json`.
3. **Verificações executáveis com um único comando**: 15 testes da configuração, da atribuição dos eventos às células, da taxa de chegada, da
   Lei de Little em regime estável e da métrica do SLA, além de uma reexecução que regenera a tabela byte por byte.

## Visão geral do modelo

```mermaid
flowchart LR
    A["Kafka producer<br/>Poisson arrivals<br/>578 events/s, burst 5,800"] --> B["round-robin<br/>cell = event_id mod 10"]
    B --> C["cell: 14 consumers<br/>queue, then Flink<br/>(log-normal)"]
    C --> D["Iceberg commit<br/>(log-normal)"]
    D --> E["latency = arrival to commit<br/>compared with the 300 ms SLA"]
    P["partition: one cell, 2 s,<br/>service time x 50 for work<br/>that starts in it"] -.-> C
    T["tail: 0.3% of events,<br/>service time x 20"] -.-> C
```

O cenário dura 60 s: carga nominal, um pico de 15 s a 45 s e novamente carga nominal. O tempo médio de serviço,
incluindo as médias log-normais e a cauda, é de 26,17 ms. Com 140 consumidores, a capacidade é de cerca de 5.350 eventos/s,
portanto a utilização é de 0,11 em operação nominal e de 1,08 durante o pico. Essa é a capacidade sem
partições. Durante uma partição, a capacidade efetiva é menor. A maioria dos eventos chega durante o pico, o que explica
o baixo cumprimento do SLA no cenário como um todo. A taxa de chegada é constante por trechos. Um intervalo que cruza 15 s
ou 45 s mantém a taxa usada no sorteio, uma pequena aproximação.

## Início rápido

### Opção 1: Google Colab

[Abrir `TechGrowth_DES.ipynb`](https://colab.research.google.com/github/ulissesflores/mit508-techgrowth-des/blob/main/colab/TechGrowth_DES.ipynb)
permite executar a simulação sem configuração prévia.

### Opção 2: local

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

Executar o último comando e depois `git diff HEAD -- output/multi_seed.json` não mostra diferenças. A tabela registrada no repositório
é a que o código produz. Isso foi verificado em 2026-12-22 com Python 3.12.12, NumPy 2.5.5, SciPy 1.18.1, SimPy 4.1.2 e
Matplotlib 3.11.2. O arquivo `requirements.txt` define apenas limites inferiores, e `output/experiment_provenance.json` lista
os limites de versão, não as versões instaladas.

<p align="center">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/demo/verify-dark.gif">
  <img src="assets/demo/verify-light.gif" alt="Gravação do terminal: pytest informa que 15 testes passaram, multi_seed.py exibe as médias e os intervalos de variação e git diff confirma que multi_seed.json é idêntico ao arquivo em HEAD" width="800">
</picture>
</p>

### Opção 3: Docker

A imagem executa a simulação com a semente 42 (`python -m src.main`), sem gerar a tabela das dez sementes.

```bash
docker build -t techgrowth-des .
docker run -v "$(pwd)/output:/app/output" techgrowth-des
```

## Resultados

Sementes 42–51, SLA de latência de 300 ms, eventos concluídos dentro do horizonte de 60 segundos:

| Métrica | Média | IC de 95% (t de Student, n = 10) | Variação entre sementes |
|---|---|---|---|
| Latência p50 | 1.164 ms | 1.087 a 1.240 ms | 1.020 a 1.364 ms |
| Latência p99 | 3.865 ms | 2.927 a 4.803 ms | 2.479 a 5.982 ms |
| Cumprimento do SLA de 300 ms | 19,1% | 18,0 a 20,1% | 17,0 a 21,8% |

Os percentis excluem os eventos ainda não concluídos ao fim do horizonte (11 a 111 por semente), entre eles
eventos em atendimento. Incluí-los poderia elevar ou reduzir os percentis. As figuras e o arquivo
`output/relatorio_des.md` descrevem a semente 42.

<p align="center">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/chart-pt-BR-dark.svg">
  <img src="assets/brand/chart-pt-BR-light.svg" alt="Latência p99 de cada semente no cenário de Black Friday em comparação com o limite do SLA de 0,3 s por evento, em segundos: sementes de 42 a 51 entre 2,5 e 6,0" width="900">
</picture>
</p>

## O que se afirma e o que não se afirma

| O que se afirma | O que não se afirma |
|---|---|
| Nesta configuração, o pico excede a capacidade e 19,1% dos eventos concluídos cumprem o SLA de 300 ms (média de 10 sementes). | Que a sobrecarga por si só causa o descumprimento. Não se distinguem os efeitos das partições, dos eventos de cauda e da variabilidade do tempo de serviço. |
| Alterar apenas a semente faz o p99 variar entre 2,5 s e 6,0 s, portanto uma única execução não constitui um resultado. | Que houve análise de sensibilidade. Executou-se uma única configuração. As dez sementes mostram a variabilidade amostral, não a incerteza dos parâmetros. |
| O intervalo é um intervalo de confiança de 95% com a distribuição t de Student para a média de 10 sementes. | Que os fluxos de números aleatórios são disjuntos. O fluxo de partições da semente `s` tem o mesmo estado inicial que o fluxo principal da semente `s + 7`. |
| Os eventos são atribuídos às células por round-robin com base no número do evento. | Que se usa shuffle sharding ou afinidade por chave, ou qualquer afirmação sobre isolamento de células. O artigo citado acima estuda essa questão. |
| Uma partição multiplica por 50 o tempo de serviço das tarefas que começam em uma célula durante 2 s. | Que há uma escolha entre consistência e disponibilidade. Nada aqui modela o compromisso em si descrito pelo PACELC. |
| As latências abrangem os eventos concluídos dentro do horizonte. | As latências dos 11 a 111 eventos por semente não concluídos aos 60 s, entre eles eventos em atendimento. |

## Estrutura do repositório

```text
src/        simulation, configuration, and report generation
scripts/    multi-seed runs
tests/      regression checks of the simulation
output/     generated figures, per-seed results and the seed-42 report
colab/      notebook-based reproducible execution
assets/     README pictures drawn from the results (assets/brand) and terminal recordings (assets/demo)
docs/       architecture decision records and translated community files
```

## Documentação

- [`CONTRIBUTING.md`](CONTRIBUTING.md), [`CODE_OF_CONDUCT.md`](CODE_OF_CONDUCT.md) e [`SECURITY.md`](SECURITY.md), com traduções em [`docs/community/`](docs/community/).
- Registros de decisões: [`docs/adr/`](docs/adr/) (base de referência para a comunidade e a cadeia de suprimentos, respostas sobre boas práticas, [imagens do README geradas a partir dos resultados](docs/adr/0003-readme-pictures-drawn-from-the-results.md)).
- O comando `python assets/brand/make_brand.py` redesenha as imagens a partir dos resultados. O comando `python -m pytest assets/brand` verifica se cada número exibido nelas vem de `output/multi_seed.json` e `src/config.py`.

## Autoria

**Carlos Ulisses Flores**, Codex Hash Research Laboratory.

[![ORCID](https://img.shields.io/badge/ORCID-0000--0002--6034--7765-A6CE39.svg?logo=orcid&logoColor=white)](https://orcid.org/0000-0002-6034-7765)
[![Website](https://img.shields.io/badge/website-ulissesflores.com-black.svg)](https://ulissesflores.com)
[![Lattes](https://img.shields.io/badge/Lattes-6905246706890561-blue.svg)](https://lattes.cnpq.br/6905246706890561)

## Citação

Se usar este repositório em trabalhos acadêmicos ou técnicos, cite o artefato de software publicado:

- DOI de todas as versões (direciona para a versão publicada mais recente): [10.5281/zenodo.19244058](https://doi.org/10.5281/zenodo.19244058). A única versão publicada até agora é a v1.0.0, [10.5281/zenodo.19244059](https://doi.org/10.5281/zenodo.19244059), que este README corrige. O estado corrigido (versão 1.1.0 nos metadados) ainda não tem publicação nem DOI próprios. Até que os tenha, cite o DOI de conceito junto com o commit utilizado.
- Metadados de citação: [CITATION.cff](./CITATION.cff), [codemeta.json](./codemeta.json), [.zenodo.json](./.zenodo.json)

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

## Licença

O código e as imagens geradas estão sob a licença [Apache-2.0](LICENSE). Os registros de decisões em `docs/adr/` trazem um aviso CC BY 4.0 no cabeçalho.

## Referências

As principais referências incluem a Lei de Little, os compromissos do PACELC, a literatura sobre a cauda da distribuição de latência e trabalhos sobre arquiteturas lakehouse e data mesh. As referências usadas pela simulação estão listadas em `output/relatorio_des.md`.

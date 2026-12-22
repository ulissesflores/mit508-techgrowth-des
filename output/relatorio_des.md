# Relatório da simulação — TechGrowth DES

**Autor:** Carlos Ulisses Flores
**ORCID:** [0000-0002-6034-7765](https://orcid.org/0000-0002-6034-7765)
**Data:** 22/12/2026 02:10
**Seed:** 42

---

## 1. Parâmetros do Experimento

| Parâmetro | Valor |
|-----------|-------|
| Duração da simulação | 60 s |
| Taxa nominal | 578 eps |
| Taxa burst (Black Friday) | 5800 eps |
| Janela de burst | 15s – 45s |
| Número de células | 10 |
| Consumers/célula | 14 |
| SLA alvo | 300 ms |
| Partições PACELC | Habilitadas |
| Prob. de partição | 0.033/s (~1 a cada 30s) |
| Duração da partição | 2000 ms |

## 2. Resultados

| Métrica | Valor |
|---------|-------|
| Total de eventos processados | 191,317 |
| **Conformidade SLA geral** | **19.3%** |
| Latência P50 | 1218.9 ms |
| Latência P95 | 2504.8 ms |
| Latência P99 | 2764.1 ms |
| Latência máxima | 3687.8 ms |
| Partições injetadas | 2 |
| Eventos durante partição | 58 |
| **SLA durante partição** | **0.0%** |
| P99 durante partição | 3206.0 ms |

## 3. Análise

### 3.1 Conformidade com SLA

Com a semente 42, 19.3% dos eventos concluídos ficaram dentro do SLA de 300 ms. O serviço médio esperado é 26.17 ms; a utilização esperada é 0.108 no regime nominal e 1.084 no burst (5800 eps). Com utilização acima de 1, a fila cresce durante o burst. Eventos não concluídos até o fim do horizonte não entram nas métricas. A variação entre sementes está em `multi_seed.json`.

### 3.2 Partições de rede

Foram injetadas 2 partições. O P99 dos eventos marcados como processados durante partição foi 3206.0 ms (geral: 2764.1 ms) e a conformidade desses eventos foi 0.0%. A atribuição de célula é round-robin por evento (`event_id % 10`), sem afinidade por chave.

## 4. Artefatos Gerados

- `fig1_latencia_tempo.png/pdf` — Latência ao longo do tempo
- `fig2_ecdf_latencia.png/pdf` — ECDF com SLA
- `fig3_consumer_lag.png/pdf` — Consumer lag
- `fig4_throughput.png/pdf` — Throughput efetivo
- `fig5_violin_celulas.png/pdf` — Distribuição por célula
- `fig6_pacelc_impacto.png/pdf` — Impacto de partições PACELC
- `experiment_provenance.json` — Proveniência experimental

---

**Referências utilizadas na simulação:**

1. Abadi, D. J. (2012). Consistency Tradeoffs in Modern Distributed Database System Design. *IEEE Computer*, 45(2), 37-42. DOI: 10.1109/MC.2012.33
2. Wang, G. et al. (2021). Consistency and Completeness: Rethinking Distributed Stream Processing in Apache Kafka. *SIGMOD '21*, 2602-2613. DOI: 10.1145/3448016.3457556
3. Dean, J. & Barroso, L. A. (2013). The Tail at Scale. *Communications of the ACM*, 56(2), 74-80. DOI: 10.1145/2408776.2408794
4. Little, J. D. C. (1961). A Proof for the Queuing Formula: L = λW. *Operations Research*, 9(3), 383-387. DOI: 10.1287/opre.9.3.383

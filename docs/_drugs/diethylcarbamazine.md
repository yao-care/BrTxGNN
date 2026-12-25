---
layout: default
title: Diethylcarbamazine
parent: Apenas Predição do Modelo (L5)
nav_order: 268
evidence_level: L5
indication_count: 2
last_modified_at: 2026-11-24
description: "Diethylcarbamazine: nova indicação prevista, Linfedema sindrômico (syndromic lymphedema) (nível de evidência L5). Indicação original: Antiparasitários"
monitor_inn: "diethylcarbamazine"
predicted_indications: ["syndromic lymphedema", "primary lymphedema"]
---

# Diethylcarbamazine
{: .fs-9 }

Nível de evidência: **L5** | Indicações previstas: **2** 
{: .fs-6 .fw-300 }

---

## Índice
{: .no_toc .text-delta }

1. TOC
{:toc}

---

<div id="pharmacist" markdown="1">

## Relatório de avaliação farmacêutica

</div>

## Dietilcarbamazina: De antiparasitário a linfedema sindrômico
{: .text-alpha }

## Resumo em Uma Frase

A dietilcarbamazina é um medicamento antifilarial, registrado na ANVISA com a indicação genérica de "antiparasitários".
O modelo TxGNN prevê que pode ser eficaz para **linfedema sindrômico (syndromic lymphedema)**, mas atualmente há **0 ensaios clínicos** e **2 publicações** (uma revisão e um relato de caso) ligadas indiretamente a esta direção. As evidências se referem à filariose, e não ao linfedema sindrômico em si.

## Visão Geral Rápida

| Item | Conteúdo |
|------|------|
| Indicação Original | Antiparasitários |
| Nova Indicação Prevista | Linfedema sindrômico (syndromic lymphedema) |
| Pontuação de Previsão TxGNN | 0,9959 |
| Nível de Evidência | L5 (apenas previsão do modelo, sem estudos diretos na nova indicação) |
| Situação no Mercado Brasileiro | Comercializado (registros ativos: 1 de 1) |
| Número de Registros | 1 (ativos: 1) |
| Decisão Recomendada | Hold |

> Observação: os dados compilados classificam a evidência como L4. Pelas regras de determinação adotadas neste relatório, não há estudos pré-clínicos ou de mecanismo para a nova indicação, e por isso o nível aplicável é L5. A decisão de Hold é a mesma nos dois casos.

## Por que Esta Previsão é Razoável?

Segundo o ChEMBL (EMBL-EBI), o mecanismo de ação registrado para Diethylcarbamazine é (tradução não oficial): “Modulador positivo do receptor GABA-A de nematódeos”. Texto original em inglês: "Nematode GABA-A receptor positive modulator" ([ChEMBL CHEMBL937 (diethylcarbamazine citrate): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL937), CC BY-SA 3.0; acessado em 2026-12-01). Segundo a literatura consultada, a dietilcarbamazina é principalmente um microfilaricida, que atua sobre o sistema neuromuscular dos parasitas e favorece a citotoxicidade mediada por fatores imunes. É um tratamento de referência para a filariose linfática.

A ligação com o linfedema é **indireta**. A filariose pode causar obstrução linfática e linfedema secundário, além de complicações como eosinofilia pulmonar tropical e quiluria com proteinúria. O linfedema sindrômico, porém, é uma condição genética e não infecciosa. Um fármaco que elimina parasitas não deveria corrigir a patologia de base.

A pontuação alta do modelo TxGNN (deep learning), de 0,9959, vem do modelo e pode refletir semelhanças que ele aprendeu entre doenças relacionadas, não evidência biológica. A previsão deve ser tratada como hipótese até que haja dados que a sustentem.

## Evidências de Ensaios Clínicos

Atualmente não há ensaios clínicos relacionados registrados.

## Evidências da Literatura

As publicações abaixo tratam de filariose e suas complicações. Nenhuma avalia a dietilcarbamazina em linfedema sindrômico.

| PMID | Ano | Tipo | Periódico | Principais Achados |
|------|-----|------|------|---------|
| [24772754](https://pubmed.ncbi.nlm.nih.gov/24772754/) | 2013 | Relato de caso | J Assoc Physicians India | Mulher de 28 anos com quiluria e proteinúria nefrótica secundárias à filariose, tratada com escleroterapia e dietilcarbamazina; assintomática após 19 meses |
| [1580599](https://pubmed.ncbi.nlm.nih.gov/1580599/) | 1992 | Revisão | Annu Rev Med | Descreve a eosinofilia pulmonar tropical, causada por hiper-reatividade imunológica a filárias |

## Informações de Comercialização no Brasil

<!-- licenses:begin -->

| Registro | Produto | Empresa detentora | Situação |
|------|------|------|------|
| 110630093 | DIETILCARBAMAZINA CITRATO | FUNDAÇÃO OSWALDO CRUZ | Ativo |

<!-- licenses:end -->

<!-- review:begin br-lf-20261225-diethylcarbamazine-1 -->

## Resumo dos fatos dos registros no Brasil

Esta tabela é gerada pelo programa a partir dos dados abertos de medicamentos da ANVISA usados neste relatório. Os dados de Diethylcarbamazine têm 1 registros: 1 vigentes e 0 cancelados. Os números da tabela contam apenas os registros vigentes, e o texto da coluna de itens é transcrito da ANVISA, sem tradução.

| Categoria | Item (como consta na ANVISA) | Registros vigentes |
|------|------|------|
| Classe terapêutica | ANTIPARASITARIOS | 1 |
| Categoria regulatória | Similar | 1 |
| Composição | Monofármaco | 1 |
| Empresa detentora | 33781055000135 - FUNDAÇÃO OSWALDO CRUZ | 1 |

Fonte: dados abertos de medicamentos da ANVISA, conforme os dados usados neste relatório; contagem sobre os 1 registros vigentes. O programa recalcula esta tabela sempre que os dados de registro mudam. Consultado em 2026-12-25.

<!-- review:end br-lf-20261225-diethylcarbamazine-1 -->

## Considerações de Segurança

Consulte a bula para informações de segurança. Não foram encontradas interações medicamentosas nos dados compilados.

## Conclusão e Próximos Passos

**Decisão: Hold**

**Justificativa:**
- Não há ensaios clínicos nem estudos diretos na nova indicação. A literatura trata apenas de filariose, e o linfedema sindrômico é genético e não infeccioso, o que torna o mecanismo implausível.

<!-- review:begin br-lic-20261106-diethylcarbamazine-1 -->

> **Correção de verificação (2026-11-06)**: Texto original: “A literatura trata apenas de filariose, e o linfedema sindrômico é genético e não infeccioso, o que torna o mecanismo implausível. Além disso, o único registro no Brasil está cancelado.” Removido: a afirmação de que os registros estariam cancelados, vencidos ou inválidos não correspondia aos dados de registro (dados abertos de medicamentos da ANVISA, em 2026-11-06). Os números atualizados de registros estão no resumo rápido e nas informações de comercialização. Fonte: [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv).

<!-- review:end br-lic-20261106-diethylcarbamazine-1 -->

**Para prosseguir, é necessário:**
- Dados do mecanismo de ação (consulta ao DrugBank)
- Bula da ANVISA com advertências e contraindicações, para a triagem de segurança
- Estudos pré-clínicos ou de mecanismo que justifiquem o uso em linfedema não infeccioso
- Avaliação da situação regulatória

<!-- review:begin br-lic-20261106-diethylcarbamazine-2 -->

> **Correção de verificação (2026-11-06)**: Texto original: “Avaliação da situação regulatória, já que não há registro válido no Brasil” Removido: a afirmação de que os registros estariam cancelados, vencidos ou inválidos não correspondia aos dados de registro (dados abertos de medicamentos da ANVISA, em 2026-11-06). Os números atualizados de registros estão no resumo rápido e nas informações de comercialização. Fonte: [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv).

<!-- review:end br-lic-20261106-diethylcarbamazine-2 -->

<!-- review:begin log -->

## Registro de verificação

Abaixo está o registro de verificação desta página: afirmações conferidas com os dados oficiais de registro (dados abertos de medicamentos da ANVISA). As correções se limitam a fatos básicos; as previsões do modelo, os níveis de evidência e as conclusões não foram reescritos. A frase que dizia não haver dados sobre o mecanismo de ação foi substituída por um trecho da bula oficial ou da base de dados citada (com tradução não oficial).

| Data da verificação | Item | Ação | Fonte |
|------|------|------|------|
| 2026-11-06 | Removido: “Além disso, o único registro no Brasil está cancelado” | Corrigido (revisado em 2026-11-24; versão anterior guardada no registro) | [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-11-06 | Removido: “já que não há registro válido no Brasil” | Corrigido (revisado em 2026-11-24; versão anterior guardada no registro) | [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-12-01 | Frase “não há dados sobre o mecanismo de ação” substituída por trecho da base de dados ChEMBL | Frase sobre a falta de dados do mecanismo de ação substituída por um trecho com fonte | [ChEMBL CHEMBL937 (diethylcarbamazine citrate): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL937) |
| 2026-12-25 | Resumo dos fatos dos registros da ANVISA no Brasil (contagem sobre 1 registros vigentes) | Seção com fontes acrescentada | [ANVISA — dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |

<!-- review:end log -->

## Aviso de isenção de responsabilidade

Este conteúdo é apenas para fins de pesquisa e não constitui aconselhamento médico.
É necessária validação clínica antes de qualquer aplicação clínica.

---


---
layout: default
title: Guselcumabe
parent: Apenas Predição do Modelo (L5)
nav_order: 451
evidence_level: L5
indication_count: 8
drugbank_id: DB11834
monitor_inn: "Guselkumab"
predicted_indications: ["drug-induced osteoporosis", "severe nonproliferative diabetic retinopathy", "diabetic retinopathy", "renal osteodystrophy", "congenital hypotrichosis with juvenile macular dystrophy", "primary release disorder of platelets", "Glanzmann thrombasthenia", "non-renal secondary hyperparathyroidism"]
last_modified_at: 2026-12-22
description: "Guselcumabe: nova indicação prevista, Osteoporose induzida por fármacos (drug-induced osteoporosis) (nível de evidência L5). No Brasil, registros na ANVISA: 1 (ativos: 1)"
---

# Guselcumabe
{: .fs-9 }

Nível de evidência: **L5** | Indicações previstas: **8** 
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

## Guselcumabe: Osteoporose induzida por fármacos (drug-induced osteoporosis)
{: .text-alpha }

## Resumo em Uma Frase

Guselcumabe é um anticorpo monoclonal que, segundo a classe terapêutica conhecida, atua inibindo a subunidade p19 da interleucina-23.
O modelo TxGNN prevê que pode ser eficaz para **Osteoporose induzida por fármacos (drug-induced osteoporosis)**,
mas atualmente há **0 ensaios clínicos** e **0 publicações** apoiando esta direção; trata-se apenas de uma previsão computacional.

## Visão Geral Rápida

| Item | Conteúdo |
|------|------|
| Indicação Original | Não consta nos dados locais |
| Nova Indicação Prevista | Osteoporose induzida por fármacos (drug-induced osteoporosis) |
| Pontuação de Previsão TxGNN | 0.9984 |
| Nível de Evidência | L5 |
| Situação no Mercado Brasileiro | Comercializado (registros ativos: 1 de 1) |
| Número de Registros | 1 (ativos: 1) |
| Decisão Recomendada | Hold |

## Por que Esta Previsão é Razoável?

Segundo a seção “Mechanism of Action” da bula aprovada pela FDA dos EUA (Prescribing Information) para Guselcumabe (tradução não oficial): “O guselcumabe é um anticorpo monoclonal humano IgG1λ que se liga seletivamente à subunidade p19 da interleucina 23 (IL-23) e inibe sua interação com o receptor de IL-23. A IL-23 é uma citocina de ocorrência natural que está envolvida em respostas inflamatórias e imunes normais.” Texto original em inglês: "Guselkumab is a human monoclonal IgG1λ antibody that selectively binds to the p19 subunit of interleukin 23 (IL-23) and inhibits its interaction with the IL-23 receptor. IL-23 is a naturally occurring cytokine that is involved in normal inflammatory and immune responses." ([DailyMed: Tremfya (guselkumab) prescribing information, Janssen Biotech, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=1e6dc9ae-1c4c-42d9-87aa-c315ecc51b56), versão de 2026-10-20; acessado em 2026-12-21). Segundo informações conhecidas, o guselcumabe é um inibidor da IL-23 (subunidade p19), e mecanisticamente a via IL-23/IL-17 pode ter papel na perda óssea inflamatória.

Essa é uma hipótese plausível, porém especulativa: não há dados clínicos nem literatura que avaliem o guselcumabe em osteoporose induzida por glicocorticoides ou por outros fármacos. A pontuação elevada do TxGNN (0,9984) é resultado de um cálculo computacional e não substitui evidência real.

A ausência de dados de mecanismo de ação formalmente registrados também limita a verificação mecanística da previsão.

## Informações de Comercialização no Brasil

<!-- licenses:begin -->

| Registro | Produto | Empresa detentora | Situação |
|------|------|------|------|
| 112363418 | TREMFYA | JANSSEN-CILAG FARMACÊUTICA LTDA | Ativo |

<!-- licenses:end -->

<!-- review:begin br-lf-20261225-guselcumabe-1 -->

## Resumo dos fatos dos registros no Brasil

Esta tabela é gerada pelo programa a partir dos dados abertos de medicamentos da ANVISA usados neste relatório. Os dados de Guselcumabe têm 1 registros: 1 vigentes e 0 cancelados. Os números da tabela contam apenas os registros vigentes, e o texto da coluna de itens é transcrito da ANVISA, sem tradução.

| Categoria | Item (como consta na ANVISA) | Registros vigentes |
|------|------|------|
| Classe terapêutica | IMUNOSSUPRESSORES | 1 |
| Categoria regulatória | Biológico | 1 |
| Composição | Monofármaco | 1 |
| Empresa detentora | 51780468000187 - JANSSEN-CILAG FARMACÊUTICA LTDA | 1 |

Fonte: dados abertos de medicamentos da ANVISA, conforme os dados usados neste relatório; contagem sobre os 1 registros vigentes. O programa recalcula esta tabela sempre que os dados de registro mudam. Consultado em 2026-12-25.

<!-- review:end br-lf-20261225-guselcumabe-1 -->

## Considerações de Segurança

Consulte a bula para informações de segurança.

## Conclusão e Próximos Passos

**Decisão: Hold**

**Justificativa:**
Não há ensaios clínicos nem publicações que estudem o guselcumabe na osteoporose induzida por fármacos. A previsão se apoia somente no modelo computacional (nível de evidência L5), e o mecanismo de ação não está documentado nos dados compilados.

**Para prosseguir, é necessário:**
- Obter e analisar a bula da ANVISA (advertências e contraindicações), hoje ausente e que impede a triagem de segurança
- Complementar os dados de mecanismo de ação (por exemplo, via DrugBank)
- Realizar revisão de literatura e estudos pré-clínicos sobre o papel da IL-23 na perda óssea induzida por fármacos
- Se houver sinal de plausibilidade, planejar estudos exploratórios antes de qualquer ensaio clínico

<!-- review:begin log -->

## Registro de verificação

Abaixo está o registro de verificação desta página: afirmações conferidas com os dados oficiais de registro (dados abertos de medicamentos da ANVISA). As correções se limitam a fatos básicos; as previsões do modelo, os níveis de evidência e as conclusões não foram reescritos. A frase que dizia não haver dados sobre o mecanismo de ação foi substituída por um trecho da bula oficial ou da base de dados citada (com tradução não oficial).

| Data da verificação | Item | Ação | Fonte |
|------|------|------|------|
| 2026-12-21 | Frase “não há dados sobre o mecanismo de ação” substituída por trecho da bula dos EUA | Frase sobre a falta de dados do mecanismo de ação substituída por um trecho com fonte | [DailyMed: Tremfya (guselkumab) prescribing information, Janssen Biotech, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=1e6dc9ae-1c4c-42d9-87aa-c315ecc51b56) |
| 2026-12-25 | Resumo dos fatos dos registros da ANVISA no Brasil (contagem sobre 1 registros vigentes) | Seção com fontes acrescentada | [ANVISA — dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |

<!-- review:end log -->

## Aviso de isenção de responsabilidade

Este conteúdo é apenas para fins de pesquisa e não constitui aconselhamento médico.
É necessária validação clínica antes de qualquer aplicação clínica.

---


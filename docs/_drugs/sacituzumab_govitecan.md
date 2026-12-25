---
layout: default
title: Sacituzumab Govitecan
parent: Apenas Predição do Modelo (L5)
nav_order: 576
evidence_level: L5
indication_count: 4
last_modified_at: 2026-11-24
monitor_inn: "sacituzumab govitecan"
predicted_indications: ["drug-induced osteoporosis", "severe nonproliferative diabetic retinopathy", "diabetic retinopathy", "diabetic cataract"]
description: "Sacituzumab Govitecan: nova indicação prevista, Osteoporose induzida por fármacos (drug-induced osteoporosis) (nível de evidência L5). No Brasil, registros na ANVISA: 1 (ativos: 1)"
---

# Sacituzumab Govitecan
{: .fs-9 }

Nível de evidência: **L5** | Indicações previstas: **4** 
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

## Sacituzumab Govitecan: Osteoporose induzida por fármacos (drug-induced osteoporosis)
{: .text-alpha }

## Resumo em Uma Frase

Sacituzumabe govitecana (TRODELVY) é um conjugado anticorpo-fármaco dirigido ao Trop-2, que carrega o SN-38 (inibidor da topoisomerase I) e é um agente citotóxico usado em oncologia. Nos dados compilados para este relatório, o texto da indicação original não consta no registro brasileiro.
O modelo TxGNN prevê que pode ser eficaz para **osteoporose induzida por fármacos (drug-induced osteoporosis)**, mas há **0 ensaios clínicos** e **0 publicações** apoiando esta direção. Trata-se de uma previsão puramente computacional.

## Visão Geral Rápida

| Item | Conteúdo |
|------|------|
| Indicação Original | Não consta nos dados locais |
| Nova Indicação Prevista | Osteoporose induzida por fármacos (drug-induced osteoporosis) |
| Pontuação de Previsão TxGNN | 0.9978 |
| Nível de Evidência | L5 |
| Situação no Mercado Brasileiro | Comercializado (registros ativos: 1 de 1) |
| Número de Registros | 1 (ativos: 1) |
| Decisão Recomendada | Hold |

## Por que Esta Previsão é Razoável?

Segundo a seção “Mechanism of Action” da bula aprovada pela FDA dos EUA (Prescribing Information) para Sacituzumab Govitecan (tradução não oficial): “O sacituzumabe govitecana-hziy é um conjugado anticorpo-fármaco direcionado ao Trop-2. O sacituzumabe é um anticorpo humanizado que reconhece o Trop-2. A pequena molécula, SN-38, é um inibidor da topoisomerase I, que está ligada covalentemente ao anticorpo por um ligante.” Texto original em inglês: "Sacituzumab govitecan-hziy is a Trop-2-directed antibody-drug conjugate. Sacituzumab is a humanized antibody that recognizes Trop-2. The small molecule, SN-38, is a topoisomerase I inhibitor, which is covalently attached to the antibody by a linker." ([DailyMed: Trodelvy (sacituzumab govitecan) prescribing information, Gilead Sciences, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=57a597d2-03f0-472e-b148-016d7169169d), versão de 2026-06-24; acessado em 2026-11-19). Segundo informações conhecidas, o sacituzumabe govitecana é um anticorpo dirigido ao Trop-2 ligado ao SN-38, metabólito ativo do irinotecano, que inibe a topoisomerase I e causa dano ao DNA em células tumorais.

**Não se estabelece um vínculo mecanístico plausível** com a osteoporose induzida por fármacos. A quimioterapia citotóxica está, em geral, mais associada à perda óssea do que à proteção óssea. A pontuação elevada do TxGNN (0,9978) vem do modelo TxGNN (deep learning) e pode refletir semelhanças que o modelo aprendeu entre doenças relacionadas, e não evidência biológica nem um mecanismo terapêutico real.

Outras indicações previstas pelo modelo também carecem de respaldo. Para retinopatia diabética grave não proliferativa (0.9969), retinopatia diabética (0.9960) e catarata diabética (0.9912), não há ensaios nem literatura, e o risco do uso sistêmico de um citotóxico (mielossupressão, infecções) em população crônica não oncológica é desfavorável.

## Informações de Comercialização no Brasil

<!-- licenses:begin -->

| Registro | Produto | Empresa detentora | Situação |
|------|------|------|------|
| 109290012 | TRODELVY | GILEAD SCIENCES FARMACEUTICA DO BRASIL LTDA | Ativo |

<!-- licenses:end -->

## Citotoxicidade

| Item | Conteúdo |
|------|------|
| Classificação de Citotoxicidade | Conjugado anticorpo-fármaco com carga citotóxica (inibidor da topoisomerase I, SN-38) |
| Risco de Mielossupressão | Consulte as advertências e precauções na bula |
| Classificação de Emetogenicidade | Consulte as advertências e precauções na bula |
| Itens de Monitoramento | Consulte a bula; em geral, hemograma completo com diferencial e função hepática e renal |
| Proteção no Manuseio | Seguir os regulamentos de manuseio de citotóxicos |

<!-- review:begin br-lf-20261225-sacituzumab_govitecan-1 -->

## Resumo dos fatos dos registros no Brasil

Esta tabela é gerada pelo programa a partir dos dados abertos de medicamentos da ANVISA usados neste relatório. Os dados de Sacituzumab Govitecan têm 1 registros: 1 vigentes e 0 cancelados. Os números da tabela contam apenas os registros vigentes, e o texto da coluna de itens é transcrito da ANVISA, sem tradução.

| Categoria | Item (como consta na ANVISA) | Registros vigentes |
|------|------|------|
| Categoria regulatória | Biológico | 1 |
| Composição | Monofármaco | 1 |
| Empresa detentora | 15670288000189 - GILEAD SCIENCES FARMACEUTICA DO BRASIL LTDA | 1 |

Fonte: dados abertos de medicamentos da ANVISA, conforme os dados usados neste relatório; contagem sobre os 1 registros vigentes. O programa recalcula esta tabela sempre que os dados de registro mudam. Consultado em 2026-12-25.

<!-- review:end br-lf-20261225-sacituzumab_govitecan-1 -->

## Considerações de Segurança

- **Interações Medicamentosas**: foram identificadas 40 interações no total. Entre as principais:
  - **Gravidade maior**: deferiprona, fostamatinibe, adalimumabe, apalutamida, certolizumabe pegol, cladribina, dacomitinibe, irinotecano, leflunomida, natalizumabe, nilotinibe e ozanimode.
  - **Gravidade moderada**: alefacepte, alentuzumabe, anaquinra, canaquinumabe, fumarato de dimetila, lorlatinibe, ocrelizumabe e omacetaxina mepesuccinato.

Para advertências e contraindicações, consulte a bula.

## Conclusão e Próximos Passos

**Decisão: Hold**

**Justificativa:**
- A previsão é apenas computacional (L5), sem ensaios clínicos nem literatura, sem vínculo mecanístico plausível e com perfil de toxicidade desfavorável para uso sistêmico em condições não oncológicas.

<!-- review:begin br-lic-20261106-sacituzumab_govitecan-1 -->

> **Correção de verificação (2026-11-06)**: Texto original: “A previsão é apenas computacional (L5), sem ensaios clínicos nem literatura, sem vínculo mecanístico plausível e com perfil de toxicidade desfavorável para uso sistêmico em condições não oncológicas. Além disso, o único registro brasileiro está cancelado.” Removido: a afirmação de que os registros estariam cancelados, vencidos ou inválidos não correspondia aos dados de registro (dados abertos de medicamentos da ANVISA, em 2026-11-06). Os números atualizados de registros estão no resumo rápido e nas informações de comercialização. Fonte: [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv).

<!-- review:end br-lic-20261106-sacituzumab_govitecan-1 -->

**Para prosseguir, é necessário:**
- Obter e analisar a bula na ANVISA (advertências e contraindicações), pois a triagem de segurança está bloqueada
- Complementar os dados do mecanismo de ação via DrugBank
- Realizar validação pré-clínica de um mecanismo plausível antes de qualquer estudo clínico
- Confirmar a indicação original e a situação regulatória do produto no Brasil

<!-- review:begin log -->

## Registro de verificação

Abaixo está o registro de verificação desta página: afirmações conferidas com os dados oficiais de registro (dados abertos de medicamentos da ANVISA). As correções se limitam a fatos básicos; as previsões do modelo, os níveis de evidência e as conclusões não foram reescritos. A frase que dizia não haver dados sobre o mecanismo de ação foi substituída por um trecho da bula oficial ou da base de dados citada (com tradução não oficial).

| Data da verificação | Item | Ação | Fonte |
|------|------|------|------|
| 2026-11-06 | Removido: “Além disso, o único registro brasileiro está cancelado” | Corrigido (revisado em 2026-11-24; versão anterior guardada no registro) | [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-11-19 | Frase “não há dados sobre o mecanismo de ação” substituída por trecho da bula dos EUA | Frase sobre a falta de dados do mecanismo de ação substituída por um trecho com fonte | [DailyMed: Trodelvy (sacituzumab govitecan) prescribing information, Gilead Sciences, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=57a597d2-03f0-472e-b148-016d7169169d) |
| 2026-12-25 | Resumo dos fatos dos registros da ANVISA no Brasil (contagem sobre 1 registros vigentes) | Seção com fontes acrescentada | [ANVISA — dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |

<!-- review:end log -->

## Aviso de isenção de responsabilidade

Este conteúdo é apenas para fins de pesquisa e não constitui aconselhamento médico.
É necessária validação clínica antes de qualquer aplicação clínica.

---


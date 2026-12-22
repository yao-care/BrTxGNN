---
layout: default
title: Prasugrel Hydrochloride
parent: Apenas Predição do Modelo (L5)
nav_order: 776
evidence_level: L5
indication_count: 9
drugbank_id: DB06209
monitor_inn: "Prasugrel"
predicted_indications: ["pulmonary hypertension", "migraine disorder", "migraine with brainstem aura", "kyphoscoliotic heart disease", "rheumatoid arthritis", "homozygous familial hypercholesterolemia", "hypoalphalipoproteinemia", "brachydactyly-syndactyly syndrome", "leprosy"]
last_modified_at: 2026-12-22
description: "Prasugrel Hydrochloride: nova indicação prevista, Hipertensão pulmonar (pulmonary hypertension) (nível de evidência L5). Indicação original: ANTIAGREGANTE PLAQUETARIO"
---

# Prasugrel Hydrochloride
{: .fs-9 }

Nível de evidência: **L5** | Indicações previstas: **9** 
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

## Prasugrel Hydrochloride: Hipertensão pulmonar (pulmonary hypertension)
{: .text-alpha }

## Resumo em Uma Frase

Prasugrel é um antiagregante plaquetário que atua como inibidor do receptor P2Y12.
O modelo TxGNN prevê que pode ser eficaz para **Hipertensão pulmonar (pulmonary hypertension)**,
mas até o momento há **0 ensaios clínicos** e **2 publicações** (nenhuma delas testa o prasugrel nessa condição) associados a esta previsão. Trata-se, portanto, apenas de uma previsão do modelo.

## Visão Geral Rápida

| Item | Conteúdo |
|------|------|
| Indicação Original | ANTIAGREGANTE PLAQUETARIO |
| Nova Indicação Prevista | Hipertensão pulmonar (pulmonary hypertension) |
| Pontuação de Previsão TxGNN | 0.9988 |
| Nível de Evidência | L5 |
| Situação no Mercado Brasileiro | Comercializado (registros ativos: 1 de 1) |
| Número de Registros | 1 (ativos: 1) |
| Decisão Recomendada | Hold |

## Por que Esta Previsão é Razoável?

Segundo a seção “Mechanism of Action” da bula aprovada pela FDA dos EUA (Prescribing Information) para Prasugrel Hydrochloride (tradução não oficial): “O prasugrel é um inibidor da ativação e da agregação plaquetárias por meio da ligação irreversível de seu metabólito ativo à classe P2Y 12 de receptores de ADP nas plaquetas.” Texto original em inglês: "Prasugrel is an inhibitor of platelet activation and aggregation through the irreversible binding of its active metabolite to the P2Y 12 class of ADP receptors on platelets." ([DailyMed: Effient (prasugrel hydrochloride) prescribing information, Cosette Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=69ea2d58-5353-4222-b61f-cab976fa7e5e), versão de 2022-09-07; acessado em 2026-12-21). Segundo o conhecimento farmacológico geral, o prasugrel é um inibidor plaquetário do receptor P2Y12, que reduz a ativação e a agregação das plaquetas.

A ativação plaquetária e a trombose *in situ* estão implicadas no remodelamento vascular pulmonar. Por isso, uma justificativa antitrombótica é plausível do ponto de vista teórico. No entanto, não há evidência direta que a sustente.

As duas publicações recuperadas tratam da terapia de base para comorbidades em pacientes com COVID-19 e da adesão ao clopidogrel após síndrome coronariana aguda. Nenhuma delas testa o prasugrel em hipertensão pulmonar. A pontuação muito alta do modelo é apenas uma previsão e não substitui dados clínicos.

## Evidências de Ensaios Clínicos

Atualmente não há ensaios clínicos relacionados registrados.

## Evidências da Literatura

| PMID | Ano | Tipo | Periódico | Principais Achados |
|------|-----|------|------|---------|
| [34713782](https://pubmed.ncbi.nlm.nih.gov/34713782/) | 2021 | Coorte | Kardiologiia | Registro ACTIV de pacientes com COVID-19: analisa o efeito da terapia regular prévia para doenças cardiovasculares e outras sobre a gravidade e o desfecho da COVID-19. Não avalia o prasugrel em hipertensão pulmonar. |
| [21241206](https://pubmed.ncbi.nlm.nih.gov/21241206/) | 2011 | Coorte | Current Medical Research and Opinion | Fatores associados ao uso e à adesão ao clopidogrel em pacientes com síndrome coronariana aguda submetidos a intervenção coronária percutânea. Não avalia o prasugrel em hipertensão pulmonar. |

## Informações de Comercialização no Brasil

<!-- licenses:begin -->

| Registro | Produto | Situação |
|------|------|------|
| 104540178 | EFFIENT | Ativo |

<!-- licenses:end -->

## Considerações de Segurança

Consulte a bula para informações de segurança.

## Conclusão e Próximos Passos

**Decisão: Hold**

**Justificativa:**
A previsão para hipertensão pulmonar baseia-se apenas na pontuação do modelo (nível de evidência L5), sem ensaios clínicos e sem estudos que avaliem o prasugrel nessa doença. Além disso, o risco de sangramento do prasugrel exige cautela em qualquer novo uso.

**Para prosseguir, é necessário:**
- Dados do mecanismo de ação (MOA) detalhados e verificados em fonte oficial
- Estudos pré-clínicos ou clínicos que testem diretamente o prasugrel (ou inibidores de P2Y12) em hipertensão pulmonar
- Advertências e contraindicações da bula da ANVISA, atualmente ausentes dos dados compilados, para a triagem de segurança
- Avaliação da relação risco-benefício quanto ao sangramento na população com hipertensão pulmonar

<!-- review:begin log -->

## Registro de verificação

Abaixo, o registro de verificação desta página. A frase que dizia não haver dados sobre o mecanismo de ação foi substituída por um trecho da bula oficial ou da base de dados citada (com tradução não oficial); as previsões do modelo, os níveis de evidência e as conclusões não foram reescritos.

| Data da verificação | Item | Ação | Fonte |
|------|------|------|------|
| 2026-12-21 | Frase “não há dados sobre o mecanismo de ação” substituída por trecho da bula dos EUA | Frase sobre a falta de dados do mecanismo de ação substituída por um trecho com fonte | [DailyMed: Effient (prasugrel hydrochloride) prescribing information, Cosette Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=69ea2d58-5353-4222-b61f-cab976fa7e5e) |
| 2026-12-21 | Frase “não há dados sobre o mecanismo de ação” substituída por trecho da bula dos EUA | Frase sobre a falta de dados do mecanismo de ação substituída por um trecho com fonte | [DailyMed: Effient (prasugrel hydrochloride) prescribing information, Cosette Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=69ea2d58-5353-4222-b61f-cab976fa7e5e) |

<!-- review:end log -->

## Aviso de isenção de responsabilidade

Este conteúdo é apenas para fins de pesquisa e não constitui aconselhamento médico.
É necessária validação clínica antes de qualquer aplicação clínica.

---


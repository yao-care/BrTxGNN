---
layout: default
title: Doravirina
parent: Apenas Predição do Modelo (L5)
nav_order: 334
evidence_level: L5
indication_count: 3
drugbank_id: DB12301
monitor_inn: "Doravirine"
predicted_indications: ["feline acquired immunodeficiency syndrome", "simian immunodeficiency virus infection", "neurodevelopmental disorder with ataxic gait, absent speech, and decreased cortical white matter"]
last_modified_at: 2026-12-22
description: "Doravirina: nova indicação prevista, síndrome da imunodeficiência adquirida felina (feline acquired immunodeficiency syndrome) (nível de evidência L5). No Brasil, registros na ANVISA: 1 (ativos: 1)"
---

# Doravirina
{: .fs-9 }

Nível de evidência: **L5** | Indicações previstas: **3** 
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

## Doravirina: síndrome da imunodeficiência adquirida felina (feline acquired immunodeficiency syndrome)
{: .text-alpha }

## Resumo em Uma Frase

Doravirina é um inibidor não nucleosídico da transcriptase reversa (ITRNN) do HIV-1, comercializado no Brasil com o nome Pifeltro.
O modelo TxGNN prevê que pode ser eficaz para a **síndrome da imunodeficiência adquirida felina (feline acquired immunodeficiency syndrome)**, mas atualmente há **0 ensaios clínicos** e **0 publicações** que estudem diretamente essa doença, de modo que a previsão se baseia apenas no modelo computacional.

## Visão Geral Rápida

| Item | Conteúdo |
|------|------|
| Indicação Original | Não consta nos dados locais |
| Nova Indicação Prevista | síndrome da imunodeficiência adquirida felina (feline acquired immunodeficiency syndrome) |
| Pontuação de Previsão TxGNN | 0.9993 |
| Nível de Evidência | L5 |
| Situação no Mercado Brasileiro | Comercializado (registros ativos: 1 de 1) |
| Número de Registros | 1 (ativos: 1) |
| Decisão Recomendada | Hold |

## Por que Esta Previsão é Razoável?

Segundo as seções “Mechanism of Action” e “Microbiology” da bula aprovada pela FDA dos EUA (Prescribing Information) para Doravirina (tradução não oficial): “A doravirina é um medicamento antirretroviral. […] A doravirina é um inibidor não nucleosídeo da transcriptase reversa do HIV-1, do tipo piridinona, e inibe a replicação do HIV-1 por inibição não competitiva da transcriptase reversa (RT) do HIV-1. A concentração inibitória a 50% (IC 50 ) da doravirina para a polimerização de DNA dependente de RNA da RT do HIV-1 recombinante de tipo selvagem em um ensaio bioquímico foi de 12.2±2.0 nM (n=3).” Texto original em inglês: "Doravirine is an antiretroviral drug. […] Doravirine is a pyridinone non-nucleoside reverse transcriptase inhibitor of HIV-1 and inhibits HIV-1 replication by non-competitive inhibition of HIV-1 reverse transcriptase (RT). The inhibitory concentration at 50% (IC 50 ) of doravirine for RNA-dependent DNA polymerization of recombinant wild-type HIV-1 RT in a biochemical assay was 12.2±2.0 nM (n=3)." ([DailyMed: Pifeltro (doravirine) prescribing information, A-S Medication Solutions](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=ff06e5cc-f47a-4779-816b-0e5b13e88a25), versão de 2026-07-09; acessado em 2026-12-21). Segundo o conhecimento geral sobre o fármaco, a doravirina é um ITRNN que se liga de forma alostérica à transcriptase reversa do HIV-1 e bloqueia a síntese do DNA viral.

O vírus da imunodeficiência felina (FIV) é um lentivírus aparentado ao HIV, e por isso a previsão do modelo, baseada na biologia compartilhada da transcriptase reversa, é plausível em tese. No entanto, os ITRNN costumam ter pouca atividade contra lentivírus que não sejam o HIV-1, pois o bolso de ligação do fármaco difere entre o HIV-1, o HIV-2 e o FIV. A atividade da doravirina contra a transcriptase reversa do FIV não foi demonstrada nos dados compilados.

A pontuação alta (0,9993) é apenas uma previsão computacional e não substitui evidência experimental ou clínica.

## Evidências de Ensaios Clínicos

Atualmente não há ensaios clínicos relacionados registrados.

## Evidências da Literatura

Atualmente não há literatura relacionada diretamente a esta indicação.

## Informações de Comercialização no Brasil

<!-- licenses:begin -->

| Registro | Produto | Empresa detentora | Situação |
|------|------|------|------|
| 101710237 | PIFELTRO | MERCK SHARP & DOHME FARMACEUTICA LTDA. | Ativo |

<!-- licenses:end -->

## Considerações de Segurança

Consulte a bula para informações de segurança.

## Conclusão e Próximos Passos

**Decisão: Hold**

**Justificativa:**
A previsão está no nível L5: não há ensaios clínicos nem publicações sobre a doravirina nesta doença, e os ITRNN têm atividade limitada fora do HIV-1. Além disso, trata-se de uma doença veterinária, o que exige uma abordagem própria.

**Para prosseguir, é necessário:**
- Dados do mecanismo de ação (por exemplo, consulta ao DrugBank)
- Ensaios in vitro de atividade da doravirina contra a transcriptase reversa e a replicação do FIV
- Dados de segurança da bula aprovada pela ANVISA
- Avaliação da relevância do uso veterinário e de sua via regulatória específica

<!-- review:begin log -->

## Registro de verificação

Abaixo, o registro de verificação desta página. A frase que dizia não haver dados sobre o mecanismo de ação foi substituída por um trecho da bula oficial ou da base de dados citada (com tradução não oficial); as previsões do modelo, os níveis de evidência e as conclusões não foram reescritos.

| Data da verificação | Item | Ação | Fonte |
|------|------|------|------|
| 2026-12-21 | Frase “não há dados sobre o mecanismo de ação” substituída por trecho da bula dos EUA | Frase sobre a falta de dados do mecanismo de ação substituída por um trecho com fonte | [DailyMed: Pifeltro (doravirine) prescribing information, A-S Medication Solutions](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=ff06e5cc-f47a-4779-816b-0e5b13e88a25) |

<!-- review:end log -->

## Aviso de isenção de responsabilidade

Este conteúdo é apenas para fins de pesquisa e não constitui aconselhamento médico.
É necessária validação clínica antes de qualquer aplicação clínica.

---


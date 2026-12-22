---
layout: default
title: Vancomycin Hydrochloride
parent: Apenas Predição do Modelo (L5)
nav_order: 976
evidence_level: L5
indication_count: 10
drugbank_id: DB00512
monitor_inn: "Vancomycin"
predicted_indications: ["diffuse scleroderma", "paratyphoid fever", "salmonellosis", "congenital analbuminemia", "polyclonal hyperviscosity syndrome", "hyperamylasemia", "typhoid fever", "blood group incompatibility", "streptococcal pneumonia", "premalignant hematological system disease"]
last_modified_at: 2026-12-22
description: "Vancomycin Hydrochloride: nova indicação prevista, Esclerodermia difusa (diffuse scleroderma) (nível de evidência L5). Indicação original: ANTIBIOTICOS SISTEMICOS SIMPLES"
---

# Vancomycin Hydrochloride
{: .fs-9 }

Nível de evidência: **L5** | Indicações previstas: **10** 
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

## Vancomycin Hydrochloride: Esclerodermia difusa (diffuse scleroderma)
{: .text-alpha }

## Resumo em Uma Frase

A vancomicina é um antibiótico glicopeptídeo de uso sistêmico, registrado no Brasil na categoria de antibióticos sistêmicos simples.
O modelo TxGNN prevê que ela poderia ser eficaz para **Esclerodermia difusa (diffuse scleroderma)**, mas há **0 ensaios clínicos** e apenas **1 publicação** associada, um relato de caso sobre eritrodermia com sepse que não trata de esclerodermia. A previsão não tem respaldo em evidências reais.

## Visão Geral Rápida

| Item | Conteúdo |
|------|------|
| Indicação Original | ANTIBIOTICOS SISTEMICOS SIMPLES |
| Nova Indicação Prevista | Esclerodermia difusa (diffuse scleroderma) |
| Pontuação de Previsão TxGNN | 0.9992 |
| Nível de Evidência | L5 |
| Situação no Mercado Brasileiro | Comercializado (registros ativos: 10 de 12) |
| Número de Registros | 12 (ativos: 10) |
| Decisão Recomendada | Hold |

## Por que Esta Previsão é Razoável?

Segundo as seções “Mechanism of Action” e “Microbiology” da bula aprovada pela FDA dos EUA (Prescribing Information) para Vancomycin Hydrochloride (tradução não oficial): “A vancomicina é um fármaco antibacteriano. […] A ação bactericida da vancomicina resulta principalmente da inibição da biossíntese da parede celular. Além disso, a vancomicina altera a permeabilidade da membrana celular bacteriana e a síntese de RNA.” Texto original em inglês: "Vancomycin is an antibacterial drug. […] The bactericidal action of vancomycin results primarily from inhibition of cell-wall biosynthesis. In addition, vancomycin alters bacterial-cell-membrane permeability and RNA synthesis." ([DailyMed: Tyzavan (vancomycin) prescribing information, Hikma Pharmaceuticals USA Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=72e9c5e2-07cc-4a8b-ba64-b2e7619ea560), versão de 2026-08-19; acessado em 2026-12-21). Segundo informações farmacológicas conhecidas, a vancomicina é um antibiótico glicopeptídeo que inibe a síntese da parede celular de bactérias Gram-positivas.

A esclerodermia difusa é uma doença autoimune e fibrosante, sem causa infecciosa conhecida. Não há ligação mecanística plausível entre a ação antibacteriana da vancomicina e a patologia da doença. A pontuação alta do TxGNN (0,9992) provavelmente é um artefato do modelo e não reflete benefício terapêutico esperado.

O único artigo associado é um relato de caso de eritrodermia (dermatite esfoliativa) com sepse e eosinofilia, que não aborda esclerodermia. Portanto, esta previsão deve ser tratada com grande cautela.

## Evidências de Ensaios Clínicos

Atualmente não há ensaios clínicos relacionados registrados.

## Evidências da Literatura

| PMID | Ano | Tipo | Periódico | Principais Achados |
|------|-----|------|------|---------|
| [31541072](https://pubmed.ncbi.nlm.nih.gov/31541072/) | 2019 | Relato de caso | The American Journal of Case Reports | Homem de 56 anos com erupção esfoliativa difusa, sepse e eosinofilia, avaliado como possível eritrodermia. Não trata de esclerodermia nem avalia a vancomicina para ela. |

## Informações de Comercialização no Brasil

<!-- licenses:begin -->

| Registro | Produto | Situação |
|------|------|------|
| 102980511 | VANK | Ativo |
| 103700461 | CLORIDRATO DE VANCOMICINA | Ativo |
| 104970242 | VANCOTRAT | Ativo |
| 110110010 | NOVAMICIN | Ativo |
| 110110023 | CLORIDRATO DE VANCOMICINA | Ativo |
| 116370092 | CLORIDRATO DE VANCOMICINA | Ativo |
| 116370114 | VANCOSON | Ativo |
| 116370183 | HICOVAN | Ativo |
| 155620005 | VANCOCINA CP | Ativo |
| 155620041 | CLORIDRATO DE VANCOMICINA | Ativo |
| 100410188 | NOVAMICIN | Cancelado |
| 100410202 | CLORIDRATO DE VANCOMICINA | Cancelado |

<!-- licenses:end -->

Há 12 registros no total, dos quais 10 estão válidos e 2 cancelados; a tabela lista apenas os 5 principais.

## Considerações de Segurança

Consulte a bula para informações de segurança.

## Conclusão e Próximos Passos

**Decisão: Hold**

**Justificativa:**
Não há ensaios clínicos nem literatura que estudem a vancomicina na esclerodermia difusa, e não existe mecanismo plausível que sustente a previsão. A pontuação elevada do modelo não é suficiente para justificar avanço.

**Para prosseguir, é necessário:**
- Dados do mecanismo de ação e uma hipótese biológica que relacione a vancomicina à fisiopatologia autoimune e fibrótica da esclerodermia
- Evidências pré-clínicas ou clínicas que estudem diretamente esta doença
- Informações de segurança extraídas da bula aprovada pela ANVISA (advertências e contraindicações)

<!-- review:begin log -->

## Registro de verificação

Abaixo, o registro de verificação desta página. A frase que dizia não haver dados sobre o mecanismo de ação foi substituída por um trecho da bula oficial ou da base de dados citada (com tradução não oficial); as previsões do modelo, os níveis de evidência e as conclusões não foram reescritos.

| Data da verificação | Item | Ação | Fonte |
|------|------|------|------|
| 2026-12-21 | Frase “não há dados sobre o mecanismo de ação” substituída por trecho da bula dos EUA | Frase sobre a falta de dados do mecanismo de ação substituída por um trecho com fonte | [DailyMed: Tyzavan (vancomycin) prescribing information, Hikma Pharmaceuticals USA Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=72e9c5e2-07cc-4a8b-ba64-b2e7619ea560) |
| 2026-12-21 | Frase “não há dados sobre o mecanismo de ação” substituída por trecho da bula dos EUA | Frase sobre a falta de dados do mecanismo de ação substituída por um trecho com fonte | [DailyMed: Tyzavan (vancomycin) prescribing information, Hikma Pharmaceuticals USA Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=72e9c5e2-07cc-4a8b-ba64-b2e7619ea560) |

<!-- review:end log -->

## Aviso de isenção de responsabilidade

Este conteúdo é apenas para fins de pesquisa e não constitui aconselhamento médico.
É necessária validação clínica antes de qualquer aplicação clínica.

---


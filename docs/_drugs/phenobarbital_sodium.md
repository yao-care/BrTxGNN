---
layout: default
title: Phenobarbital Sodium
parent: Apenas Predição do Modelo (L5)
nav_order: 738
evidence_level: L5
indication_count: 3
drugbank_id: DB01174
monitor_inn: "Phenobarbital"
predicted_indications: ["trigeminal nerve neoplasm", "trigeminal neuralgia", "beta-ketothiolase deficiency"]
last_modified_at: 2026-12-22
description: "Phenobarbital Sodium: nova indicação prevista, Neoplasia do nervo trigêmeo (trigeminal nerve neoplasm) (nível de evidência L5). Indicação original: ANTICONVULSIVANTES"
---

# Phenobarbital Sodium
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

## Phenobarbital Sodium: Neoplasia do nervo trigêmeo (trigeminal nerve neoplasm)
{: .text-alpha }

## Resumo em Uma Frase

O fenobarbital sódico é um medicamento anticonvulsivante, com registros ativos no Brasil.
O modelo TxGNN prevê que ele possa ser eficaz para **Neoplasia do nervo trigêmeo (trigeminal nerve neoplasm)**, mas não há **nenhum ensaio clínico** e há apenas **1 publicação** recuperada, que trata de outra condição (síndrome de Sturge-Weber) e não oferece evidência direta para esta previsão.

## Visão Geral Rápida

| Item | Conteúdo |
|------|------|
| Indicação Original | ANTICONVULSIVANTES |
| Nova Indicação Prevista | Neoplasia do nervo trigêmeo (trigeminal nerve neoplasm) |
| Pontuação de Previsão TxGNN | 0.9996 |
| Nível de Evidência | L5 |
| Situação no Mercado Brasileiro | Comercializado (registros ativos: 8 de 9) |
| Número de Registros | 9 (ativos: 8) |
| Decisão Recomendada | Hold |

## Por que Esta Previsão é Razoável?

Segundo a seção “Clinical Pharmacology” da bula aprovada pela FDA dos EUA (Prescribing Information) para Phenobarbital Sodium (tradução não oficial): “O mecanismo de ação preciso do fenobarbital no tratamento de convulsões neonatais não é totalmente compreendido, mas acredita-se que envolva a potencialização da inibição sináptica por meio de uma ação sobre o receptor GABA A.” Texto original em inglês: "The precise mechanism of action for phenobarbital for the treatment of neonatal seizures is not fully understood, but it is thought to involve potentiation of synaptic inhibition through an action on the GABA A receptor." ([DailyMed: Sezaby (phenobarbital sodium) prescribing information, Sun Pharmaceutical Industries, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=8c7d0402-4977-4c25-bc4b-11db91339e9a), versão de 2026-10-23; acessado em 2026-12-21). Pelo conhecimento farmacológico geral, o fenobarbital potencializa a inibição mediada pelo receptor GABA-A e reduz a excitabilidade neuronal. Isso explica o uso em convulsões, mas não implica atividade antitumoral.

Não há vínculo mecanístico crível entre o fenobarbital e o tratamento de uma neoplasia do nervo trigêmeo. No máximo, o fármaco poderia oferecer controle sintomático de crises convulsivas ou de sintomas neuropáticos, sem ação sobre o tumor. A pontuação elevada (0,9996) é apenas uma previsão do modelo, sem respaldo em dados clínicos.

A única publicação recuperada descreve 14 casos de síndrome de Sturge-Weber, um distúrbio neurocutâneo vascular em que anticonvulsivantes são usados para crises. Não se trata de neoplasia do nervo trigêmeo e não fornece evidência de tratamento tumoral. Por isso, a previsão deve ser considerada apenas um sinal gerador de hipóteses.

## Evidências de Ensaios Clínicos

Atualmente não há ensaios clínicos relacionados registrados.

## Evidências da Literatura

| PMID | Ano | Tipo | Periódico | Principais Achados |
|------|-----|------|------|---------|
| [9157801](https://pubmed.ncbi.nlm.nih.gov/9157801/) | 1997 | Série de casos | Anales Españoles de Pediatría | Revisão de 14 casos de síndrome de Sturge-Weber ao longo de 25 anos, avaliando características clínicas, evolução e resposta terapêutica. Não aborda neoplasia do nervo trigêmeo. |

## Informações de Comercialização no Brasil

<!-- licenses:begin -->

| Registro | Produto | Situação |
|------|------|------|
| 100630282 | FENOBARBITAL | Ativo |
| 102980016 | FENOCRIS | Ativo |
| 103700322 | CARBITAL | Ativo |
| 103700640 | FENOBARBITAL | Ativo |
| 104400238 | GARDENAL | Ativo |
| 104970285 | FENOBARBITAL | Ativo |
| 104971330 | FENOBARBITAL | Ativo |
| 110390037 | FURP-FENOBARBITAL | Ativo |
| 141070658 | GARDENAL | Cancelado |

<!-- licenses:end -->

Há 9 registros no total, e esta tabela mostra apenas os 5 principais.

## Conclusão e Próximos Passos

**Decisão: Hold**

**Justificativa:**
- Não há ensaios clínicos nem estudos que avaliem diretamente o fenobarbital em neoplasia do nervo trigêmeo, e não existe vínculo mecanístico plausível. A previsão se baseia apenas no modelo (nível L5).

**Para prosseguir, é necessário:**
- Dados de mecanismo de ação confirmados em fonte de referência farmacológica
- Estudos pré-clínicos que demonstrem qualquer atividade antitumoral relevante
- Obtenção e análise da bula (advertências e contraindicações), ainda não disponíveis nos dados compilados
- Revisão especializada em neuro-oncologia para avaliar se a previsão tem qualquer plausibilidade biológica

<!-- review:begin log -->

## Registro de verificação

Abaixo, o registro de verificação desta página. A frase que dizia não haver dados sobre o mecanismo de ação foi substituída por um trecho da bula oficial ou da base de dados citada (com tradução não oficial); as previsões do modelo, os níveis de evidência e as conclusões não foram reescritos.

| Data da verificação | Item | Ação | Fonte |
|------|------|------|------|
| 2026-12-21 | Frase “não há dados sobre o mecanismo de ação” substituída por trecho da bula dos EUA | Frase sobre a falta de dados do mecanismo de ação substituída por um trecho com fonte | [DailyMed: Sezaby (phenobarbital sodium) prescribing information, Sun Pharmaceutical Industries, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=8c7d0402-4977-4c25-bc4b-11db91339e9a) |
| 2026-12-21 | Frase “não há dados sobre o mecanismo de ação” substituída por trecho da bula dos EUA | Frase sobre a falta de dados do mecanismo de ação substituída por um trecho com fonte | [DailyMed: Sezaby (phenobarbital sodium) prescribing information, Sun Pharmaceutical Industries, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=8c7d0402-4977-4c25-bc4b-11db91339e9a) |

<!-- review:end log -->

## Aviso de isenção de responsabilidade

Este conteúdo é apenas para fins de pesquisa e não constitui aconselhamento médico.
É necessária validação clínica antes de qualquer aplicação clínica.

---


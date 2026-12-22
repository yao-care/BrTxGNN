---
layout: default
title: Phenytoin Sodium
parent: Apenas Predição do Modelo (L5)
nav_order: 745
evidence_level: L5
indication_count: 3
drugbank_id: DB00252
monitor_inn: "Phenytoin"
predicted_indications: ["trigeminal nerve neoplasm", "trigeminal neuralgia", "beta-ketothiolase deficiency"]
last_modified_at: 2026-12-22
description: "Phenytoin Sodium: nova indicação prevista, neoplasia do nervo trigêmeo (trigeminal nerve neoplasm) (nível de evidência L5). Indicação original: ANTICONVULSIVANTES"
---

# Phenytoin Sodium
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

## Phenytoin Sodium: neoplasia do nervo trigêmeo (trigeminal nerve neoplasm)
{: .text-alpha }

## Resumo em Uma Frase

A fenitoína sódica é um medicamento anticonvulsivante, registrado e comercializado no Brasil.
O modelo TxGNN prevê que pode ser eficaz para **neoplasia do nervo trigêmeo (trigeminal nerve neoplasm)**, mas **não há ensaios clínicos** e **nenhuma publicação** que estude diretamente essa doença; a previsão se apoia apenas na pontuação do modelo.

## Visão Geral Rápida

| Item | Conteúdo |
|------|------|
| Indicação Original | ANTICONVULSIVANTES |
| Nova Indicação Prevista | neoplasia do nervo trigêmeo (trigeminal nerve neoplasm) |
| Pontuação de Previsão TxGNN | 0.9999 |
| Nível de Evidência | L5 |
| Situação no Mercado Brasileiro | Comercializado (registros ativos: 12 de 12) |
| Número de Registros | 12 (ativos: 12) |
| Decisão Recomendada | Hold |

## Por que Esta Previsão é Razoável?

Segundo a seção “Mechanism of Action” da bula aprovada pela FDA dos EUA (Prescribing Information) para Phenytoin Sodium (tradução não oficial): “O mecanismo preciso pelo qual a fenitoína exerce seu efeito terapêutico não foi estabelecido, mas acredita-se que envolva o bloqueio dependente de voltagem dos canais de sódio da membrana, resultando em uma redução das descargas neuronais sustentadas de alta frequência.” Texto original em inglês: "The precise mechanism by which phenytoin exerts its therapeutic effect has not been established but is thought to involve the voltage-dependent blockade of membrane sodium channels resulting in a reduction in sustained high-frequency neuronal discharges." ([DailyMed: Extended Phenytoin Sodium (phenytoin sodium) prescribing information, Coupler LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=618272bb-eda8-8f65-e063-6394a90a9beb), versão de 2026-11-30; acessado em 2026-12-21). Segundo informações conhecidas, a fenitoína bloqueia canais de sódio dependentes de voltagem e reduz a hiperexcitabilidade neuronal, o que pode aliviar sintomas de dor neuropática.

A pontuação elevada parece refletir a proximidade do fármaco, na rede de relações do modelo, com a neuralgia do trigêmeo e com anotações relacionadas a nervos. Isso, porém, é apenas controle de sintomas e não sugere atividade antitumoral. Não há evidência que ligue a fenitoína ao tratamento de uma neoplasia do nervo trigêmeo.

Portanto, a plausibilidade mecanística para esta indicação é fraca. A previsão deve ser tratada como um sinal computacional que exige validação independente, e não como hipótese terapêutica respaldada.

## Evidências de Ensaios Clínicos

Atualmente não há ensaios clínicos relacionados registrados.

## Evidências da Literatura

Nenhuma das publicações compiladas estuda diretamente a neoplasia do nervo trigêmeo. As duas encontradas tratam de condições relacionadas e são citadas apenas como contexto:

| PMID | Ano | Tipo | Periódico | Principais Achados |
|------|-----|------|------|---------|
| [17997704](https://pubmed.ncbi.nlm.nih.gov/17997704/) | 2007 | Revisão | Expert Review of Neurotherapeutics | Revisão dos tratamentos clínicos e cirúrgicos da neuralgia do trigêmeo, cuja causa mais provável é a compressão vascular da raiz do nervo; não aborda tumor |
| [9157801](https://pubmed.ncbi.nlm.nih.gov/9157801/) | 1997 | Série de casos | Anales Españoles de Pediatría | Experiência com 14 casos de síndrome de Sturge-Weber, avaliando características clínicas, evolução e resposta terapêutica |

## Informações de Comercialização no Brasil

<!-- licenses:begin -->

| Registro | Produto | Situação |
|------|------|------|
| 102980015 | FENITAL | Ativo |
| 102980446 | FENITOINA SODICA | Ativo |
| 102980453 | FENITAL ORAL | Ativo |
| 103700473 | FENITOÍNA | Ativo |
| 103700507 | FENITOÍNA SÓDICA | Ativo |
| 107150095 | DANTALIN | Ativo |
| 107150171 | FENITOÍNA | Ativo |
| 110390036 | FURP - FENITOINA | Ativo |
| 112090023 | FUNED - FENITOÍNA | Ativo |
| 113430171 | FENITOÍNA SÓDICA | Ativo |
| 113430193 | FENITOÍNA | Ativo |
| 178170938 | HIDANTAL | Ativo |

<!-- licenses:end -->

## Considerações de Segurança

Consulte a bula para informações de segurança.

## Conclusão e Próximos Passos

**Decisão: Hold**

**Justificativa:**
Não há ensaios clínicos nem literatura que estudem diretamente a neoplasia do nervo trigêmeo, e não existe mecanismo plausível que sustente atividade antitumoral da fenitoína. A pontuação alta do modelo, isolada, não é suficiente para avançar.

**Para prosseguir, é necessário:**
- Dados do mecanismo de ação do fármaco, obtidos em fonte confiável como o DrugBank
- Bula completa da ANVISA, com advertências e contraindicações, para a triagem de segurança
- Estudos pré-clínicos ou clínicos que avaliem diretamente a fenitoína nessa neoplasia, caso haja justificativa biológica

<!-- review:begin log -->

## Registro de verificação

Abaixo, o registro de verificação desta página. A frase que dizia não haver dados sobre o mecanismo de ação foi substituída por um trecho da bula oficial ou da base de dados citada (com tradução não oficial); as previsões do modelo, os níveis de evidência e as conclusões não foram reescritos.

| Data da verificação | Item | Ação | Fonte |
|------|------|------|------|
| 2026-12-21 | Frase “não há dados sobre o mecanismo de ação” substituída por trecho da bula dos EUA | Frase sobre a falta de dados do mecanismo de ação substituída por um trecho com fonte | [DailyMed: Extended Phenytoin Sodium (phenytoin sodium) prescribing information, Coupler LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=618272bb-eda8-8f65-e063-6394a90a9beb) |
| 2026-12-21 | Frase “não há dados sobre o mecanismo de ação” substituída por trecho da bula dos EUA | Frase sobre a falta de dados do mecanismo de ação substituída por um trecho com fonte | [DailyMed: Extended Phenytoin Sodium (phenytoin sodium) prescribing information, Coupler LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=618272bb-eda8-8f65-e063-6394a90a9beb) |

<!-- review:end log -->

## Aviso de isenção de responsabilidade

Este conteúdo é apenas para fins de pesquisa e não constitui aconselhamento médico.
É necessária validação clínica antes de qualquer aplicação clínica.

---


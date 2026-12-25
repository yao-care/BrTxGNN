---
layout: default
title: Vareniclina Tartrate
parent: Apenas Predição do Modelo (L5)
nav_order: 978
evidence_level: L5
indication_count: 10
drugbank_id: DB01273
monitor_inn: "Varenicline"
predicted_indications: ["migraine disorder", "migraine with brainstem aura", "congenital hypotrichosis milia", "hypotrichosis simplex of the scalp", "diffuse alopecia areata", "alopecia", "open-angle glaucoma", "primary hereditary glaucoma", "headache disorder", "pulmonary hypertension"]
last_modified_at: 2026-12-22
description: "Vareniclina Tartrate: nova indicação prevista, Transtorno de enxaqueca (migraine disorder) (nível de evidência L5). Indicação original: ANTITABAGICO"
---

# Vareniclina Tartrate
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

## Vareniclina Tartrate: Transtorno de enxaqueca (migraine disorder)
{: .text-alpha }

## Resumo em Uma Frase

Vareniclina tartarato é um medicamento antitabagismo. O modelo TxGNN prevê que pode ser eficaz para **Transtorno de enxaqueca (migraine disorder)**, mas até o momento **não há ensaios clínicos** e apenas **1 publicação** (um relato de caso sobre parada cardíaca, que trata de segurança e não de eficácia) foi recuperada para esta direção. A previsão é, portanto, apenas computacional.

## Visão Geral Rápida

| Item | Conteúdo |
|------|------|
| Indicação Original | ANTITABAGICO |
| Nova Indicação Prevista | Transtorno de enxaqueca (migraine disorder) |
| Pontuação de Previsão TxGNN | 0.9992 |
| Nível de Evidência | L5 |
| Situação no Mercado Brasileiro | Comercializado (registros ativos: 1 de 1) |
| Número de Registros | 1 (ativos: 1) |
| Decisão Recomendada | Hold |

## Por que Esta Previsão é Razoável?

Segundo a seção “Mechanism of Action” da bula aprovada pela FDA dos EUA (Prescribing Information) para Vareniclina Tartrate (tradução não oficial): “A vareniclina liga-se com alta afinidade e seletividade aos receptores nicotínicos neuronais de acetilcolina α4β2. Acredita-se que a eficácia de CHANTIX na cessação do tabagismo seja o resultado da atividade da vareniclina no subtipo α4β2 do receptor nicotínico, onde sua ligação produz atividade agonista, ao mesmo tempo em que impede a ligação da nicotina a esses receptores.” Texto original em inglês: "Varenicline binds with high affinity and selectivity at α4β2 neuronal nicotinic acetylcholine receptors. The efficacy of CHANTIX in smoking cessation is believed to be the result of varenicline's activity at α4β2 sub-type of the nicotinic receptor where its binding produces agonist activity, while simultaneously preventing nicotine binding to these receptors." ([DailyMed: Chantix (varenicline tartrate) prescribing information, Pfizer Laboratories Div Pfizer Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=f0ff4f27-5185-4881-a749-c6b7a0ca5696), versão de 2026-01-23; acessado em 2026-12-21). Segundo informações conhecidas da literatura, a vareniclina é um agonista parcial dos receptores nicotínicos de acetilcolina α4β2, o que reduz a fissura e os sintomas de abstinência no tratamento do tabagismo.

A ligação com a enxaqueca é especulativa: a sinalização nicotínica foi relacionada de forma frouxa às vias trigeminovasculares e à excitabilidade cortical. A pontuação do modelo é muito alta, mas não é sustentada por dados clínicos.

Há ainda um sinal contrário: cefaleia e náusea são eventos adversos conhecidos da vareniclina, o que argumenta contra um benefício. A única publicação recuperada para enxaqueca é um relato de caso de parada cardíaca, que é um sinal de segurança e não evidência de eficácia. Nenhum estudo avalia diretamente a vareniclina no tratamento da enxaqueca.

## Evidências de Ensaios Clínicos

Atualmente não há ensaios clínicos relacionados registrados.

## Evidências da Literatura

| PMID | Ano | Tipo | Periódico | Principais Achados |
|------|-----|------|------|---------|
| [19585710](https://pubmed.ncbi.nlm.nih.gov/19585710/) | 2009 | Relato de caso | Therapie | Relato de parada cardíaca associada à vareniclina (sem resumo disponível). Trata-se de sinal de segurança, não de evidência de eficácia em enxaqueca. |

## Informações de Comercialização no Brasil

<!-- licenses:begin -->

| Registro | Produto | Situação |
|------|------|------|
| 121100463 | CHAMPIX | Ativo |

<!-- licenses:end -->

<!-- review:begin br-lf-20261225-vareniclina_tartrate-1 -->

## Resumo dos fatos dos registros no Brasil

Esta tabela é gerada pelo programa a partir dos dados abertos de medicamentos da ANVISA usados neste relatório. Os dados de Vareniclina Tartrate têm 1 registros: 1 vigentes e 0 cancelados. Os números da tabela contam apenas os registros vigentes, e o texto da coluna de itens é transcrito da ANVISA, sem tradução.

| Categoria | Item (como consta na ANVISA) | Registros vigentes |
|------|------|------|
| Classe terapêutica | ANTITABAGICO | 1 |

Fonte: dados abertos de medicamentos da ANVISA, conforme os dados usados neste relatório; contagem sobre os 1 registros vigentes. O programa recalcula esta tabela sempre que os dados de registro mudam. Consultado em 2026-12-25.

<!-- review:end br-lf-20261225-vareniclina_tartrate-1 -->

## Considerações de Segurança

Consulte a bula para informações de segurança.

## Conclusão e Próximos Passos

**Decisão: Hold**

**Justificativa:**
A previsão para enxaqueca tem pontuação alta no modelo, mas nenhum ensaio clínico e nenhum estudo que avalie a eficácia da vareniclina nessa condição. Além disso, a cefaleia é um efeito adverso conhecido do fármaco, e o nível de evidência é L5.

**Para prosseguir, é necessário:**
- Dados do mecanismo de ação e uma hipótese biológica consistente para a enxaqueca
- Estudos pré-clínicos que avaliem a vareniclina em modelos de enxaqueca
- Advertências e contraindicações da bula aprovada pela ANVISA, para a triagem de segurança
- Avaliação do sinal de cefaleia e dos eventos cardiovasculares antes de qualquer ensaio clínico

<!-- review:begin log -->

## Registro de verificação

Abaixo está o registro de verificação desta página: afirmações conferidas com os dados oficiais de registro (dados abertos de medicamentos da ANVISA). As correções se limitam a fatos básicos; as previsões do modelo, os níveis de evidência e as conclusões não foram reescritos. A frase que dizia não haver dados sobre o mecanismo de ação foi substituída por um trecho da bula oficial ou da base de dados citada (com tradução não oficial).

| Data da verificação | Item | Ação | Fonte |
|------|------|------|------|
| 2026-12-21 | Frase “não há dados sobre o mecanismo de ação” substituída por trecho da bula dos EUA | Frase sobre a falta de dados do mecanismo de ação substituída por um trecho com fonte | [DailyMed: Chantix (varenicline tartrate) prescribing information, Pfizer Laboratories Div Pfizer Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=f0ff4f27-5185-4881-a749-c6b7a0ca5696) |
| 2026-12-25 | Resumo dos fatos dos registros da ANVISA no Brasil (contagem sobre 1 registros vigentes) | Seção com fontes acrescentada | [ANVISA — dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |

<!-- review:end log -->

## Aviso de isenção de responsabilidade

Este conteúdo é apenas para fins de pesquisa e não constitui aconselhamento médico.
É necessária validação clínica antes de qualquer aplicação clínica.

---


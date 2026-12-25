---
layout: default
title: Enoxaparin Sodium
parent: Apenas Predição do Modelo (L5)
nav_order: 360
evidence_level: L5
indication_count: 1
drugbank_id: DB01225
monitor_inn: "Enoxaparin"
predicted_indications: ["thrombophilia due to protein C deficiency, autosomal recessive"]
last_modified_at: 2026-12-22
description: "Enoxaparin Sodium: nova indicação prevista, Trombofilia por deficiência de proteína C, autossômica recessiva (thrombophilia due to protein C deficiency, autosomal recessive) (nível de evidência L5)."
---

# Enoxaparin Sodium
{: .fs-9 }

Nível de evidência: **L5** | Indicações previstas: **1** 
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

## Enoxaparin Sodium: Trombofilia por deficiência de proteína C, autossômica recessiva (thrombophilia due to protein C deficiency, autosomal recessive)
{: .text-alpha }

## Resumo em Uma Frase

A enoxaparina sódica é uma heparina de baixo peso molecular com ação antitrombótica, comercializada no Brasil.
O modelo TxGNN prevê que pode ser útil para **trombofilia por deficiência de proteína C, autossômica recessiva (thrombophilia due to protein C deficiency, autosomal recessive)**.
Atualmente **não há ensaios clínicos nem publicações** nos dados compilados que apoiem esta direção; trata-se de uma previsão exclusivamente do modelo.

## Visão Geral Rápida

| Item | Conteúdo |
|------|------|
| Indicação Original | ANTITROMBOTICO; ANTICOAGULANTES |
| Nova Indicação Prevista | Trombofilia por deficiência de proteína C, autossômica recessiva (thrombophilia due to protein C deficiency, autosomal recessive) |
| Pontuação de Previsão TxGNN | 0.9958 |
| Nível de Evidência | L5 |
| Situação no Mercado Brasileiro | Comercializado (registros ativos: 12 de 12) |
| Número de Registros | 12 (ativos: 12) |
| Decisão Recomendada | Hold |

## Por que Esta Previsão é Razoável?

Segundo a seção “Mechanism of Action” da bula aprovada pela FDA dos EUA (Prescribing Information) para Enoxaparin Sodium (tradução não oficial): “A enoxaparina é uma heparina de baixo peso molecular que possui propriedades antitrombóticas.” Texto original em inglês: "Enoxaparin is a low molecular weight heparin which has antithrombotic properties." ([DailyMed: Lovenox (enoxaparin sodium) prescribing information, Sanofi-Aventis U.S. LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=5017a927-2a24-4f27-89f9-27c805bf7d59), versão de 2026-05-28; acessado em 2026-12-21). Pelo conhecimento farmacológico geral, a enoxaparina potencializa a antitrombina III e inibe principalmente o fator Xa, com inibição mais fraca da trombina. Isso reduz a geração de trombina.

Na deficiência de proteína C, a via anticoagulante da proteína C (que inativa os fatores Va e VIIIa) fica comprometida, o que gera um estado pró-trombótico. Do ponto de vista mecanístico, faz sentido usar um anticoagulante para reduzir a geração de trombina. Um ponto de atenção relevante é o risco de necrose cutânea induzida por varfarina quando antagonistas da vitamina K são iniciados sem cobertura parenteral, situação em que uma estratégia baseada em heparina é pertinente.

Essa lógica é indireta: baseia-se em plausibilidade mecanística e farmacologia geral de anticoagulantes, e não em estudos que avaliem diretamente a enoxaparina nesta doença. A reposição com concentrado de proteína C é a abordagem específica da doença, e a enoxaparina seria adjuvante ou alternativa. Dose e monitoramento na doença homozigótica ou neonatal grave (púrpura fulminante) não podem ser inferidos dos dados disponíveis.

## Informações de Comercialização no Brasil

<!-- licenses:begin -->

| Registro | Produto | Situação |
|------|------|------|
| 100431016 | VERSA | Ativo |
| 102980373 | ENDOCRIS | Ativo |
| 102980508 | HEPARINOX | Ativo |
| 105730764 | VOLARE | Ativo |
| 116370071 | ENOXALOW | Ativo |
| 116370175 | NOXX | Ativo |
| 133480003 | GHEMAXAN | Ativo |
| 155840671 | HYBLUT | Ativo |
| 174650020 | ENOKSA | Ativo |
| 183260336 | CLEXANE | Ativo |
| 188300021 | CUTENOX | Ativo |
| 188300076 | HEPTRIS | Ativo |

<!-- licenses:end -->

<!-- review:begin br-lf-20261225-enoxaparin_sodium-1 -->

## Resumo dos fatos dos registros no Brasil

Esta tabela é gerada pelo programa a partir dos dados abertos de medicamentos da ANVISA usados neste relatório. Os dados de Enoxaparin Sodium têm 12 registros: 12 vigentes e 0 cancelados. Os números da tabela contam apenas os registros vigentes, e o texto da coluna de itens é transcrito da ANVISA, sem tradução.

| Categoria | Item (como consta na ANVISA) | Registros vigentes |
|------|------|------|
| Classe terapêutica | ANTITROMBOTICO | 9 |
| Classe terapêutica | ANTICOAGULANTES | 1 |

Fonte: dados abertos de medicamentos da ANVISA, conforme os dados usados neste relatório; contagem sobre os 12 registros vigentes. O programa recalcula esta tabela sempre que os dados de registro mudam. Consultado em 2026-12-25.

<!-- review:end br-lf-20261225-enoxaparin_sodium-1 -->

## Conclusão e Próximos Passos

**Decisão: Hold**

**Justificativa:**
A previsão tem pontuação alta no modelo, mas não há nenhum ensaio clínico ou publicação nos dados compilados que estude diretamente esta doença, o que a mantém no nível L5. Além disso, faltam informações de segurança e de mecanismo de ação.

**Para prosseguir, é necessário:**
- Revisão sistemática da literatura sobre heparinas de baixo peso molecular na deficiência congênita de proteína C
- Obtenção e análise da bula na ANVISA (advertências e contraindicações)
- Dados de mecanismo de ação e de interações medicamentosas
- Avaliação de dose e monitoramento em formas graves (homozigótica/neonatal) e comparação com a reposição de proteína C

<!-- review:begin log -->

## Registro de verificação

Abaixo está o registro de verificação desta página: afirmações conferidas com os dados oficiais de registro (dados abertos de medicamentos da ANVISA). As correções se limitam a fatos básicos; as previsões do modelo, os níveis de evidência e as conclusões não foram reescritos. A frase que dizia não haver dados sobre o mecanismo de ação foi substituída por um trecho da bula oficial ou da base de dados citada (com tradução não oficial).

| Data da verificação | Item | Ação | Fonte |
|------|------|------|------|
| 2026-12-21 | Frase “não há dados sobre o mecanismo de ação” substituída por trecho da bula dos EUA | Frase sobre a falta de dados do mecanismo de ação substituída por um trecho com fonte | [DailyMed: Lovenox (enoxaparin sodium) prescribing information, Sanofi-Aventis U.S. LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=5017a927-2a24-4f27-89f9-27c805bf7d59) |
| 2026-12-25 | Resumo dos fatos dos registros da ANVISA no Brasil (contagem sobre 12 registros vigentes) | Seção com fontes acrescentada | [ANVISA — dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |

<!-- review:end log -->

## Aviso de isenção de responsabilidade

Este conteúdo é apenas para fins de pesquisa e não constitui aconselhamento médico.
É necessária validação clínica antes de qualquer aplicação clínica.

---


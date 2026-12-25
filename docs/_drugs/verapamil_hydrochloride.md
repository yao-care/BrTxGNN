---
layout: default
title: Verapamil Hydrochloride
parent: Apenas Predição do Modelo (L5)
nav_order: 982
evidence_level: L5
indication_count: 6
drugbank_id: DB00661
monitor_inn: "Verapamil"
predicted_indications: ["obsolete bundle branch block", "malignant hypertensive renal disease", "pulmonary hypertension owing to lung disease and/or hypoxia", "pulmonary hypertension with unclear multifactorial mechanism", "Braddock syndrome", "periodic paralysis with transient compartment-like syndrome"]
last_modified_at: 2026-12-22
description: "Verapamil Hydrochloride: nova indicação prevista, Bloqueio de ramo (obsolete bundle branch block) (nível de evidência L5). Indicação original: ANTIANGINOSOS E VASODILATADORES"
---

# Verapamil Hydrochloride
{: .fs-9 }

Nível de evidência: **L5** | Indicações previstas: **6** 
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

## Verapamil Hydrochloride: Bloqueio de ramo (obsolete bundle branch block)
{: .text-alpha }

## Resumo em Uma Frase

Cloridrato de verapamil é um bloqueador de canais de cálcio do tipo L, que retarda a condução do nó atrioventricular.
O modelo TxGNN prevê que pode ser eficaz para **bloqueio de ramo (obsolete bundle branch block)**, mas **não há ensaios clínicos nem publicações** que apoiem diretamente esta previsão. Trata-se, portanto, apenas de uma previsão do modelo.

## Visão Geral Rápida

| Item | Conteúdo |
|------|------|
| Indicação Original | ANTIANGINOSOS E VASODILATADORES |
| Nova Indicação Prevista | Bloqueio de ramo (obsolete bundle branch block) |
| Pontuação de Previsão TxGNN | 0.9962 |
| Nível de Evidência | L5 |
| Situação no Mercado Brasileiro | Comercializado (registros ativos: 8 de 8) |
| Número de Registros | 8 (ativos: 8) |
| Decisão Recomendada | Hold |

## Por que Esta Previsão é Razoável?

O verapamil bloqueia os canais de cálcio do tipo L, reduzindo a entrada de cálcio nas células musculares lisas vasculares e cardíacas, além de retardar a condução no nó atrioventricular. Os dados compilados para este relatório não trazem uma descrição detalhada do mecanismo de ação; o que se descreve aqui é o conhecimento farmacológico geral da classe.

A relação com o bloqueio de ramo é frágil. A previsão só se sustenta em um sentido eletrofisiológico amplo, pois o fármaco atua sobre a condução cardíaca. Retardar a condução poderia **piorar**, e não melhorar, um defeito de condução; a direção mecanística é, portanto, incerta e possivelmente desfavorável.

Além disso, o termo da doença está marcado como obsoleto, o que sugere uma entrada desatualizada na ontologia usada pelo modelo. A pontuação alta, por si só, não substitui evidência clínica.

## Evidências de Ensaios Clínicos

Atualmente não há ensaios clínicos relacionados registrados.

## Evidências da Literatura

Atualmente não há literatura relacionada.

## Informações de Comercialização no Brasil

<!-- licenses:begin -->

| Registro | Produto | Situação |
|------|------|------|
| 102350626 | CLORIDRATO DE VERAPAMIL | Ativo |
| 103700373 | CLORIDRATO DE VERAPAMIL | Ativo |
| 105530267 | DILACORON | Ativo |
| 105730628 | CLORIDRATO DE VERAPAMIL | Ativo |
| 105730640 | CLORIDRATO DE VERAPAMIL | Ativo |
| 105830343 | CLORIDRATO DE VERAPAMIL | Ativo |
| 125680193 | CLORIDRATO DE VERAPAMIL | Ativo |
| 135690199 | CLORIDRATO DE VERAPAMIL | Ativo |

<!-- licenses:end -->

<!-- review:begin br-lf-20261225-verapamil_hydrochloride-1 -->

## Resumo dos fatos dos registros no Brasil

Esta tabela é gerada pelo programa a partir dos dados abertos de medicamentos da ANVISA usados neste relatório. Os dados de Verapamil Hydrochloride têm 8 registros: 8 vigente(s) e 0 cancelado(s). Os números da tabela contam apenas os registros vigentes, e o texto da coluna de itens é transcrito da ANVISA, sem tradução.

| Categoria | Item (como consta na ANVISA) | Registros vigentes |
|------|------|------|
| Classe terapêutica | ANTIANGINOSOS E VASODILATADORES | 8 |

Fonte: dados abertos de medicamentos da ANVISA, conforme os dados usados neste relatório; contagem sobre 8 registros vigentes. O programa recalcula esta tabela sempre que os dados de registro mudam. Consultado em 2026-12-25.

<!-- review:end br-lf-20261225-verapamil_hydrochloride-1 -->

## Considerações de Segurança

Consulte a bula para informações de segurança.

## Conclusão e Próximos Passos

**Decisão: Hold**

**Justificativa:**
Não há nenhum ensaio clínico ou publicação que estude o verapamil no bloqueio de ramo, e o mecanismo de ação sugere que o efeito poderia até ser desfavorável. A previsão se apoia apenas no modelo (nível L5).

**Para prosseguir, é necessário:**
- Obter e analisar a bula da ANVISA (advertências e contraindicações), ainda não disponível nos dados compilados
- Complementar os dados do mecanismo de ação (por exemplo, via DrugBank)
- Avaliar se o termo da doença, marcado como obsoleto, corresponde a uma entidade clínica atual
- Realizar revisão de literatura e estudos pré-clínicos específicos de condução intraventricular antes de qualquer investimento clínico

<!-- review:begin log -->

## Registro de verificação

Abaixo está o registro de verificação desta página: afirmações conferidas com os dados oficiais de registro (dados abertos de medicamentos da ANVISA). As correções se limitam a fatos básicos; as previsões do modelo, os níveis de evidência e as conclusões não foram reescritos.

| Data da verificação | Item | Ação | Fonte |
|------|------|------|------|
| 2026-12-25 | Resumo dos fatos dos registros da ANVISA no Brasil (contagem sobre 8 registros vigentes) | Seção com fontes acrescentada | [ANVISA — dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |

<!-- review:end log -->

## Aviso de isenção de responsabilidade

Este conteúdo é apenas para fins de pesquisa e não constitui aconselhamento médico.
É necessária validação clínica antes de qualquer aplicação clínica.

---


---
layout: default
title: Biperiden Lactate
parent: Apenas Predição do Modelo (L5)
nav_order: 141
evidence_level: L5
indication_count: 10
drugbank_id: DB00810
monitor_inn: "Biperiden"
predicted_indications: ["Rasmussen subacute encephalitis", "myelitis", "PLA2G6-associated neurodegeneration", "transaldolase deficiency", "fructose-1,6-bisphosphatase deficiency", "progressive supranuclear palsy-corticobasal syndrome", "paralysis agitans, juvenile, of Hunt", "Lewy body dementia", "attention deficit-hyperactivity disorder", "X-linked intellectual disability-ataxia-apraxia syndrome"]
last_modified_at: 2026-12-22
description: "Biperiden Lactate: nova indicação prevista, Rasmussen subacute encephalitis (nível de evidência L5). Indicação original: ANTIPARKINSONIANOS"
---

# Biperiden Lactate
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

## Biperiden Lactate: Rasmussen subacute encephalitis
{: .text-alpha }

## Resumo

Biperiden Lactato é um fármaco anticolinérgico utilizado no tratamento da doença de Parkinson e de distúrbios extrapiramidais induzidos por medicamentos.
O Evidence Pack recebido **não contém previsões de novas indicações geradas pelo modelo TxGNN**.
Para avançar na análise, são necessários o processamento das previsões do modelo e a obtenção dos dados regulatórios e de segurança identificados como lacunas.

<!-- review:begin br-lic-20261106-biperiden_lactate-1 -->

> **Correção de verificação (2026-11-06)**: Texto original: “O Evidence Pack recebido **não contém previsões de novas indicações geradas pelo modelo TxGNN**, e o fármaco não possui registro ativo no Brasil, tornando inviável uma avaliação completa de reposicionamento neste momento.” Removido: a afirmação de que os registros estariam cancelados, vencidos ou inválidos não correspondia aos dados de registro (dados abertos de medicamentos da ANVISA, em 2026-11-06). Os números atualizados de registros estão no resumo rápido e nas informações de comercialização. Fonte: [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv).

<!-- review:end br-lic-20261106-biperiden_lactate-1 -->

---

## Visão Geral Rápida

| Item | Conteúdo |
|------|------|
| Indicação Original | ANTIPARKINSONIANOS; ANTICONVULSIVANTES E ANTIPARKINSONIANOS |
| Nova Indicação Prevista | Rasmussen subacute encephalitis |
| Pontuação de Previsão TxGNN | 0.9994 |
| Nível de Evidência | L5 — sem previsão do modelo nem estudos associados |
| Situação no Mercado Brasileiro | Comercializado (registros ativos: 5 de 5) |
| Número de Registros ANVISA | 5 (ativos: 5) |
| Decisão Recomendada | **Hold** |

---

## Por que Esta Previsão é Razoável?

Atualmente, não há dados de previsão disponíveis para este fármaco neste Evidence Pack, pois o campo `predicted_indications` está vazio. Portanto, não é possível analisar a relação entre indicação original e uma nova indicação sem que o modelo TxGNN gere previsões com base no perfil completo do fármaco.

Com base em informações farmacológicas conhecidas, Biperiden Lactato é um **antagonista muscarínico (anticolinérgico)** pertencente à classe dos antiparkinsonianos. Atua bloqueando receptores de acetilcolina do tipo muscarínico no sistema nervoso central e periférico, com indicações tradicionais para:

- Doença de Parkinson (formas idiopática, pós-encefalítica e arteriosclerótica)
- Distúrbios extrapiramidais induzidos por fármacos, como aqueles causados por antipsicóticos (neurolépticos)

O mecanismo de ação detalhado (MOA formal via DrugBank) foi identificado como lacuna de dados de alta prioridade e deverá ser obtido para análises subsequentes — a consulta ao DrugBank já retornou 1 resultado e os dados precisam ser processados e incorporados ao pack.

---

## Informações de Comercialização no Brasil

<!-- licenses:begin -->

| Registro | Produto | Situação |
|------|------|------|
| 102980096 | CINETOL | Ativo |
| 102980599 | CINETOL | Ativo |
| 104970190 | PROPARK | Ativo |
| 104971441 | CLORIDRATO DE BIPERIDENO | Ativo |
| 156260027 | AKINETON | Ativo |

<!-- licenses:end -->

Nenhuma licença foi localizada sob esta denominação salina.

<!-- review:begin br-lic-20261106-biperiden_lactate-2 -->

> **Correção de verificação (2026-11-06)**: Texto original: “Biperiden Lactato **não possui registros ativos na ANVISA** conforme os dados consultados (data de corte: 05/04/2026). Nenhuma licença foi localizada sob esta denominação salina.” Removido: a afirmação de que os registros estariam cancelados, vencidos ou inválidos não correspondia aos dados de registro (dados abertos de medicamentos da ANVISA, em 2026-11-06). Os números atualizados de registros estão no resumo rápido e nas informações de comercialização. Fonte: [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv).

<!-- review:end br-lic-20261106-biperiden_lactate-2 -->

> **Nota importante:** O biperideno está disponível em alguns mercados sob a forma de **cloridrato de biperideno** (Biperiden HCl). Recomenda-se verificar se há registros ativos na ANVISA sob denominações alternativas antes de concluir pela ausência total do fármaco no mercado brasileiro.

---

## Considerações de Segurança

Consulte a bula para informações de segurança.

---

## Conclusão e Próximos Passos

**Decisão: Hold**

**Justificativa:**

<!-- review:begin br-lic-20261106-biperiden_lactate-3 -->

> **Correção de verificação (2026-11-06)**: Texto original: “**Justificativa:** / O Evidence Pack não contém previsões de novas indicações pelo TxGNN, não há registros ANVISA ativos e os dados de segurança (advertências, contraindicações e interações) estão ausentes — condições que impossibilitam qualquer avaliação de reposicionamento neste momento.” Removido: a afirmação de que os registros estariam cancelados, vencidos ou inválidos não correspondia aos dados de registro (dados abertos de medicamentos da ANVISA, em 2026-11-06). Os números atualizados de registros estão no resumo rápido e nas informações de comercialização. Fonte: [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv).

<!-- review:end br-lic-20261106-biperiden_lactate-3 -->

**Para prosseguir, é necessário:**
- Executar o pipeline TxGNN para gerar previsões de novas indicações para Biperiden Lactato e popular o campo `predicted_indications`
- Processar o resultado já obtido do DrugBank (1 resultado retornado) e extrair MOA, categorias terapêuticas e dados de segurança
- Verificar registros ANVISA sob denominações alternativas (ex.: Biperideno, Biperiden Cloridrato, Biperiden HCl)
- Obter advertências e contraindicações via bula (ANVISA, FDA ou EMA) para preencher as lacunas de segurança classificadas como **Blocking (DG001)**

<!-- review:begin log -->

## Registro de verificação

Abaixo está o registro de verificação desta página: afirmações conferidas com os dados oficiais de registro (dados abertos de medicamentos da ANVISA). As correções se limitam a fatos básicos; as previsões do modelo, os níveis de evidência e as conclusões não foram reescritos.

| Data da verificação | Item | Ação | Fonte |
|------|------|------|------|
| 2026-11-06 | Removido: “e o fármaco não possui registro ativo no Brasil, tornando inviável uma avaliação completa de reposicionamento neste momento” | Corrigido (revisado em 2026-11-24; versão anterior guardada no registro) | [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-11-06 | Removido: “Biperiden Lactato **não possui registros ativos na ANVISA** conforme os dados consultados (data de corte: 05/04/2026)” | Corrigido (revisado em 2026-11-24; versão anterior guardada no registro) | [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-11-06 | Removido: “O Evidence Pack não contém previsões de novas indicações pelo TxGNN, não há registros ANVISA ativos e os dados de segurança (advertências, c” | Corrigido (revisado em 2026-11-24; versão anterior guardada no registro) | [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |

<!-- review:end log -->

## Aviso de isenção de responsabilidade

Este conteúdo é apenas para fins de pesquisa e não constitui aconselhamento médico.
É necessária validação clínica antes de qualquer aplicação clínica.

---


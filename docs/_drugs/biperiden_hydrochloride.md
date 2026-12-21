---
layout: default
title: Biperiden Hydrochloride
parent: Apenas Predição do Modelo (L5)
nav_order: 140
evidence_level: L5
indication_count: 10
drugbank_id: DB00810
monitor_inn: "Biperiden"
predicted_indications: ["Rasmussen subacute encephalitis", "myelitis", "PLA2G6-associated neurodegeneration", "transaldolase deficiency", "fructose-1,6-bisphosphatase deficiency", "progressive supranuclear palsy-corticobasal syndrome", "paralysis agitans, juvenile, of Hunt", "Lewy body dementia", "attention deficit-hyperactivity disorder", "X-linked intellectual disability-ataxia-apraxia syndrome"]
last_modified_at: 2026-12-22
description: "Biperiden Hydrochloride: nova indicação prevista, Rasmussen subacute encephalitis (nível de evidência L5). Indicação original: ANTIPARKINSONIANOS"
---

# Biperiden Hydrochloride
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

## Biperiden Hydrochloride: Rasmussen subacute encephalitis
{: .text-alpha }

## Resumo em Uma Frase

Biperideno cloridrato é um anticolinérgico clássico (antagonista muscarínico M1), tradicionalmente utilizado no tratamento da doença de Parkinson e de reações extrapiramidais induzidas por antipsicóticos.
O modelo TxGNN **não gerou nenhuma previsão de reposicionamento** para este fármaco na rodada atual de análise, impossibilitando a avaliação de novas indicações terapêuticas.

<!-- review:begin br-lic-20261106-biperiden_hydrochloride-1 -->

> **Correção de verificação (2026-11-06)**: Texto original: “O modelo TxGNN **não gerou nenhuma previsão de reposicionamento** para este fármaco na rodada atual de análise, impossibilitando a avaliação de novas indicações terapêuticas. / A ausência de registros no mercado brasileiro e os dados de segurança incompletos reforçam a necessidade de complementação de informações antes de qualquer avanço.” Removido: a afirmação de que os registros estariam cancelados, vencidos ou inválidos não correspondia aos dados de registro (dados abertos de medicamentos da ANVISA, em 2026-11-06). Os números atualizados de registros estão no resumo rápido e nas informações de comercialização. Fonte: [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv).

<!-- review:end br-lic-20261106-biperiden_hydrochloride-1 -->

---

## Visão Geral Rápida

| Item | Conteúdo |
|------|------|
| Indicação Original | ANTIPARKINSONIANOS; ANTICONVULSIVANTES E ANTIPARKINSONIANOS |
| Nova Indicação Prevista | Rasmussen subacute encephalitis |
| Pontuação de Previsão TxGNN | 0.9994 |
| Nível de Evidência | L5 — sem previsão gerada pelo modelo |
| Situação no Mercado Brasileiro | Comercializado (registros ativos: 5 de 5) |
| Número de Registros | 5 (ativos: 5) |
| Decisão Recomendada | **Hold** |

---

## Por que Não Há Previsão Disponível?

O array `predicted_indications` retornou **vazio** neste Evidence Pack, indicando que o pipeline TxGNN não encontrou candidatos de reposicionamento com pontuação mínima para este composto na rodada atual de análise. Isso pode ocorrer por três razões principais:

**Lacuna de dados de identificação:** O campo `drugbank_id` está nulo, o que compromete a ancoragem do fármaco no grafo de conhecimento do TxGNN. Sem um identificador DrugBank válido, o modelo não consegue localizar o nó correspondente ao biperideno e, portanto, não calcula scores de reposicionamento.

**Lacuna de mecanismo de ação (MOA):** Os dados de MOA estão classificados como `[Data Gap]`. Com base no conhecimento farmacológico geral, biperideno é um antagonista muscarínico seletivo para receptores M1, reduzindo a hiperatividade colinérgica no corpo estriado — mecanismo relevante em condições que envolvam desequilíbrio dopaminérgico/colinérgico no sistema nervoso central. Contudo, sem esses dados estruturados no pipeline, a análise de reposicionamento baseada em similaridade de mecanismo fica prejudicada.

**Ausência de dados regulatórios locais:** A consulta à base regulatória brasileira retornou zero registros para "BIPERIDEN HYDROCHLORIDE", o que elimina a ancoragem por via de indicações aprovadas localmente. É recomendável repetir a busca pelo nome em português ("biperideno") para descartar falha de correspondência por grafia.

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

## Considerações de Segurança

Consulte a bula para informações de segurança.

---

## Conclusão e Próximos Passos

**Decisão: Hold**

**Justificativa:**
O modelo TxGNN não gerou previsões de reposicionamento para biperideno cloridrato nesta rodada em razão de lacunas críticas de dados (DrugBank ID ausente, MOA não estruturado), e as informações de segurança estão indisponíveis.

<!-- review:begin br-lic-20261106-biperiden_hydrochloride-2 -->

> **Correção de verificação (2026-11-06)**: Texto original: “O modelo TxGNN não gerou previsões de reposicionamento para biperideno cloridrato nesta rodada em razão de lacunas críticas de dados (DrugBank ID ausente, MOA não estruturado), e as informações de segurança estão indisponíveis. A ausência de registro no mercado brasileiro elimina o ponto de entrada regulatório imediato.” Removido: a afirmação de que os registros estariam cancelados, vencidos ou inválidos não correspondia aos dados de registro (dados abertos de medicamentos da ANVISA, em 2026-11-06). Os números atualizados de registros estão no resumo rápido e nas informações de comercialização. Fonte: [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv).

<!-- review:end br-lic-20261106-biperiden_hydrochloride-2 -->

**Para prosseguir, é necessário:**
- Localizar e registrar o **DrugBank ID** correto para biperideno cloridrato (buscar por "biperiden" em [drugbank.com](https://go.drugbank.com/))
- Complementar os dados de **MOA** a partir do DrugBank API (DG002 — severidade High)
- Baixar e analisar a **bula aprovada** (ANVISA, EMA ou FDA) para preencher advertências e contraindicações (DG001 — severidade Blocking)
- **Re-executar o pipeline TxGNN** com os dados complementados para gerar previsões de reposicionamento
- Repetir a consulta regulatória com a grafia **"biperideno"** (sem especificação do sal) para verificar possíveis registros ANVISA não capturados

<!-- review:begin log -->

## Registro de verificação

Abaixo está o registro de verificação desta página: afirmações conferidas com os dados oficiais de registro (dados abertos de medicamentos da ANVISA). As correções se limitam a fatos básicos; as previsões do modelo, os níveis de evidência e as conclusões não foram reescritos.

| Data da verificação | Item | Ação | Fonte |
|------|------|------|------|
| 2026-11-06 | Removido: “A ausência de registros no mercado brasileiro e os dados de segurança incompletos reforçam a necessidade de complementação de informações an” | Corrigido (revisado em 2026-11-24; versão anterior guardada no registro) | [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-11-06 | Removido: “A ausência de registro no mercado brasileiro elimina o ponto de entrada regulatório imediato” | Corrigido (revisado em 2026-11-24; versão anterior guardada no registro) | [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |

<!-- review:end log -->

## Aviso de isenção de responsabilidade

Este conteúdo é apenas para fins de pesquisa e não constitui aconselhamento médico.
É necessária validação clínica antes de qualquer aplicação clínica.

---


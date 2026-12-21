---
layout: default
title: Thiamine Nitrate
parent: Apenas Predição do Modelo (L5)
nav_order: 926
evidence_level: L5
indication_count: 3
drugbank_id: DB00152
monitor_inn: "Thiamine"
predicted_indications: ["resistance to thyroid hormone due to a mutation in thyroid hormone receptor beta", "primary hereditary glaucoma", "open-angle glaucoma"]
last_modified_at: 2026-12-22
description: "Thiamine Nitrate: nova indicação prevista, Resistance to thyroid hormone due to a mutation in thyroid hormone receptor beta (nível de evidência L5)."
---

# Thiamine Nitrate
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

## Thiamine Nitrate: Resistance to thyroid hormone due to a mutation in thyroid hormone receptor beta
{: .text-alpha }

## Resumo em Uma Frase

Tiamina Nitrato (THIAMINE NITRATE) é a forma nitrato da vitamina B1, classicamente utilizada no tratamento de deficiências de tiamina (beribéri, encefalopatia de Wernicke). O modelo TxGNN **não gerou nenhuma previsão de reposicionamento** para este composto neste ciclo de análise, possivelmente por ausência de mapeamento no DrugBank. Portanto, **não há ensaios clínicos nem publicações** associados a novas indicações neste Evidence Pack.

---

## Visão Geral Rápida

| Item | Conteúdo |
|------|------|
| Indicação Original | VITAMINAS E SUPLEMENTOS MINERAIS; MONOVITAMINAS EXCETO VITAMINA K; VITAMINA B1 (MONODROGA); VITAMINA B1 EM ASSOCIAÇÃO COM VITAMINAS B6 E/OU B12; PRODUTOS A BASE DE VIT B 12-ASSOCIACOES MEDICAMENTOSAS |
| Nova Indicação Prevista | Resistance to thyroid hormone due to a mutation in thyroid hormone receptor beta |
| Pontuação de Previsão TxGNN | 0.9943 |
| Nível de Evidência | L5 (sem previsões ou estudos associados) |
| Situação no Mercado Brasileiro | Comercializado (registros ativos: pelo menos 15) |
| Número de Registros | pelo menos 20 |
| Decisão Recomendada | Hold |

---

## Por que Não Há Previsões?

Tiamina Nitrato não possui `drugbank_id` registrado neste Evidence Pack. A consulta ao DrugBank retornou 1 resultado (conforme `query_log`), mas o ID não foi mapeado com sucesso para os campos do sistema — o que indica uma falha de integração a ser corrigida antes de nova execução.

Do ponto de vista científico, a tiamina (vitamina B1) é um micronutriente essencial que atua como cofator de enzimas-chave do metabolismo energético — piruvato desidrogenase, alfa-cetoglutarato desidrogenase e transcetolase. Por ser uma molécula endógena com papel metabólico fundamental, existe interesse na literatura sobre seu potencial terapêutico em doenças neurológicas, metabólicas e cardiovasculares.

---

## Informações de Comercialização no Brasil

<!-- licenses:begin -->

| Registro | Produto | Situação |
|------|------|------|
| 100431326 | NEO B | Ativo |
| 100431408 | CITOBÊ | Ativo |
| 101550253 | DOZEMAST TRIO | Ativo |
| 103700811 | TIPICI | Ativo |
| 103720302 | RENOVI B | Ativo |
| 104400220 | BENERVA | Ativo |
| 104400233 | NAÉVIA | Ativo |
| 105730157 | NOCIP | Ativo |
| 106890207 | NEOPLEXUS | Ativo |
| 107150062 | NEURIVIT | Ativo |
| 113430218 | HIPOVIT B | Ativo |
| 114620021 | BETRAT | Ativo |
| 154230129 | VITAUM | Ativo |
| 158190002 | NEVRIX IM | Ativo |
| 164000001 | ACESYL | Ativo |
| 103700261 | BENEUM | Cancelado |
| 113430170 | CLORIDRATO DE TIAMINA | Cancelado |
| 125680223 | NERVAMIN | Cancelado |
| 155840164 | VITAMINA B1 NEO QUÍMICA | Cancelado |
| 158190008 | NEVRIX | Cancelado |

Os dados contêm apenas parte dos registros; a lista pode estar incompleta.

<!-- licenses:end -->

O fármaco **não possui registros ativos na ANVISA** conforme a base de dados consultada em 2026-03-26. Nenhuma licença de comercialização foi localizada para THIAMINE NITRATE com esse nome exato.

> **Nota:** É possível que o composto esteja registrado sob nomenclatura distinta — por exemplo, "Tiamina", "Cloridrato de Tiamina" ou "Vitamina B1" — e que uma nova consulta com termos alternativos revele registros existentes.

---

## Considerações de Segurança

Consulte a bula para informações de segurança.

> A consulta a bases de DDI não retornou interações registradas para este composto. Advertências e contraindicações específicas não estavam disponíveis neste Evidence Pack.

---

## Conclusão e Próximos Passos

**Decisão: Hold**

**Justificativa:**
O pipeline TxGNN não pôde processar este composto por ausência de DrugBank ID válido, resultando em zero previsões de reposicionamento. Sem previsões, não há base para avaliação de nova indicação neste ciclo.

**Para prosseguir, é necessário:**
- Identificar o DrugBank ID correto para THIAMINE NITRATE — provavelmente **DB00161** (Tiamina/Thiamine), confirmando se a forma nitrato corresponde ao mesmo nó no grafo ou requer entrada separada
- Reexecutar o pipeline de mapeamento e predição com o ID correto
- Repetir a consulta ANVISA utilizando termos alternativos: "Tiamina", "Cloridrato de Tiamina", "Vitamina B1", "B1"
- Após obter previsões, gerar novo Evidence Pack completo para avaliação formal de reposicionamento
## Aviso de isenção de responsabilidade

Este conteúdo é apenas para fins de pesquisa e não constitui aconselhamento médico.
É necessária validação clínica antes de qualquer aplicação clínica.

---


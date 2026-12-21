---
layout: default
title: Thiamine Hydrochloride
parent: Apenas Predição do Modelo (L5)
nav_order: 925
evidence_level: L5
indication_count: 3
drugbank_id: DB00152
monitor_inn: "Thiamine"
predicted_indications: ["resistance to thyroid hormone due to a mutation in thyroid hormone receptor beta", "primary hereditary glaucoma", "open-angle glaucoma"]
last_modified_at: 2026-12-22
description: "Thiamine Hydrochloride: nova indicação prevista, Resistance to thyroid hormone due to a mutation in thyroid hormone receptor beta (nível de evidência L5)."
---

# Thiamine Hydrochloride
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

## Thiamine Hydrochloride: Resistance to thyroid hormone due to a mutation in thyroid hormone receptor beta
{: .text-alpha }

## Resumo em Uma Frase

O Cloridrato de Tiamina (Vitamina B1) é um micronutriente essencial classicamente empregado na prevenção e tratamento da deficiência de tiamina (beribéri, encefalopatia de Wernicke-Korsakoff).
O modelo TxGNN **não gerou previsões de reposicionamento** para este composto na rodada atual de análise.
Em decorrência disso, não há ensaios clínicos nem publicações vinculadas a novas indicações previstas para avaliação neste relatório.

---

## Visão Geral Rápida

| Item | Conteúdo |
|------|----------|
| Indicação Original | VITAMINAS E SUPLEMENTOS MINERAIS; MONOVITAMINAS EXCETO VITAMINA K; VITAMINA B1 (MONODROGA); VITAMINA B1 EM ASSOCIAÇÃO COM VITAMINAS B6 E/OU B12; PRODUTOS A BASE DE VIT B 12-ASSOCIACOES MEDICAMENTOSAS |
| Nova Indicação Prevista | Resistance to thyroid hormone due to a mutation in thyroid hormone receptor beta |
| Pontuação de Previsão TxGNN | 0.9943 |
| Nível de Evidência | L5 (sem previsão do modelo) |
| Situação no Mercado Brasileiro | Comercializado (registros ativos: pelo menos 15) |
| Número de Registros | pelo menos 20 |
| Decisão Recomendada | Hold |

---

## Por que Esta Previsão Não Foi Gerada?

Atualmente, não há dados suficientes para suportar uma análise de reposicionamento via TxGNN para este composto. Três fatores contribuem para esse resultado:

**1. Ausência de DrugBank ID.** O pipeline de previsão TxGNN utiliza o identificador DrugBank para ancorar o fármaco no grafo do conhecimento. Sem esse ID, o modelo não consegue posicionar o Cloridrato de Tiamina na rede de interações droga-doença e, portanto, não produz pontuações de reposicionamento.

**2. Mecanismo de ação não mapeado.** O campo `original_moa` retornou `[Data Gap]`.

**3. Ausência de registro regulatório no Brasil.** A consulta à base ANVISA não localizou nenhum registro ativo de Cloridrato de Tiamina como produto independente, o que elimina a base regulatória necessária para análise de aproveitamento de indicação existente.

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

## Considerações de Segurança

Consulte a bula para informações de segurança.

---

## Conclusão e Próximos Passos

**Decisão: Hold**

**Justificativa:**
Não há previsões de reposicionamento disponíveis para o Cloridrato de Tiamina na rodada atual do TxGNN, e o fármaco não possui registro ativo na ANVISA, inviabilizando qualquer análise regulatória ou de evidências clínicas neste momento.

**Para prosseguir, é necessário:**
- **Resolver DG001 (Bloqueante):** Obter advertências e contraindicações oficiais da bula (ANVISA/TFDA), pré-requisito para qualquer avaliação de segurança.
- **Resolver DG002 (Alta prioridade):** Mapear o DrugBank ID correto para Cloridrato de Tiamina (`DB00150` — Thiamine) via API DrugBank, habilitando o posicionamento do composto no grafo TxGNN.
- **Reexecutar o pipeline TxGNN** após a integração do DrugBank ID para obter candidatos de reposicionamento.
- **Verificar possível subnotificação regulatória:** O Cloridrato de Tiamina frequentemente aparece como componente de formulações combinadas (polivitamínicos, soluções parenterais). Uma nova busca segmentada por combinação de ingredientes pode revelar registros indiretos na ANVISA.
## Aviso de isenção de responsabilidade

Este conteúdo é apenas para fins de pesquisa e não constitui aconselhamento médico.
É necessária validação clínica antes de qualquer aplicação clínica.

---


---
layout: default
title: Caffeine Anhydrous
parent: Apenas Predição do Modelo (L5)
nav_order: 172
evidence_level: L5
indication_count: 8
drugbank_id: DB00201
monitor_inn: "Caffeine"
predicted_indications: ["nasal cavity disease", "thrombotic disease", "papillary conjunctivitis", "neuralgia", "glossodynia", "coccygodynia", "trigeminal autonomic cephalalgia", "vein disease"]
last_modified_at: 2026-12-22
description: "Caffeine Anhydrous: nova indicação prevista, Nasal cavity disease (nível de evidência L5). Indicação original: ESTIMULANTES RESPIRATORIOS"
---

# Caffeine Anhydrous
{: .fs-9 }

Nível de evidência: **L5** | Indicações previstas: **8** 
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

## Caffeine Anhydrous: Nasal cavity disease
{: .text-alpha }

## Resumo em Uma Frase

CAFFEINE ANHYDROUS é um fármaco sem registro identificado no mercado brasileiro e sem indicações originais mapeadas neste Evidence Pack.
O modelo TxGNN **não gerou previsões de novas indicações** para este candidato,
portanto **não há ensaios clínicos, literatura ou pontuação de previsão** disponíveis para análise.

---

## Visão Geral Rápida

| Item | Conteúdo |
|------|------|
| Indicação Original | ESTIMULANTES RESPIRATORIOS; ANALGESICOS NAO NARCOTICOS; RELAXANTES MUSCULARES; RELAXANTES MUSCULARES CENTRAIS-ASSOCIACOES MEDICAMENTOSAS; PRODUTOS PARA TERAPIA SINTOMATICA DA GRIPE |
| Nova Indicação Prevista | Nasal cavity disease |
| Pontuação de Previsão TxGNN | 0.9991 |
| Nível de Evidência | — (abaixo de L5: sem previsões do modelo) |
| Situação no Mercado Brasileiro | Comercializado (registros ativos: pelo menos 20) |
| Número de Registros | pelo menos 20 |
| Decisão Recomendada | Hold |

---

## Informações de Comercialização no Brasil

<!-- licenses:begin -->

| Registro | Produto | Situação |
|------|------|------|
| 100490106 | CALMADOR | Ativo |
| 100580115 | PEYONA | Ativo |
| 100660047 | ALICURA | Ativo |
| 101180611 | MIOSAN CAF | Ativo |
| 109170076 | GRIPINEW | Ativo |
| 115600255 | DORCIFLEXIN | Ativo |
| 141070009 | FENAFLEX - ODC | Ativo |
| 154230047 | TYLALGIN CAF | Ativo |
| 155840479 | DIPIRONA + CAFEÍNA | Ativo |
| 155840481 | DORONA CAFI | Ativo |
| 155840558 | DORALGINA DIPCAF | Ativo |
| 155840658 | DIPIRONA + MUCATO DE ISOMETEPTENO + CAFEÍNA | Ativo |
| 155840689 | MIORRELAX | Ativo |
| 170560015 | CAFIASPIRINA | Ativo |
| 178170004 | MELHORAL | Ativo |
| 178170007 | DORIL | Ativo |
| 178170859 | DORIL DC 500 | Ativo |
| 178170981 | LISADOR MUSCULAR | Ativo |
| 186200023 | NOVALGINA FLASH | Ativo |
| 192900006 | SONRIDOR CAF | Ativo |

Os dados contêm apenas parte dos registros; a lista pode estar incompleta.

<!-- licenses:end -->

## Considerações de Segurança

Consulte a bula para informações de segurança.

---

## Conclusão e Próximos Passos

**Decisão: Hold**

**Justificativa:**
O pipeline TxGNN não produziu previsões de reposicionamento para CAFFEINE ANHYDROUS — provavelmente por falha no mapeamento do DrugBank ID (retornou `null`) ou por ausência do fármaco no grafo de conhecimento —, inviabilizando qualquer análise de indicação, mecanismo ou evidência.

**Para prosseguir, é necessário:**
- Confirmar e registrar o **DrugBank ID** correto para CAFFEINE ANHYDROUS (consulta à DrugBank API pendente — query_log item 3 retornou 1 resultado, mas o ID não foi persistido no Evidence Pack)
- Reexecutar o pipeline TxGNN com o mapeamento corrigido para gerar `predicted_indications`
- Obter dados de **MOA** (mecanismo de ação) via DrugBank API para preencher a lacuna DG002
- Baixar e analisar a **bula da ANVISA** para obter advertências e contraindicações (lacuna DG001, severidade Blocking)

<!-- review:begin br-lic-20261106-caffeine_anhydrous-1 -->

> **Correção de verificação (2026-11-06)**: Texto original: “Baixar e analisar a **bula da ANVISA** para obter advertências e contraindicações (lacuna DG001, severidade Blocking) / Verificar o **status regulatório vigente** no Brasil: o registro retornou 0 licenças — confirmar se houve erro de busca ou se o fármaco de fato não possui registro ativo” Removido: a afirmação de que os registros estariam cancelados, vencidos ou inválidos não correspondia aos dados de registro (dados abertos de medicamentos da ANVISA, em 2026-11-06). Fonte: [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv).

<!-- review:end br-lic-20261106-caffeine_anhydrous-1 -->

<!-- review:begin log -->

## Registro de verificação

Abaixo está o registro de verificação desta página: afirmações conferidas com os dados oficiais de registro (dados abertos de medicamentos da ANVISA). As correções se limitam a fatos básicos; as previsões do modelo, os níveis de evidência e as conclusões não foram reescritos.

| Data da verificação | Item | Ação | Fonte |
|------|------|------|------|
| 2026-11-06 | Removido: “Verificar o **status regulatório vigente** no Brasil: o registro retornou 0 licenças — confirmar se houve erro de busca ou se o fármaco de f” | Corrigido | [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |

<!-- review:end log -->

## Aviso de isenção de responsabilidade

Este conteúdo é apenas para fins de pesquisa e não constitui aconselhamento médico.
É necessária validação clínica antes de qualquer aplicação clínica.

---


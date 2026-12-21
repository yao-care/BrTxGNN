---
layout: default
title: Azithromycin Monohydrate
parent: Apenas Predição do Modelo (L5)
nav_order: 101
evidence_level: L5
indication_count: 10
drugbank_id: DB00207
monitor_inn: "Azithromycin"
predicted_indications: ["hyperamylasemia", "polyclonal hyperviscosity syndrome", "congenital analbuminemia", "punctate epithelial keratoconjunctivitis", "blood group incompatibility", "premalignant hematological system disease", "monoclonal gammopathy", "hematological disease associated with an acquired peripheral neuropathy", "septicemic plague", "congenital hematological disorder"]
last_modified_at: 2026-12-22
description: "Azithromycin Monohydrate: nova indicação prevista, Hyperamylasemia (nível de evidência L5). Indicação original: ANTIBIOTICOS SISTEMICOS SIMPLES"
---

# Azithromycin Monohydrate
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

## Azithromycin Monohydrate: Hyperamylasemia
{: .text-alpha }

---

## Resumo

Azithromycin Monohydrate é a forma mono-hidratada da azitromicina, um antibiótico macrolídeo amplamente utilizado no tratamento de infecções bacterianas. Nesta execução do pipeline TxGNN, **nenhuma previsão de reposicionamento foi gerada**, provavelmente porque a busca utilizou o nome na forma salina completa ("AZITHROMYCIN MONOHYDRATE") em vez do nome comum ("AZITHROMYCIN"), causando falha de correspondência nos bancos de dados regulatório e de conhecimento. Dados de segurança, mecanismo de ação e indicações originais também não foram recuperados, tornando impossível uma avaliação de reposicionamento neste momento.

---

## Visão Geral Rápida

| Item | Conteúdo |
|------|------|
| Indicação Original | ANTIBIOTICOS SISTEMICOS SIMPLES |
| Nova Indicação Prevista | Hyperamylasemia |
| Pontuação de Previsão TxGNN | 0.9981 |
| Nível de Evidência | L5 (ausência de previsões e estudos disponíveis) |
| Situação no Mercado Brasileiro | Comercializado (registros ativos: pelo menos 18) |
| Número de Registros | pelo menos 20 |
| Decisão Recomendada | **Hold** |

---

## Por que Não Há Previsões Disponíveis?

O pipeline TxGNN necessita de um **DrugBank ID** válido para gerar candidatos de reposicionamento. Nesta execução, o campo `drugbank_id` está nulo, o que interrompeu o fluxo de predição antes de qualquer resultado ser produzido.

A causa provável é que a busca regulatória foi realizada com o nome de forma salina completa ("AZITHROMYCIN MONOHYDRATE"), enquanto as bases de dados regulatórias geralmente indexam o fármaco pelo nome comum ("AZITHROMYCIN"). A consulta ao DrugBank retornou 1 resultado com sucesso, confirmando que o fármaco existe na base — mas esse resultado não foi corretamente propagado para o restante do pipeline.

Adicionalmente, duas lacunas de dados bloqueadores foram identificadas:

| Código | Item em Falta | Impacto |
|--------|--------------|---------|
| DG001 | Advertências e contraindicações regulatórias | Bloqueador — impede avaliação inicial de segurança |
| DG002 | Mecanismo de Ação (MOA) | Alto — impede análise de relevância mecanística |

---

## Informações de Comercialização no Brasil

<!-- licenses:begin -->

| Registro | Produto | Situação |
|------|------|------|
| 100470446 | AZITROMICINA | Ativo |
| 102010063 | AZITROMICINA MONOIDRATADA | Ativo |
| 103700490 | AZITROMICINA | Ativo |
| 105350160 | AZITROMICINA | Ativo |
| 105710122 | TROMIZIR | Ativo |
| 105730147 | ZIRK | Ativo |
| 105730148 | AZITROMICINA | Ativo |
| 105730720 | ZIRK | Ativo |
| 105830932 | AZITROMICINA | Ativo |
| 109170097 | AZITROMICINA | Ativo |
| 115600169 | AZITROMICINA | Ativo |
| 118190040 | AZITROLAB | Ativo |
| 125680185 | AZITROMICINA | Ativo |
| 125680369 | ELIM | Ativo |
| 125680378 | ELIM | Ativo |
| 135690717 | AZI | Ativo |
| 155620036 | AZITROMICINA MONOIDRATADA | Ativo |
| 155840530 | AZITROMICINA DI-HIDRATADA | Ativo |
| 167730544 | AZITROGRAN | Cancelado |
| 167730545 | AZITROGRAN | Cancelado |

Os dados contêm apenas parte dos registros; a lista pode estar incompleta.

<!-- licenses:end -->

## Conclusão e Próximos Passos

**Decisão: Hold**

**Justificativa:**
O modelo TxGNN não gerou previsões de reposicionamento nesta execução por falha de correspondência do nome do fármaco. Sem indicações previstas, pontuação de predição ou dados de segurança, não é possível conduzir uma avaliação de reposicionamento fundamentada.

**Para prosseguir, é necessário:**
1. **Corrigir a entrada do fármaco**: reexecutar todas as buscas com "AZITHROMYCIN" (sem o sufixo "MONOHYDRATE") para obter correspondência nos bancos regulatórios
2. **Recuperar o DrugBank ID**: o DrugBank retornou 1 resultado — extrair e registrar o ID correspondente (provavelmente DB00207) para habilitar as predições TxGNN
3. **Obter dados de segurança**: baixar e parsear a bula PDF do site regulatório para extrair advertências e contraindicações (DG001)
4. **Obter MOA via DrugBank API**: com o DrugBank ID em mãos, recuperar mecanismo de ação, categorias e dados de toxicidade (DG002)
5. **Reexecutar o pipeline completo**: após as correções acima, reger a predição TxGNN para gerar candidatos de reposicionamento e produzir o relatório completo
## Aviso de isenção de responsabilidade

Este conteúdo é apenas para fins de pesquisa e não constitui aconselhamento médico.
É necessária validação clínica antes de qualquer aplicação clínica.

---


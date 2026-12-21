---
layout: default
title: Caffeine Citrate
parent: Apenas Predição do Modelo (L5)
nav_order: 173
evidence_level: L5
indication_count: 8
drugbank_id: DB00201
monitor_inn: "Caffeine"
predicted_indications: ["nasal cavity disease", "thrombotic disease", "papillary conjunctivitis", "neuralgia", "glossodynia", "coccygodynia", "trigeminal autonomic cephalalgia", "vein disease"]
last_modified_at: 2026-12-22
description: "Caffeine Citrate: nova indicação prevista, Nasal cavity disease (nível de evidência L5). Indicação original: ESTIMULANTES RESPIRATORIOS"
---

# Caffeine Citrate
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

## Caffeine Citrate: Nasal cavity disease
{: .text-alpha }

## Resumo

Cafeína Citrato é a forma citrato da cafeína, um metilxantina com uso clínico estabelecido predominantemente na apneia da prematuridade em neonatos. O presente Evidence Pack, no entanto, **não contém indicações originais registradas no banco de dados consultado, nem previsões de reposicionamento geradas pelo modelo TxGNN**, o que impossibilita uma análise de reposicionamento completa neste momento.

<!-- review:begin br-lic-20261106-caffeine_citrate-1 -->

> **Correção de verificação (2026-11-06)**: Texto original: “O presente Evidence Pack, no entanto, **não contém indicações originais registradas no banco de dados consultado, nem previsões de reposicionamento geradas pelo modelo TxGNN**, o que impossibilita uma análise de reposicionamento completa neste momento. A ausência de registros na ANVISA e de dados de mecanismo de ação reforça a necessidade de complementação antes de qualquer decisão.” Removido: a afirmação de que os registros estariam cancelados, vencidos ou inválidos não correspondia aos dados de registro (dados abertos de medicamentos da ANVISA, em 2026-11-06). Fonte: [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv).

<!-- review:end br-lic-20261106-caffeine_citrate-1 -->

---

## Visão Geral Rápida

| Item | Conteúdo |
|------|------|
| Indicação Original | ESTIMULANTES RESPIRATORIOS; ANALGESICOS NAO NARCOTICOS; RELAXANTES MUSCULARES; RELAXANTES MUSCULARES CENTRAIS-ASSOCIACOES MEDICAMENTOSAS; PRODUTOS PARA TERAPIA SINTOMATICA DA GRIPE |
| Nova Indicação Prevista | Nasal cavity disease |
| Pontuação de Previsão TxGNN | 0.9991 |
| Nível de Evidência | L5 (sem estudos reais vinculados à previsão) |
| Situação no Mercado Brasileiro | Comercializado (registros ativos: pelo menos 20) |
| Número de Registros ANVISA | pelo menos 20 |
| Decisão Recomendada | Hold |

---

## Por que Não Há Previsão Disponível?

O modelo TxGNN opera sobre um grafo de conhecimento que conecta fármacos (via DrugBank ID) a doenças (via vocabulário padronizado). Para que a previsão seja gerada, é necessário que o fármaco possua um **DrugBank ID válido** e que suas indicações originais estejam mapeadas no grafo.

No caso da Cafeína Citrato, o Evidence Pack registra:

- **DrugBank ID**: não informado (`null`)
- **Indicações originais**: lista vazia
- **Mecanismo de ação (MOA)**: não disponível

Sem esses vínculos, o modelo não consegue calcular candidatos de reposicionamento, resultando em `predicted_indications: []`. Isso **não significa que o fármaco não tenha potencial de reposicionamento** — significa apenas que os pré-requisitos de dados não foram satisfeitos.

---

## Lacunas de Dados Identificadas

| ID | Item em Falta | Severidade | Impacto | Ação Recomendada |
|----|--------------|------------|---------|-----------------|
| DG001 | Advertências e contraindicações (bula ANVISA) | Bloqueante | Impossibilita avaliação de segurança inicial | Baixar e analisar bula PDF no site ANVISA |
| DG002 | Mecanismo de ação (MOA) | Alta | Inviabiliza análise de relação mecanística entre indicações | Consultar DrugBank API com o INN "caffeine citrate" |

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

Não há registros ANVISA para **Cafeína Citrato** como nomenclatura INN única. É possível que o produto esteja registrado sob o INN simplificado **"Cafeína"** ou sob denominação composta. Recomenda-se busca complementar no portal ANVISA com variações do nome.

---

## Considerações de Segurança

Consulte a bula para informações de segurança.

> Os campos de advertências, contraindicações e interações medicamentosas retornaram sem dados disponíveis nesta versão do Evidence Pack. A consulta a fontes DDI também não encontrou registros. Isso pode refletir ausência de dados no sistema, e não necessariamente ausência de riscos clínicos.

---

## Conclusão e Próximos Passos

**Decisão: Hold**

**Justificativa:**
O Evidence Pack está incompleto em pontos críticos: ausência de DrugBank ID, indicações originais não mapeadas e MOA não disponível. Sem esses dados, o modelo TxGNN não gerou nenhuma previsão de reposicionamento, inviabilizando qualquer análise de candidatura.

**Para prosseguir, é necessário:**

1. **Identificar o DrugBank ID** da Cafeína Citrato (provável: DB00201 para cafeína base — verificar se a forma citrato possui entrada própria ou herda do composto pai)
2. **Mapear indicações originais** reconhecidas pelo mercado (apneia da prematuridade, cefaleia pós-punção lombar, adjuvante analgésico)
3. **Obter o MOA** via DrugBank API: inibição de fosfodiesterase e antagonismo de receptores de adenosina A1/A2A
4. **Verificar registro ANVISA** sob variações do nome: "Cafeína", "Caffeine", "Cafeína Citrato"
5. **Reprocessar o Evidence Pack** com os dados complementados para obter previsões TxGNN válidas
6. **Confirmar se o produto é indicado para uso neonatal**, o que impõe critérios adicionais de segurança em populações especiais

<!-- review:begin log -->

## Registro de verificação

Abaixo está o registro de verificação desta página: afirmações conferidas com os dados oficiais de registro (dados abertos de medicamentos da ANVISA). As correções se limitam a fatos básicos; as previsões do modelo, os níveis de evidência e as conclusões não foram reescritos.

| Data da verificação | Item | Ação | Fonte |
|------|------|------|------|
| 2026-11-06 | Removido: “A ausência de registros na ANVISA e de dados de mecanismo de ação reforça a necessidade de complementação antes de qualquer decisão” | Corrigido | [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |

<!-- review:end log -->

## Aviso de isenção de responsabilidade

Este conteúdo é apenas para fins de pesquisa e não constitui aconselhamento médico.
É necessária validação clínica antes de qualquer aplicação clínica.

---


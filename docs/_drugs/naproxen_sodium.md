---
layout: default
title: Naproxen Sodium
parent: Apenas Predição do Modelo (L5)
nav_order: 650
evidence_level: L5
indication_count: 4
drugbank_id: DB00788
monitor_inn: "Naproxen"
predicted_indications: ["brachydactyly-syndactyly syndrome", "colobomatous microphthalmia-rhizomelic dysplasia syndrome", "acromesomelic dysplasia, Hunter-Thompson type", "brachyolmia-amelogenesis imperfecta syndrome"]
last_modified_at: 2026-12-22
description: "Naproxen Sodium: nova indicação prevista, Síndrome de braquidactilia-sindactilia (brachydactyly-syndactyly syndrome) (nível de evidência L5). Indicação original: ANTINFLAMATORIOS"
---

# Naproxen Sodium
{: .fs-9 }

Nível de evidência: **L5** | Indicações previstas: **4** 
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

## Naproxen Sodium: Síndrome de braquidactilia-sindactilia (brachydactyly-syndactyly syndrome)
{: .text-alpha }

## Resumo em Uma Frase

O naproxeno sódico é um anti-inflamatório não esteroide (AINE) com registros locais na categoria de anti-inflamatórios e antirreumáticos.
O modelo TxGNN prevê que pode ser eficaz para a **síndrome de braquidactilia-sindactilia (brachydactyly-syndactyly syndrome)**,
mas atualmente há **0 ensaios clínicos** e **0 publicações** apoiando esta direção; trata-se apenas de uma previsão computacional.

## Visão Geral Rápida

| Item | Conteúdo |
|------|------|
| Indicação Original | ANTINFLAMATORIOS; ANTINFLAMATORIOS ANTIREUMATICOS; AGENTES ANTIINFLAMATÓRIOS/ANTIREUMÁTICOS EM ASSOCIAÇÃO; ANALGESICOS CONTRA ENXAQUECA |
| Nova Indicação Prevista | Síndrome de braquidactilia-sindactilia (brachydactyly-syndactyly syndrome) |
| Pontuação de Previsão TxGNN | 0.9935 |
| Nível de Evidência | L5 |
| Situação no Mercado Brasileiro | Comercializado (registros ativos: pelo menos 20) |
| Número de Registros | pelo menos 20 |
| Decisão Recomendada | Hold |

## Por que Esta Previsão é Razoável?

Segundo a seção “Mechanism of Action” da bula aprovada pela FDA dos EUA (Prescribing Information) para Naproxen Sodium (tradução não oficial): “O naproxeno tem propriedades analgésicas, anti-inflamatórias e antipiréticas. O mecanismo de ação do naproxeno, como o de outros AINEs, não é completamente compreendido, mas envolve a inibição da ciclo-oxigenase (COX-1 e COX-2).” Texto original em inglês: "Naproxen has analgesic, anti-inflammatory, and antipyretic properties. The mechanism of action of naproxen, like that of other NSAIDs, is not completely understood but involves inhibition of cyclooxygenase (COX-1 and COX-2)." ([DailyMed: naproxen prescribing information, PD-Rx Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=29d98cf3-a0f2-3f89-e054-00144ff88e88), versão de 2026-11-11; acessado em 2026-12-21). Segundo informações conhecidas, o naproxeno é um inibidor não seletivo da COX-1 e da COX-2, que reduz a síntese de prostaglandinas e produz efeito anti-inflamatório e analgésico sintomático.

As síndromes de braquidactilia-sindactilia são malformações congênitas raras dos membros, tipicamente associadas a variantes genéticas que afetam sinalizações do desenvolvimento (por exemplo, vias de HOXD13 e BMP/GDF5). São defeitos estruturais do desenvolvimento, que não se espera que respondam a tratamento com AINEs.

Portanto, não foi identificada uma ligação mecanística crível. A pontuação alta do TxGNN é um resultado computacional, provavelmente reflexo de proximidade na rede de dados, e não de uma relação terapêutica real. Não há ensaios clínicos nem literatura que sustentem a previsão.

## Informações de Comercialização no Brasil

A lista abaixo pode ser parcial, pois o número total de registros é de pelo menos 20. Todos os 20 registros listados estão válidos.

<!-- licenses:begin -->

| Registro | Produto | Situação |
|------|------|------|
| 100330176 | SUMAXPRO | Ativo |
| 100431565 | NAPROXENO SODICO | Ativo |
| 102351346 | NAXTRI | Ativo |
| 103700446 | NAPROXENO | Ativo |
| 103700621 | NAPROX | Ativo |
| 104971364 | NAXOTEC | Ativo |
| 104971545 | NAPROXENO | Ativo |
| 105350257 | GLOBONAXX | Ativo |
| 105350261 | NAPROXENO SÓDICO | Ativo |
| 105830978 | NAPROXENO SÓDICO | Ativo |
| 118190351 | NAPROXENO SÓDICO | Ativo |
| 118190473 | NEXOPRAX | Ativo |
| 135170092 | NAPROXENO SÓDICO | Ativo |
| 155840161 | NAPROXENO SÓDICO | Ativo |
| 155840579 | NAPRONAX | Ativo |
| 167730649 | NEXFLEN | Ativo |
| 170560047 | FLANAX | Ativo |
| 170560126 | FLANAX XR | Ativo |
| 178170860 | DORIIPRO | Ativo |
| 186100014 | VIMOVO | Ativo |

Os dados contêm apenas parte dos registros; a lista pode estar incompleta.

<!-- licenses:end -->

## Considerações de Segurança

Consulte a bula para informações de segurança.

## Conclusão e Próximos Passos

**Decisão: Hold**

**Justificativa:**
Não há ensaios clínicos nem publicações para esta doença, não há ligação mecanística plausível entre a inibição da COX e uma malformação congênita do desenvolvimento, e a pontuação alta do modelo não é respaldada por evidências reais. O nível de evidência é L5.

**Para prosseguir, é necessário:**
- Evidência pré-clínica ou clínica que relacione diretamente o naproxeno à síndrome de braquidactilia-sindactilia
- Dados do mecanismo de ação do fármaco e uma hipótese biológica plausível para o desenvolvimento dos membros
- Dados de advertências e contraindicações da bula da ANVISA, para a triagem de segurança
- Avaliação de compatibilidade de vias de administração e de formas farmacêuticas

<!-- review:begin log -->

## Registro de verificação

Abaixo, o registro de verificação desta página. A frase que dizia não haver dados sobre o mecanismo de ação foi substituída por um trecho da bula oficial ou da base de dados citada (com tradução não oficial); as previsões do modelo, os níveis de evidência e as conclusões não foram reescritos.

| Data da verificação | Item | Ação | Fonte |
|------|------|------|------|
| 2026-12-21 | Frase “não há dados sobre o mecanismo de ação” substituída por trecho da bula dos EUA | Frase sobre a falta de dados do mecanismo de ação substituída por um trecho com fonte | [DailyMed: naproxen prescribing information, PD-Rx Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=29d98cf3-a0f2-3f89-e054-00144ff88e88) |

<!-- review:end log -->

## Aviso de isenção de responsabilidade

Este conteúdo é apenas para fins de pesquisa e não constitui aconselhamento médico.
É necessária validação clínica antes de qualquer aplicação clínica.

---


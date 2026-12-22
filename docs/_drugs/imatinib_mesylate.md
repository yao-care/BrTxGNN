---
layout: default
title: Imatinib Mesylate
parent: Apenas Predição do Modelo (L5)
nav_order: 473
evidence_level: L5
indication_count: 10
drugbank_id: DB00619
monitor_inn: "Imatinib"
predicted_indications: ["heart fibrosarcoma", "fibroblastic neoplasm", "conventional fibrosarcoma", "kidney fibrosarcoma", "low grade fibromyxoid sarcoma", "liposarcoma", "liver fibrosarcoma", "autosomal recessive familial Mediterranean fever", "ovarian myxoid liposarcoma", "familial rhabdoid tumor"]
last_modified_at: 2026-12-22
description: "Imatinib Mesylate: nova indicação prevista, fibrossarcoma cardíaco (heart fibrosarcoma) (nível de evidência L5). Indicação original: ANTINEOPLASICO"
---

# Imatinib Mesylate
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

## Imatinib Mesylate: fibrossarcoma cardíaco (heart fibrosarcoma)
{: .text-alpha }

## Resumo em Uma Frase

O mesilato de imatinibe é um inibidor de tirosina quinase, comercializado no Brasil como antineoplásico.
O modelo TxGNN prevê que pode ser eficaz para **fibrossarcoma cardíaco (heart fibrosarcoma)**,
mas até o momento há **nenhum ensaio clínico** e **apenas 1 publicação** (uma nota de boletim de 2008 sem evidência robusta) associados a essa previsão.

## Visão Geral Rápida

| Item | Conteúdo |
|------|------|
| Indicação Original | ANTINEOPLASICO; AGENTES ANTINEOPLÁSICOS |
| Nova Indicação Prevista | fibrossarcoma cardíaco (heart fibrosarcoma) |
| Pontuação de Previsão TxGNN | 0.9994 |
| Nível de Evidência | L5 |
| Situação no Mercado Brasileiro | Comercializado (registros ativos: 17 de 20) |
| Número de Registros | 20 (ativos: 17) |
| Decisão Recomendada | Hold |

## Por que Esta Previsão é Razoável?

Os dados compilados para este relatório não trazem uma descrição detalhada do mecanismo de ação. Segundo o conhecimento geral, o imatinibe inibe as quinases ABL, KIT e PDGFR (receptor do fator de crescimento derivado de plaquetas), e é um antineoplásico já utilizado no Brasil.

Existe um raciocínio mecanístico plausível: tumores fibroblásticos como o dermatofibrossarcoma protuberans são movidos por sinalização de PDGFB, que o imatinibe bloqueia. No entanto, não há nenhuma evidência específica para o coração. O único item recuperado é uma nota de boletim de 2008 sobre novas indicações do imatinibe, que descreve que elas não têm evidência robusta.

A pontuação alta do modelo parece refletir proximidade com termos de fibrossarcoma em geral, e não dados clínicos. Por isso, a previsão deve ser tratada como hipótese a ser investigada.

## Evidências de Ensaios Clínicos

Atualmente não há ensaios clínicos relacionados registrados.

## Evidências da Literatura

| PMID | Ano | Tipo | Periódico | Principais Achados |
|------|-----|------|------|---------|
| [18623899](https://pubmed.ncbi.nlm.nih.gov/18623899/) | 2008 | Revisão | Prescrire International | Nota sobre novas indicações do imatinibe (leucemia linfoblástica aguda Ph+, entre outras), concluindo que a evidência não é robusta; não trata de fibrossarcoma cardíaco |

## Informações de Comercialização no Brasil

<!-- licenses:begin -->

| Registro | Produto | Situação |
|------|------|------|
| 100431056 | MESILATO DE IMATINIBE | Ativo |
| 100470644 | BEIZOM | Ativo |
| 100680174 | GLIVEC | Ativo |
| 102351080 | MESILATO DE IMATINIBE | Ativo |
| 102351164 | GLIMATIN | Ativo |
| 102980398 | MESILATO DE IMATINIBE | Ativo |
| 102980562 | LEUVEC | Ativo |
| 103870084 | HYPONIBE | Ativo |
| 104070104 | MESILATO DE IMATINIBE | Ativo |
| 110630132 | MESILATO DE IMATINIBE | Ativo |
| 112330051 | MESILATO DE IMATINIBE | Ativo |
| 116370222 | MESILATO DE IMATINIBE | Ativo |
| 116370232 | IMVECS | Ativo |
| 123520261 | MESILATO DE IMATINIBE | Ativo |
| 146820096 | MESILATO DE IMATINIBE | Ativo |
| 146820097 | PLUTO | Ativo |
| 156510099 | MESILATO DE IMATINIBE | Ativo |
| 105830833 | MESILATO DE IMATINIBE | Cancelado |
| 105830834 | YVEC | Cancelado |
| 167730470 | LEUPHILA | Cancelado |

<!-- licenses:end -->

Dos 20 registros, 17 estão válidos e 3 foram cancelados. A tabela mostra apenas os 5 principais.

## Citotoxicidade

| Item | Conteúdo |
|------|------|
| Classificação de Citotoxicidade | Terapia alvo (inibidor de tirosina quinase) |
| Risco de Mielossupressão | Consulte as advertências e precauções na bula |
| Classificação de Emetogenicidade | Consulte as advertências e precauções na bula |
| Itens de Monitoramento | Consulte as advertências e precauções na bula |
| Proteção no Manuseio | Consulte as advertências e precauções na bula |

## Considerações de Segurança

Consulte a bula para informações de segurança.

## Conclusão e Próximos Passos

**Decisão: Hold**

**Justificativa:**
Não há ensaios clínicos nem estudos que avaliem diretamente o fibrossarcoma cardíaco; a pontuação elevada do modelo não é sustentada por dados clínicos, o que mantém o nível de evidência em L5.

**Para prosseguir, é necessário:**
- Revisão sistemática de relatos de caso e séries sobre sarcomas cardíacos tratados com imatinibe
- Avaliação da presença de alvos moleculares do imatinibe (fusão COL1A1-PDGFB, KIT, PDGFR) nesses tumores
- Dados do mecanismo de ação e das advertências e contraindicações da bula aprovada pela ANVISA
- Avaliação de viabilidade de estudo exploratório dada a raridade da doença
## Aviso de isenção de responsabilidade

Este conteúdo é apenas para fins de pesquisa e não constitui aconselhamento médico.
É necessária validação clínica antes de qualquer aplicação clínica.

---


---
layout: default
title: Pancurônio Bromide
parent: Apenas Predição do Modelo (L5)
nav_order: 716
evidence_level: L5
indication_count: 10
drugbank_id: DB01337
monitor_inn: "Pancuronium"
predicted_indications: ["cauda equina syndrome", "irritable bowel syndrome", "obsolete neurogenic bladder (disease)", "neurocirculatory asthenia", "migraine disorder", "migraine with brainstem aura", "familial mitral valve prolapse", "mitral valve prolapse (disease)", "autonomic nervous system disease", "MVP1"]
last_modified_at: 2026-12-22
description: "Pancurônio Bromide: nova indicação prevista, Síndrome da cauda equina (cauda equina syndrome) (nível de evidência L5). Indicação original: BLOQUEADOR NEUROMUSCULAR"
---

# Pancurônio Bromide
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

## Pancurônio Bromide: Síndrome da cauda equina (cauda equina syndrome)
{: .text-alpha }

## Resumo em Uma Frase

O brometo de pancurônio é um bloqueador neuromuscular não despolarizante, usado em anestesia para relaxamento muscular.
O modelo TxGNN prevê que ele possa ser eficaz para a **síndrome da cauda equina (cauda equina syndrome)**, mas **não há ensaios clínicos nem publicações** que estudem diretamente essa doença. A previsão se apoia apenas no modelo computacional.

## Visão Geral Rápida

| Item | Conteúdo |
|------|------|
| Indicação Original | BLOQUEADOR NEUROMUSCULAR |
| Nova Indicação Prevista | Síndrome da cauda equina (cauda equina syndrome) |
| Pontuação de Previsão TxGNN | 0.9995 |
| Nível de Evidência | L5 |
| Situação no Mercado Brasileiro | Comercializado (registros ativos: 2 de 3) |
| Número de Registros | 3 (ativos: 2) |
| Decisão Recomendada | Hold |

## Por que Esta Previsão é Razoável?

Segundo o ChEMBL (EMBL-EBI), o mecanismo de ação registrado para Pancurônio Bromide é (tradução não oficial): “Antagonista do receptor nicotínico de acetilcolina do tipo muscular”. Texto original em inglês: "Muscle-type nicotinic acetylcholine receptor antagonist" ([ChEMBL CHEMBL1200757 (pancuronium bromide): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1200757), CC BY-SA 3.0; acessado em 2026-12-21). Pelo que se conhece da farmacologia da classe, o pancurônio é um antagonista competitivo dos receptores nicotínicos de acetilcolina na placa motora, com atividade vagolítica (antimuscarínica) associada.

A síndrome da cauda equina é uma emergência neurológica compressiva, cujo tratamento é a descompressão cirúrgica. O bloqueio neuromuscular não tem papel plausível na modificação dessa doença. Portanto, a pontuação alta (0,9995) reflete apenas uma associação estatística do modelo, sem respaldo biológico ou clínico identificado.

Não foi estabelecida relação mecanística convincente entre o uso original do fármaco e esta nova indicação. A previsão deve ser tratada como hipótese de baixa plausibilidade.

## Evidências de Ensaios Clínicos

Atualmente não há ensaios clínicos relacionados registrados.

## Evidências da Literatura

Atualmente não há literatura relacionada.

## Informações de Comercialização no Brasil

<!-- licenses:begin -->

| Registro | Produto | Situação |
|------|------|------|
| 102980101 | PANCURON | Ativo |
| 110110050 | BROMETO DE PANCURÔNIO | Ativo |
| 100410204 | BROMETO DE PANCURÔNIO | Cancelado |

<!-- licenses:end -->

## Considerações de Segurança

Consulte a bula para informações de segurança.

## Conclusão e Próximos Passos

**Decisão: Hold**

**Justificativa:**
Não há ensaios clínicos nem literatura sobre a síndrome da cauda equina, e o mecanismo do fármaco não oferece plausibilidade biológica para essa condição. A previsão é apenas computacional (nível L5).

**Para prosseguir, é necessário:**
- Dados de mecanismo de ação (MOA) e racional biológico que justifiquem a hipótese
- Estudos pré-clínicos que demonstrem algum efeito relevante na doença
- Informações de segurança da bula da ANVISA (advertências e contraindicações)
- Avaliação da compatibilidade de via de administração, já que o fármaco é de uso parenteral e restrito ao ambiente hospitalar

<!-- review:begin log -->

## Registro de verificação

Abaixo, o registro de verificação desta página. A frase que dizia não haver dados sobre o mecanismo de ação foi substituída por um trecho da bula oficial ou da base de dados citada (com tradução não oficial); as previsões do modelo, os níveis de evidência e as conclusões não foram reescritos.

| Data da verificação | Item | Ação | Fonte |
|------|------|------|------|
| 2026-12-21 | Frase “não há dados sobre o mecanismo de ação” substituída por trecho da base de dados ChEMBL | Frase sobre a falta de dados do mecanismo de ação substituída por um trecho com fonte | [ChEMBL CHEMBL1200757 (pancuronium bromide): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1200757) |

<!-- review:end log -->

## Aviso de isenção de responsabilidade

Este conteúdo é apenas para fins de pesquisa e não constitui aconselhamento médico.
É necessária validação clínica antes de qualquer aplicação clínica.

---


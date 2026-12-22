---
layout: default
title: Indacaterol Acetate
parent: Apenas Predição do Modelo (L5)
nav_order: 480
evidence_level: L5
indication_count: 10
drugbank_id: DB05039
monitor_inn: "Indacaterol"
predicted_indications: ["nephrogenic syndrome of inappropriate antidiuresis", "headache disorder", "trigeminal autonomic cephalalgia", "paratenonitis", "calcific tendinitis", "hypertrichosis (disease)", "bronchial disease", "myositis", "anaphylaxis", "Ambras type hypertrichosis universalis congenita"]
last_modified_at: 2026-12-22
description: "Indacaterol Acetate: nova indicação prevista, Síndrome nefrogênica de antidiurese inapropriada (nephrogenic syndrome of inappropriate antidiuresis) (nível de evidência L5)."
---

# Indacaterol Acetate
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

## Indacaterol Acetate: Síndrome nefrogênica de antidiurese inapropriada (nephrogenic syndrome of inappropriate antidiuresis)
{: .text-alpha }

## Resumo em Uma Frase

Indacaterol acetato é um broncodilatador agonista beta2-adrenérgico de ação ultralonga, registrado no Brasil em produtos para doenças obstrutivas das vias aéreas.
O modelo TxGNN prevê, como principal indicação nova, a **síndrome nefrogênica de antidiurese inapropriada (nephrogenic syndrome of inappropriate antidiuresis)**, mas **não há nenhum ensaio clínico nem publicação** que sustente essa previsão, e a análise mecanística indica que ela é pouco plausível.

## Visão Geral Rápida

| Item | Conteúdo |
|------|------|
| Indicação Original | BRONCODILATADORES; ADRENÉRGICOS E OUTROS AGENTES PARA DOENÇA OBSTRUTIVA DAS VIAS AÉREAS; ANTIASMATICOS |
| Nova Indicação Prevista | Síndrome nefrogênica de antidiurese inapropriada (nephrogenic syndrome of inappropriate antidiuresis) |
| Pontuação de Previsão TxGNN | 0.9954 |
| Nível de Evidência | L5 |
| Situação no Mercado Brasileiro | Comercializado (registros ativos: 4 de 4) |
| Número de Registros | 4 (ativos: 4) |
| Decisão Recomendada | Hold |

## Por que Esta Previsão é Razoável?

Segundo o ChEMBL (EMBL-EBI), o mecanismo de ação registrado para Indacaterol Acetate é (tradução não oficial): “Agonista do receptor adrenérgico beta-2”. Texto original em inglês: "Beta-2 adrenergic receptor agonist" ([ChEMBL CHEMBL1789842 (indacaterol maleate): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1789842), CC BY-SA 3.0; acessado em 2026-12-21). Pelo que se conhece da classe, o indacaterol é um agonista beta2-adrenérgico que ativa a adenilil ciclase e eleva o AMP cíclico (cAMP).

Na prática, a previsão **não é sustentada** do ponto de vista mecanístico. A síndrome nefrogênica de antidiurese inapropriada decorre de mutações com ganho de função no receptor AVPR2, que já superativam a sinalização por cAMP no ducto coletor. Estimular ainda mais a via do cAMP provavelmente seria inútil ou até prejudicial. A pontuação alta do modelo, portanto, deve ser lida apenas como um sinal computacional, não como indício de benefício clínico.

## Evidências de Ensaios Clínicos

Atualmente não há ensaios clínicos relacionados registrados para esta indicação.

## Evidências da Literatura

Atualmente não há literatura relacionada.

## Informações de Comercialização no Brasil

<!-- licenses:begin -->

| Registro | Produto | Situação |
|------|------|------|
| 100681073 | ONBRIZE | Ativo |
| 100681123 | ULTIBRO | Ativo |
| 100681181 | ATECTURA | Ativo |
| 100681182 | ENERZAIR | Ativo |

<!-- licenses:end -->

## Considerações de Segurança

Consulte a bula para informações de segurança. Os dados compilados para este relatório não incluem advertências, contraindicações nem interações medicamentosas. Do ponto de vista mecanístico, a estimulação beta2 pode piorar quadros em que já há excesso de sinalização por cAMP.

## Conclusão e Próximos Passos

**Decisão: Hold**

**Justificativa:**
- A previsão principal tem apenas o modelo como suporte (nível L5), sem ensaios ou publicações, e a análise mecanística aponta que o agonismo beta2 provavelmente não ajuda, podendo prejudicar, uma doença causada por excesso de sinalização de cAMP.

**Para prosseguir, é necessário:**
- Estudos pré-clínicos ou de mecanismo que mostrem alguma plausibilidade biológica em modelos de AVPR2 com ganho de função
- Dados de mecanismo de ação detalhados do fármaco
- Obtenção e análise das advertências e contraindicações da bula na ANVISA
- Avaliação de segurança específica para a população-alvo, que é rara e pediátrica em muitos casos

<!-- review:begin log -->

## Registro de verificação

Abaixo, o registro de verificação desta página. A frase que dizia não haver dados sobre o mecanismo de ação foi substituída por um trecho da bula oficial ou da base de dados citada (com tradução não oficial); as previsões do modelo, os níveis de evidência e as conclusões não foram reescritos.

| Data da verificação | Item | Ação | Fonte |
|------|------|------|------|
| 2026-12-21 | Frase “não há dados sobre o mecanismo de ação” substituída por trecho da base de dados ChEMBL | Frase sobre a falta de dados do mecanismo de ação substituída por um trecho com fonte | [ChEMBL CHEMBL1789842 (indacaterol maleate): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1789842) |
| 2026-12-21 | Frase “não há dados sobre o mecanismo de ação” substituída por trecho da base de dados ChEMBL | Frase sobre a falta de dados do mecanismo de ação substituída por um trecho com fonte | [ChEMBL CHEMBL1789842 (indacaterol maleate): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1789842) |

<!-- review:end log -->

## Aviso de isenção de responsabilidade

Este conteúdo é apenas para fins de pesquisa e não constitui aconselhamento médico.
É necessária validação clínica antes de qualquer aplicação clínica.

---


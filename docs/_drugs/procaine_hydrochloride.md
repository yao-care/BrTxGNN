---
layout: default
title: Procaine Hydrochloride
parent: Apenas Predição do Modelo (L5)
nav_order: 787
evidence_level: L5
indication_count: 10
drugbank_id: DB00721
monitor_inn: "Procaine"
predicted_indications: ["methemoglobinemia", "methemoglobinemia, alpha type", "Tourette syndrome", "anaphylaxis", "methemoglobin reductase deficiency", "hyperthyroidism", "fibromyalgia", "tendinitis", "myositis fibrosa", "idiopathic granulomatous myositis"]
last_modified_at: 2026-12-22
description: "Procaine Hydrochloride: nova indicação prevista, Metemoglobinemia (methemoglobinemia) (nível de evidência L5). Indicação original: ANESTESICOS LOCAIS"
---

# Procaine Hydrochloride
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

## Procaine Hydrochloride: Metemoglobinemia (methemoglobinemia)
{: .text-alpha }

## Resumo em Uma Frase

A procaína (cloridrato de procaína) é um anestésico local com registros ativos no Brasil.
O modelo TxGNN prevê, como principal nova indicação, **Metemoglobinemia (methemoglobinemia)**. Há **nenhum ensaio clínico** e **5 publicações** associadas a essa direção, mas a literatura descreve a procaína como **causadora** de metemoglobinemia, e não como tratamento.

## Visão Geral Rápida

| Item | Conteúdo |
|------|------|
| Indicação Original | ANESTESICOS LOCAIS; ANTINFECCIOSOS E ANTISSEPTICOS TOPICOS PARA OROFARINGE; PRODUTOS ODONTOLOGICOS; PRODUTOS PARA OROFARINGE |
| Nova Indicação Prevista | Metemoglobinemia (methemoglobinemia) |
| Pontuação de Previsão TxGNN | 0.9950 |
| Nível de Evidência | L5 |
| Situação no Mercado Brasileiro | Comercializado (registros ativos: 4 de 4) |
| Número de Registros | 4 (ativos: 4) |
| Decisão Recomendada | Hold |

## Por que Esta Previsão é Razoável?

Segundo o ChEMBL (EMBL-EBI), o mecanismo de ação registrado para Procaine Hydrochloride é (tradução não oficial): “Bloqueador da subunidade alfa do canal de sódio”. Texto original em inglês: "Sodium channel alpha subunit blocker" ([ChEMBL CHEMBL1200841 (procaine hydrochloride): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1200841), CC BY-SA 3.0; acessado em 2026-12-21). Sabe-se, de modo geral, que a procaína pertence à classe dos anestésicos locais, que atuam bloqueando canais de sódio.

Neste caso, a previsão **não parece sustentar um benefício terapêutico**. A literatura recuperada descreve a procaína (por via intravenosa) e outros anestésicos locais, como a lidocaína, como **causas** de metemoglobinemia, provavelmente pela oxidação da hemoglobina por metabólitos de aminas aromáticas, como derivados do ácido para-aminobenzoico. Trata-se de um sinal de evento adverso, o oposto de um efeito terapêutico. A pontuação alta provavelmente reflete uma associação entre fármaco e doença, e não potencial de tratamento.

**Nível de evidência:** as publicações recuperadas tratam da metemoglobinemia, mas apenas como reação adversa à procaína ou à lidocaína. Nenhuma estuda a procaína como tratamento da doença. Por isso, o nível é **L5** (apenas previsão do modelo, sem estudo que avalie benefício terapêutico). O nível L4 atribuído nos dados de origem não se sustenta pela regra do teto de evidência.

## Evidências de Ensaios Clínicos

Atualmente não há ensaios clínicos relacionados registrados.

## Evidências da Literatura

| PMID | Ano | Tipo | Periódico | Principais Achados |
|------|-----|------|------|---------|
| [5529388](https://pubmed.ncbi.nlm.nih.gov/5529388/) | 1970 | Relato de caso | Acta Physiologica Latino Americana | Metemoglobinemia causada por procaína intravenosa (sem resumo disponível) |
| [14246695](https://pubmed.ncbi.nlm.nih.gov/14246695/) | 1965 | Relato de caso | Lancet | Metemoglobinemia após uso de lignocaína (lidocaína) (sem resumo disponível) |
| [3691245](https://pubmed.ncbi.nlm.nih.gov/3691245/) | 1987 | Coorte | Zhonghua Wai Ke Za Zhi | Efeito da anestesia intravenosa com procaína sobre os níveis de metemoglobina (sem resumo disponível) |
| [6705717](https://pubmed.ncbi.nlm.nih.gov/6705717/) | 1984 | Revisão | Drugs | Revisão sobre o uso racional de anestésicos locais; não trata especificamente do tratamento da metemoglobinemia |
| [5644303](https://pubmed.ncbi.nlm.nih.gov/5644303/) | 1968 | Estudo de transferência placentária | Am J Obstet Gynecol | Passagem de procaína e ácido para-aminobenzoico pela placenta humana; sem relação terapêutica direta |

## Informações de Comercialização no Brasil

<!-- licenses:begin -->

| Registro | Produto | Situação |
|------|------|------|
| 103420050 | PASSAJÁ | Ativo |
| 105700050 | DORDENTE | Ativo |
| 115600080 | AFTINE | Ativo |
| 167730344 | BISMU-JET | Ativo |

<!-- licenses:end -->

## Considerações de Segurança

Consulte a bula para informações de segurança.

Observação relevante extraída da literatura recuperada: a procaína está associada à indução de metemoglobinemia e a reações pseudoanafiláticas (síndrome de Hoigné, geralmente relacionada à penicilina procaína). Pessoas com deficiência de metemoglobina redutase estariam, em princípio, sob maior risco, o que sugere contraindicação, e não reposicionamento.

## Conclusão e Próximos Passos

**Decisão: Hold**

**Justificativa:**
- A previsão principal (metemoglobinemia) baseia-se em literatura que mostra a procaína como causa da doença, não como tratamento. Não há ensaios clínicos nem racional terapêutico plausível.

**Para prosseguir, é necessário:**
- Obter os dados de mecanismo de ação da procaína em fonte confiável.
- Obter as advertências e contraindicações da bula na ANVISA.
- Reavaliar a previsão com foco em segurança (risco de metemoglobinemia), e não em eficácia.
- Considerar a priorização de outras previsões com racional analgésico mais plausível, como tendinite e fibromialgia, em uma avaliação separada, já que este relatório trata apenas da previsão principal.

<!-- review:begin log -->

## Registro de verificação

Abaixo, o registro de verificação desta página. A frase que dizia não haver dados sobre o mecanismo de ação foi substituída por um trecho da bula oficial ou da base de dados citada (com tradução não oficial); as previsões do modelo, os níveis de evidência e as conclusões não foram reescritos.

| Data da verificação | Item | Ação | Fonte |
|------|------|------|------|
| 2026-12-21 | Frase “não há dados sobre o mecanismo de ação” substituída por trecho da base de dados ChEMBL | Frase sobre a falta de dados do mecanismo de ação substituída por um trecho com fonte | [ChEMBL CHEMBL1200841 (procaine hydrochloride): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1200841) |
| 2026-12-21 | Frase “não há dados sobre o mecanismo de ação” substituída por trecho da base de dados ChEMBL | Frase sobre a falta de dados do mecanismo de ação substituída por um trecho com fonte | [ChEMBL CHEMBL1200841 (procaine hydrochloride): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1200841) |

<!-- review:end log -->

## Aviso de isenção de responsabilidade

Este conteúdo é apenas para fins de pesquisa e não constitui aconselhamento médico.
É necessária validação clínica antes de qualquer aplicação clínica.

---


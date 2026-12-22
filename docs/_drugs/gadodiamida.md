---
layout: default
title: Gadodiamida
parent: Apenas Predição do Modelo (L5)
nav_order: 427
evidence_level: L5
indication_count: 1
drugbank_id: DB00225
monitor_inn: "Gadodiamide"
predicted_indications: ["rheumatoid arthritis"]
last_modified_at: 2026-12-22
description: "Gadodiamida: nova indicação prevista, Artrite reumatoide (rheumatoid arthritis) (nível de evidência L5). No Brasil, registros na ANVISA: 6 (ativos: 1)"
---

# Gadodiamida
{: .fs-9 }

Nível de evidência: **L5** | Indicações previstas: **1** 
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

## Gadodiamida: Artrite reumatoide (rheumatoid arthritis)
{: .text-alpha }

## Resumo em Uma Frase

Gadodiamida é um agente de contraste à base de gadolínio, usado em exames de ressonância magnética para diagnóstico por imagem, e não como tratamento.
O modelo TxGNN prevê possível utilidade para **Artrite reumatoide (rheumatoid arthritis)**, mas atualmente há **0 ensaios clínicos** e apenas **3 publicações** associadas, todas sobre uso da ressonância magnética para visualizar as articulações, e não sobre efeito terapêutico.

## Visão Geral Rápida

| Item | Conteúdo |
|------|------|
| Indicação Original | Não consta nos dados locais |
| Nova Indicação Prevista | Artrite reumatoide (rheumatoid arthritis) |
| Pontuação de Previsão TxGNN | 0.9916 |
| Nível de Evidência | L5 |
| Situação no Mercado Brasileiro | Comercializado (registros ativos: 1 de 6) |
| Número de Registros | 6 (ativos: 1) |
| Decisão Recomendada | Hold |

## Por que Esta Previsão é Razoável?

Segundo o ChEMBL (EMBL-EBI), o mecanismo de ação registrado para Gadodiamida é (tradução não oficial): “Agente diagnóstico”. Texto original em inglês: "Diagnostic agent" ([ChEMBL CHEMBL1200346 (gadodiamide): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1200346), CC BY-SA 3.0; acessado em 2026-12-21). Sabe-se que a gadodiamida é um contraste paramagnético à base de gadolínio, que encurta o tempo de relaxamento T1 e realça as imagens de ressonância magnética. É um agente de diagnóstico, sem mecanismo anti-inflamatório ou modificador da doença conhecido que seja relevante para a artrite reumatoide.

A pontuação alta do modelo (0,9916) provavelmente reflete um artefato: o fármaco aparece com frequência associado à artrite reumatoide na literatura porque é usado para visualizar a sinovite, não para tratá-la. Não foi identificada nenhuma justificativa farmacológica para benefício terapêutico.

Por isso, a previsão deve ser interpretada com muita cautela. Os estudos disponíveis tratam de diagnóstico por imagem e não demonstram efeito do fármaco sobre a doença.

## Evidências de Ensaios Clínicos

Atualmente não há ensaios clínicos relacionados registrados.

## Evidências da Literatura

| PMID | Ano | Tipo | Periódico | Principais Achados |
|------|-----|------|------|---------|
| [11419149](https://pubmed.ncbi.nlm.nih.gov/11419149/) | 2001 | Coorte (comparação de imagem) | European Radiology | Compara a ressonância de extremidades (0,2 T) com a de alto campo (1,5 T) em pequenas articulações de 103 pacientes com artrite, avaliando também a aceitação pelos pacientes |
| [11669155](https://pubmed.ncbi.nlm.nih.gov/11669155/) | 2001 | Coorte (imagem diagnóstica) | The Journal of Rheumatology | Descreve achados de ressonância no punho e nas articulações dos dedos em quatro grupos: AR inicial, AR estabelecida, outras artrites e artralgia |
| [11976868](https://pubmed.ncbi.nlm.nih.gov/11976868/) | 2002 | Coorte (seguimento longitudinal por imagem) | European Radiology | Avalia se o volume sinovial e o edema da medula óssea na ressonância predizem a progressão de erosões ósseas após 1 ano |

Esses estudos usam a ressonância magnética como ferramenta diagnóstica; nenhum avalia a gadodiamida como tratamento da artrite reumatoide.

## Informações de Comercialização no Brasil

<!-- licenses:begin -->

| Registro | Produto | Empresa detentora | Situação |
|------|------|------|------|
| 183960003 | OMNISCAN | GE HEALTHCARE DO BRASIL COMÉRCIO E SERVIÇOS PARA E | Ativo |
| 103940517 | OMNISCAN | LABORATÓRIO AMERICANO DE FARMACOTERAPIA S/A | Cancelado |
| 119240121 | OMNISCAN | SANOFI WINTHROP FARMACEUTICA LTDA | Cancelado |
| 120330219 | OMNISCAN | SANOFI - SYNTHELABO FARMACÊUTICA LTDA | Cancelado |
| 172870091 | OMNISCAN | HYPERA S.A. | Cancelado |
| 178170073 | OMNISCAN | COSMED INDUSTRIA DE COSMETICOS E MEDICAMENTOS S.A. | Cancelado |

<!-- licenses:end -->

Há 6 registros no total; a lista acima mostra os 5 principais. Dos 6 registros, 1 está válido e 5 estão cancelados.

## Considerações de Segurança

Consulte a bula para informações de segurança.

## Conclusão e Próximos Passos

**Decisão: Hold**

**Justificativa:**
A previsão se baseia apenas no modelo, sem estudos que avaliem a gadodiamida como tratamento da artrite reumatoide. A literatura encontrada trata de ressonância magnética diagnóstica, e não há justificativa farmacológica plausível para efeito terapêutico.

**Para prosseguir, é necessário:**
- Dados do mecanismo de ação e da bula (advertências e contraindicações) na ANVISA
- Evidência pré-clínica ou clínica que mostre efeito terapêutico da gadodiamida na artrite reumatoide
- Reavaliar se a pontuação alta decorre apenas da coocorrência na literatura de diagnóstico por imagem

<!-- review:begin log -->

## Registro de verificação

Abaixo, o registro de verificação desta página. A frase que dizia não haver dados sobre o mecanismo de ação foi substituída por um trecho da bula oficial ou da base de dados citada (com tradução não oficial); as previsões do modelo, os níveis de evidência e as conclusões não foram reescritos.

| Data da verificação | Item | Ação | Fonte |
|------|------|------|------|
| 2026-12-21 | Frase “não há dados sobre o mecanismo de ação” substituída por trecho da base de dados ChEMBL | Frase sobre a falta de dados do mecanismo de ação substituída por um trecho com fonte | [ChEMBL CHEMBL1200346 (gadodiamide): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1200346) |

<!-- review:end log -->

## Aviso de isenção de responsabilidade

Este conteúdo é apenas para fins de pesquisa e não constitui aconselhamento médico.
É necessária validação clínica antes de qualquer aplicação clínica.

---


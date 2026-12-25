---
layout: default
title: Lipegfilgrastim
parent: Apenas Predição do Modelo (L5)
nav_order: 420
evidence_level: L5
indication_count: 5
last_modified_at: 2026-11-24
monitor_inn: "LIPEGFILGRASTIM"
predicted_indications: ["primary release disorder of platelets", "severe nonproliferative diabetic retinopathy", "pseudo-von Willebrand disease", "Glanzmann thrombasthenia", "diabetic retinopathy"]
description: "Lipegfilgrastim: nova indicação prevista, Distúrbio primário de liberação plaquetária (primary release disorder of platelets) (nível de evidência L5). No Brasil, registros na ANVISA: 1 (ativos: 1)"
---

# Lipegfilgrastim
{: .fs-9 }

Nível de evidência: **L5** | Indicações previstas: **5** 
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

## Lipegfilgrastim: Distúrbio primário de liberação plaquetária (primary release disorder of platelets)
{: .text-alpha }

## Resumo em Uma Frase

Lipegfilgrastim é um análogo peguilado do G-CSF (fator estimulador de colônias de granulócitos), que estimula a proliferação e a diferenciação de neutrófilos. Não há dados de indicação original registrados na ANVISA nos dados compilados para este relatório.
O modelo TxGNN prevê que pode ser eficaz para **distúrbio primário de liberação plaquetária (primary release disorder of platelets)**, mas atualmente há **0 ensaios clínicos** e **0 publicações** apoiando esta direção. A previsão é puramente computacional.

## Visão Geral Rápida

| Item | Conteúdo |
|------|------|
| Indicação Original | Não consta nos dados locais |
| Nova Indicação Prevista | Distúrbio primário de liberação plaquetária (primary release disorder of platelets) |
| Pontuação de Previsão TxGNN | 0.9993 |
| Nível de Evidência | L5 |
| Situação no Mercado Brasileiro | Comercializado (registros ativos: 1 de 1) |
| Número de Registros | 1 (ativos: 1) |
| Decisão Recomendada | Hold |

## Por que Esta Previsão é Razoável?

Segundo o ChEMBL (EMBL-EBI), o mecanismo de ação registrado para Lipegfilgrastim é (tradução não oficial): “Agonista do receptor do fator estimulador de colônias de granulócitos”. Texto original em inglês: "Granulocyte colony stimulating factor receptor agonist" ([ChEMBL CHEMBL4594230 (lipegfilgrastim): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL4594230), CC BY-SA 3.0; acessado em 2026-11-19). Segundo informações conhecidas, lipegfilgrastim é um fator estimulador de colônias de granulócitos peguilado, que age sobre o receptor de G-CSF em progenitores de neutrófilos. Não há indicação original registrada no Brasil para estabelecer uma relação direta com a nova indicação.

Na prática, **a previsão não tem respaldo mecanístico**. O distúrbio de liberação plaquetária envolve a função das plaquetas (liberação de grânulos), e o lipegfilgrastim, um fator de crescimento da linhagem de neutrófilos, não tem efeito direto conhecido sobre essa via. A pontuação alta do TxGNN reflete apenas associações na rede de conhecimento, sem estudos que a sustentem.

### Outras indicações previstas (todas L5, sem ensaios nem literatura)

| Posição | Indicação prevista | Pontuação TxGNN | Comentário |
|------|------|------|------|
| 2 | Retinopatia diabética não proliferativa grave | 0,9991 | Ligação especulativa via mobilização de progenitores e reparo vascular; o efeito poderia até ser prejudicial (neovascularização, inflamação) |
| 3 | Pseudo-doença de von Willebrand | 0,9991 | Causada por mutações de ganho de função em GP1BA; nenhum mecanismo plausível para um fator de crescimento de neutrófilos |
| 4 | Trombastenia de Glanzmann | 0,9991 | Defeito da integrina αIIbβ3; o lipegfilgrastim não corrigiria esse defeito |
| 5 | Retinopatia diabética | 0,9975 | Conexão apenas indireta e de direção incerta |

## Informações de Comercialização no Brasil

<!-- licenses:begin -->

| Registro | Produto | Empresa detentora | Situação |
|------|------|------|------|
| 155730032 | LONQUEX | TEVA FARMACÊUTICA LTDA. | Ativo |

<!-- licenses:end -->

<!-- review:begin br-lf-20261225-lipegfilgrastim-1 -->

## Resumo dos fatos dos registros no Brasil

Esta tabela é gerada pelo programa a partir dos dados abertos de medicamentos da ANVISA usados neste relatório. Os dados de Lipegfilgrastim têm 1 registros: 1 vigentes e 0 cancelados. Os números da tabela contam apenas os registros vigentes, e o texto da coluna de itens é transcrito da ANVISA, sem tradução.

| Categoria | Item (como consta na ANVISA) | Registros vigentes |
|------|------|------|
| Classe terapêutica | OUTROS PRODUTOS QUE ATUAM NO SANGUE E HEMATOPOIESE | 1 |
| Categoria regulatória | Biológico | 1 |
| Composição | Monofármaco | 1 |
| Empresa detentora | 05333542000108 - TEVA FARMACÊUTICA LTDA. | 1 |

Fonte: dados abertos de medicamentos da ANVISA, conforme os dados usados neste relatório; contagem sobre os 1 registros vigentes. O programa recalcula esta tabela sempre que os dados de registro mudam. Consultado em 2026-12-25.

<!-- review:end br-lf-20261225-lipegfilgrastim-1 -->

## Considerações de Segurança

Os dados compilados não trazem advertências, contraindicações ou interações medicamentosas para este fármaco (consulta de interações sem resultados). Consulte a bula para informações de segurança.

## Conclusão e Próximos Passos

**Decisão: Hold**

**Justificativa:**
- A previsão baseia-se apenas no modelo computacional (L5), sem ensaios clínicos, sem literatura e sem mecanismo plausível.

**Para prosseguir, é necessário:**
- Obter e analisar a bula na ANVISA (advertências e contraindicações), pois essa lacuna é bloqueante
- Complementar os dados de mecanismo de ação (MOA) a partir do DrugBank
- Esclarecer a indicação original e a situação regulatória no Brasil
- Realizar busca sistemática de literatura e de registros de ensaios para qualquer das indicações previstas
- Reavaliar a plausibilidade biológica, com estudos pré-clínicos, antes de qualquer investimento clínico (em especial nas retinopatias, onde há risco potencial de dano)

<!-- review:begin log -->

## Registro de verificação

Abaixo está o registro de verificação desta página: afirmações conferidas com os dados oficiais de registro (dados abertos de medicamentos da ANVISA). As correções se limitam a fatos básicos; as previsões do modelo, os níveis de evidência e as conclusões não foram reescritos. A frase que dizia não haver dados sobre o mecanismo de ação foi substituída por um trecho da bula oficial ou da base de dados citada (com tradução não oficial).

| Data da verificação | Item | Ação | Fonte |
|------|------|------|------|
| 2026-11-19 | Frase “não há dados sobre o mecanismo de ação” substituída por trecho da base de dados ChEMBL | Frase sobre a falta de dados do mecanismo de ação substituída por um trecho com fonte (revisado em 2026-11-20; versão anterior guardada no registro) | [ChEMBL CHEMBL4594230 (lipegfilgrastim): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL4594230) |
| 2026-12-25 | Resumo dos fatos dos registros da ANVISA no Brasil (contagem sobre 1 registros vigentes) | Seção com fontes acrescentada | [ANVISA — dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |

<!-- review:end log -->

## Aviso de isenção de responsabilidade

Este conteúdo é apenas para fins de pesquisa e não constitui aconselhamento médico.
É necessária validação clínica antes de qualquer aplicação clínica.

---


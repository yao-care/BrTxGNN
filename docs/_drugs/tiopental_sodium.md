---
layout: default
title: Tiopental Sodium
parent: Apenas Predição do Modelo (L5)
nav_order: 935
evidence_level: L5
indication_count: 8
drugbank_id: DB00599
monitor_inn: "Thiopental"
predicted_indications: ["trichotillomania", "Prinzmetal angina", "migraine disorder", "Tourette syndrome", "migraine with brainstem aura", "obsolete bundle branch block", "substance abuse/dependence", "nephrogenic syndrome of inappropriate antidiuresis"]
last_modified_at: 2026-12-22
description: "Tiopental Sodium: nova indicação prevista, Tricotilomania (trichotillomania) (nível de evidência L5). Indicação original: ANESTESICOS GERAIS INJETAVEIS"
---

# Tiopental Sodium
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

## Tiopental Sodium: Tricotilomania (trichotillomania)
{: .text-alpha }

## Resumo em Uma Frase

Tiopental sódico é um anestésico geral injetável da classe dos barbitúricos.
O modelo TxGNN prevê que pode ser eficaz para **tricotilomania (trichotillomania)**, mas **não há ensaios clínicos nem publicações** que apoiem diretamente esta direção; trata-se apenas de uma previsão computacional.

## Visão Geral Rápida

| Item | Conteúdo |
|------|------|
| Indicação Original | ANESTESICOS GERAIS INJETAVEIS |
| Nova Indicação Prevista | Tricotilomania (trichotillomania) |
| Pontuação de Previsão TxGNN | 0.9995 |
| Nível de Evidência | L5 |
| Situação no Mercado Brasileiro | Comercializado (registros ativos: 1 de 1) |
| Número de Registros | 1 (ativos: 1) |
| Decisão Recomendada | Hold |

## Por que Esta Previsão é Razoável?

Segundo o ChEMBL (EMBL-EBI), o mecanismo de ação registrado para Tiopental Sodium é (tradução não oficial): “Receptor GABA-A; modulador alostérico positivo de canal aniônico”. Texto original em inglês: "GABA-A receptor; anion channel positive allosteric modulator" ([ChEMBL CHEMBL738 (thiopental sodium): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL738), CC BY-SA 3.0; acessado em 2026-12-21). Segundo o conhecimento farmacológico geral, o tiopental é um barbitúrico que potencializa a inibição mediada pelo receptor GABA-A e produz depressão do sistema nervoso central, o que explica seu uso em anestesia.

Não existe uma ligação mecanística estabelecida entre essa ação e as vias implicadas na tricotilomania, como o treinamento de reversão de hábito e as vias glutamatérgicas e serotoninérgicas. A pontuação alta do TxGNN é, portanto, um sinal computacional que ainda não encontra respaldo biológico ou clínico nos dados disponíveis.

Por isso, a previsão deve ser vista como uma hipótese exploratória. Um anestésico de indução, de uso hospitalar e injetável, também seria pouco prático para uma condição crônica como a tricotilomania.

## Evidências de Ensaios Clínicos

Atualmente não há ensaios clínicos relacionados registrados.

## Evidências da Literatura

Atualmente não há literatura relacionada a esta indicação prevista.

## Informações de Comercialização no Brasil

<!-- licenses:begin -->

| Registro | Produto | Situação |
|------|------|------|
| 102980094 | THIOPENTAX | Ativo |

<!-- licenses:end -->

<!-- review:begin br-lf-20261225-tiopental_sodium-1 -->

## Resumo dos fatos dos registros no Brasil

Esta tabela é gerada pelo programa a partir dos dados abertos de medicamentos da ANVISA usados neste relatório. Os dados de Tiopental Sodium têm 1 registros: 1 vigentes e 0 cancelados. Os números da tabela contam apenas os registros vigentes, e o texto da coluna de itens é transcrito da ANVISA, sem tradução.

| Categoria | Item (como consta na ANVISA) | Registros vigentes |
|------|------|------|
| Classe terapêutica | ANESTESICOS GERAIS INJETAVEIS | 1 |

Fonte: dados abertos de medicamentos da ANVISA, conforme os dados usados neste relatório; contagem sobre os 1 registros vigentes. O programa recalcula esta tabela sempre que os dados de registro mudam. Consultado em 2026-12-25.

<!-- review:end br-lf-20261225-tiopental_sodium-1 -->

## Considerações de Segurança

Consulte a bula para informações de segurança.

## Conclusão e Próximos Passos

**Decisão: Hold**

**Justificativa:**
A previsão para tricotilomania não tem nenhum ensaio clínico ou publicação de apoio, e o mecanismo do fármaco (depressão do SNC via GABA-A) não se relaciona de forma plausível com a fisiopatologia da condição. O nível de evidência é L5.

**Para prosseguir, é necessário:**
- Obter e analisar a bula aprovada pela ANVISA (advertências e contraindicações), etapa de segurança ainda pendente
- Complementar os dados de mecanismo de ação a partir de fontes como o DrugBank
- Realizar estudos pré-clínicos que sustentem uma hipótese mecanística para tricotilomania
- Avaliar a viabilidade da via de administração, já que o fármaco é injetável e de uso anestésico

<!-- review:begin log -->

## Registro de verificação

Abaixo está o registro de verificação desta página: afirmações conferidas com os dados oficiais de registro (dados abertos de medicamentos da ANVISA). As correções se limitam a fatos básicos; as previsões do modelo, os níveis de evidência e as conclusões não foram reescritos. A frase que dizia não haver dados sobre o mecanismo de ação foi substituída por um trecho da bula oficial ou da base de dados citada (com tradução não oficial).

| Data da verificação | Item | Ação | Fonte |
|------|------|------|------|
| 2026-12-21 | Frase “não há dados sobre o mecanismo de ação” substituída por trecho da base de dados ChEMBL | Frase sobre a falta de dados do mecanismo de ação substituída por um trecho com fonte | [ChEMBL CHEMBL738 (thiopental sodium): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL738) |
| 2026-12-21 | Frase “não há dados sobre o mecanismo de ação” substituída por trecho da base de dados ChEMBL | Frase sobre a falta de dados do mecanismo de ação substituída por um trecho com fonte | [ChEMBL CHEMBL738 (thiopental sodium): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL738) |
| 2026-12-25 | Resumo dos fatos dos registros da ANVISA no Brasil (contagem sobre 1 registros vigentes) | Seção com fontes acrescentada | [ANVISA — dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |

<!-- review:end log -->

## Aviso de isenção de responsabilidade

Este conteúdo é apenas para fins de pesquisa e não constitui aconselhamento médico.
É necessária validação clínica antes de qualquer aplicação clínica.

---


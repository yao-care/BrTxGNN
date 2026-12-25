---
layout: default
title: Levofloxacin Hemihydrate
parent: Apenas Predição do Modelo (L5)
nav_order: 560
evidence_level: L5
indication_count: 9
drugbank_id: DB01137
monitor_inn: "Levofloxacin"
predicted_indications: ["punctate epithelial keratoconjunctivitis", "polyclonal hyperviscosity syndrome", "hyperamylasemia", "congenital analbuminemia", "blood group incompatibility", "premalignant hematological system disease", "monoclonal gammopathy", "hematological disease associated with an acquired peripheral neuropathy", "congenital hematological disorder"]
last_modified_at: 2026-12-22
description: "Levofloxacin Hemihydrate: nova indicação prevista, Punctate epithelial keratoconjunctivitis (nível de evidência L5). Indicação original: ANTIBIOTICOS SISTEMICOS SIMPLES"
---

# Levofloxacin Hemihydrate
{: .fs-9 }

Nível de evidência: **L5** | Indicações previstas: **9** 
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

## Levofloxacin Hemihydrate: Punctate epithelial keratoconjunctivitis
{: .text-alpha }

## Resumo em Uma Frase

Levofloxacin Hemihydrate é a forma de sal hemihidratada da levofloxacina, antibiótico da classe das fluoroquinolonas amplamente utilizado no tratamento de infecções bacterianas graves.
O modelo TxGNN **não gerou nenhuma predição de reposicionamento** para este fármaco nesta análise, impossibilitando a avaliação de novas indicações terapêuticas.
Há **0 ensaios clínicos** e **0 publicações** vinculados a candidatos de reposicionamento neste Evidence Pack — a análise está bloqueada por ausência de dados.

---

## Visão Geral Rápida

| Item | Conteúdo |
|------|------|
| Indicação Original | ANTIBIOTICOS SISTEMICOS SIMPLES |
| Nova Indicação Prevista | Punctate epithelial keratoconjunctivitis |
| Pontuação de Previsão TxGNN | 0.9992 |
| Nível de Evidência | L5 (ausência de estudos vinculados) |
| Situação no Mercado Brasileiro | Comercializado (registros ativos: pelo menos 18) |
| Número de Registros | pelo menos 20 |
| Decisão Recomendada | **Hold** |

---

## Por que Não Há Predição Disponível?

A ausência de predições TxGNN para este fármaco decorre de dois fatores identificados no pipeline:

**1. Falta de mapeamento para o DrugBank ID.** A consulta ao DrugBank retornou 1 resultado (`result_count: 1`), mas o `drugbank_id` não foi preenchido no Evidence Pack. Sem o DrugBank ID, o modelo TxGNN não consegue posicionar o fármaco no grafo de conhecimento (Knowledge Graph) e, portanto, não gera predições de reposicionamento.

**2. Formulação específica não encontrada na ANVISA.** A busca pela forma exata "LEVOFLOXACIN HEMIHYDRATE" não retornou registros no banco regulatório brasileiro (`result_count: 0`). É provável que os registros existam sob o nome "LEVOFLOXACINA" (sem especificação do sal hemihydrate), o que pode ter impedido o correto mapeamento regulatório e a extração da indicação original.

Ressalta-se que a levofloxacina em outras formulações é um antibiótico fluoroquinolônico de amplo espectro com aplicações clínicas bem estabelecidas — a ausência de predições não reflete ausência de relevância clínica, mas sim uma lacuna de dados no pipeline de ingestão.

---

## Informações de Comercialização no Brasil

<!-- licenses:begin -->

| Registro | Produto | Situação |
|------|------|------|
| 100431262 | LEVOFLOXACINO HEMI-HIDRATADO | Ativo |
| 100431551 | TAMIRAM | Ativo |
| 101180617 | LEVOXIN | Ativo |
| 102350757 | LEVOFLOXACINO | Ativo |
| 102980589 | LEVOTAC | Ativo |
| 103110129 | LEVOFLOXACINO HEMI- HIDRATADO | Ativo |
| 103110153 | LEVOFLOXACINO HEMI-HIDRATADO | Ativo |
| 105350206 | LEVOFLOXACINO | Ativo |
| 105730453 | LIVEPAX | Ativo |
| 105730656 | LEVOFLOXACINO | Ativo |
| 123520086 | LEVOFLOXACINO | Ativo |
| 135690728 | TAVAFLOX | Ativo |
| 135690736 | TAVAFLOX | Ativo |
| 154230364 | LEVOFLOXACINO | Ativo |
| 155840617 | LEVOFLOXACINO | Ativo |
| 156510030 | LEVOFLOXACINO | Ativo |
| 167730608 | LEVOFLOXACINO HEMI-HIDRATADO | Ativo |
| 167730609 | TAVAGRAN | Ativo |
| 100681128 | LEVOFLOXACINO | Cancelado |
| 118190407 | LEVOFLOXACINO | Cancelado |

Os dados contêm apenas parte dos registros; a lista pode estar incompleta.

<!-- licenses:end -->

<!-- review:begin br-lf-20261225-levofloxacin_hemihydrate-1 -->

## Resumo dos fatos dos registros no Brasil

Esta tabela é gerada pelo programa a partir dos dados abertos de medicamentos da ANVISA usados neste relatório. Os dados de Levofloxacin Hemihydrate têm 20 registros: 18 vigentes e 2 cancelados. Os números da tabela contam apenas os registros vigentes, e o texto da coluna de itens é transcrito da ANVISA, sem tradução.

| Categoria | Item (como consta na ANVISA) | Registros vigentes |
|------|------|------|
| Classe terapêutica | ANTIBIOTICOS SISTEMICOS SIMPLES | 18 |

Fonte: dados abertos de medicamentos da ANVISA, conforme os dados usados neste relatório; contagem sobre os 18 registros vigentes. O programa recalcula esta tabela sempre que os dados de registro mudam. Consultado em 2026-12-25.

<!-- review:end br-lf-20261225-levofloxacin_hemihydrate-1 -->

## Considerações de Segurança

Consulte a bula para informações de segurança.

---

## Conclusão e Próximos Passos

**Decisão: Hold**

**Justificativa:**
Sem predições TxGNN e sem indicação original mapeada, não há base analítica para avançar com avaliação de reposicionamento. O problema é de ingestão de dados, não de ausência de potencial terapêutico do fármaco.

**Para prosseguir, é necessário:**
- **[Crítico]** Repetir a busca regulatória usando o nome simplificado `LEVOFLOXACINA` (sem especificação do sal) para recuperar os registros ANVISA e as indicações aprovadas
- **[Crítico]** Preencher o `drugbank_id` a partir do resultado já obtido na consulta DrugBank (`result_count: 1`), permitindo que o TxGNN posicione o fármaco no KG e gere predições
- **[Alto]** Consultar a bula disponível na ANVISA para preencher os dados de segurança (advertências, contraindicações, interações medicamentosas)

<!-- review:begin log -->

## Registro de verificação

Abaixo está o registro de verificação desta página: afirmações conferidas com os dados oficiais de registro (dados abertos de medicamentos da ANVISA). As correções se limitam a fatos básicos; as previsões do modelo, os níveis de evidência e as conclusões não foram reescritos.

| Data da verificação | Item | Ação | Fonte |
|------|------|------|------|
| 2026-12-25 | Resumo dos fatos dos registros da ANVISA no Brasil (contagem sobre 18 registros vigentes) | Seção com fontes acrescentada | [ANVISA — dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |

<!-- review:end log -->

## Aviso de isenção de responsabilidade

Este conteúdo é apenas para fins de pesquisa e não constitui aconselhamento médico.
É necessária validação clínica antes de qualquer aplicação clínica.

---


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

<!-- review:begin br-lt-20261225-levofloxacin_hemihydrate-1 -->

## Ensaios clínicos registrados no Brasil

Esta tabela lista os ensaios clínicos intervencionais registrados no ClinicalTrials.gov que indicam Levofloxacin Hemihydrate como intervenção estudada e que têm pelo menos um centro de pesquisa no Brasil. Ela não é a mesma coisa que a seção “Evidências de Ensaios Clínicos” desta página: aquela seção trata dos ensaios das indicações previstas pelo modelo, sem filtro de país, enquanto esta tabela responde se o medicamento tem ensaios registrados no Brasil. Os títulos dos ensaios e os nomes dos centros são transcritos do registro e não foram traduzidos. O registro de um ensaio não é evidência de que o medicamento funcione para aquela indicação e não altera o nível de evidência nem a recomendação desta página.

| Número de registro | Título do ensaio | Fase | Situação | Participantes | Centro de pesquisa no Brasil | Período |
|------|------|------|------|------|------|------|
| [NCT06498414](https://clinicaltrials.gov/study/NCT06498414) | Shorter and Safer Treatment Regimens for Latent TB | Phase 2/3 | Recruiting | 1800 | Manaus | 2025-06-10 – 2029-06-01 |
| [NCT01345929](https://clinicaltrials.gov/study/NCT01345929) | Study Comparing the Safety and Efficacy of Intravenous CXA-201 and Intravenous Levofloxacin in Complicated Urinary Tract Infection, Including Pyelonep… | Phase 3 | Completed | 558 | Belo Horizonte · Porto Alegre · Joinville e mais 4 | 2011-06-20 – 2013-09-04 |
| [NCT00644449](https://clinicaltrials.gov/study/NCT00644449) | A Multicenter, Randomized, Double-Blind, Double-Dummy Trial of Azithromycin SR Compared With Levofloxacin for the Treatment of Acute Symptoms of Chron… | Phase 3 | Completed | 551 | Pfizer Investigational Site | 2003-01 – 2004-03 |
| [NCT02166476](https://clinicaltrials.gov/study/NCT02166476) | Efficacy/Safety of Meropenem-Vaborbactam Compared to Piperacillin-Tazobactam in Adults With cUTI and AP | Phase 3 | Completed | 550 | São José do Rio Preto · Belo Horizonte · Campinas e mais 2 | 2014-11-20 – 2016-04-28 |
| [NCT00396084](https://clinicaltrials.gov/study/NCT00396084) | Early Bactericidal Activity of Linezolid, Gatifloxacin, Levofloxacin, Isoniazid (INH) and Moxifloxacin in HIV Negative Adults With Initial Episodes of… | Phase 1/2 | Completed | 70 | Universidade Federal do Espirito Santo - Duke Hubert-Yeargan Center | 2004-02-10 – 2007-12-28 |

Fonte: ClinicalTrials.gov (filtro AREA[LocationCountry]Brazil AND AREA[StudyType]INTERVENTIONAL); 5 registros encontrados, 5 exibidos, em ordem de fase e número de participantes. Consultado em 2026-12-25.

<!-- review:end br-lt-20261225-levofloxacin_hemihydrate-1 -->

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

Esta tabela é gerada pelo programa a partir dos dados abertos de medicamentos da ANVISA usados neste relatório. Os dados de Levofloxacin Hemihydrate têm 20 registros: 18 vigente(s) e 2 cancelado(s). Os números da tabela contam apenas os registros vigentes, e o texto da coluna de itens é transcrito da ANVISA, sem tradução.

| Categoria | Item (como consta na ANVISA) | Registros vigentes |
|------|------|------|
| Classe terapêutica | ANTIBIOTICOS SISTEMICOS SIMPLES | 18 |

Fonte: dados abertos de medicamentos da ANVISA, conforme os dados usados neste relatório; contagem sobre 18 registros vigentes. O programa recalcula esta tabela sempre que os dados de registro mudam. Consultado em 2026-12-25.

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
| 2026-12-25 | Ensaios registrados no Brasil: 5 (selecionados no ClinicalTrials.gov pelo país do centro de pesquisa) | Seção com fontes acrescentada | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Aviso de isenção de responsabilidade

Este conteúdo é apenas para fins de pesquisa e não constitui aconselhamento médico.
É necessária validação clínica antes de qualquer aplicação clínica.

---


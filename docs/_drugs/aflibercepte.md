---
layout: default
title: Aflibercepte
parent: Apenas Predição do Modelo (L5)
nav_order: 31
evidence_level: L5
indication_count: 1
drugbank_id: DB08885
monitor_inn: "Aflibercept"
predicted_indications: ["esotropia"]
last_modified_at: 2026-11-24
description: "Aflibercepte: nova indicação prevista, Esotropia (nível de evidência L5). No Brasil, registros na ANVISA: 6 (ativos: 5)"
---

# Aflibercepte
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

## Aflibercepte: Esotropia
{: .text-alpha }

## Resumo em Uma Frase

Aflibercepte é uma proteína de fusão recombinante que age como "armadilha" de fatores de crescimento vasculares (VEGF-A, VEGF-B e PlGF).
O modelo TxGNN prevê que pode ser eficaz para **Esotropia (esotropia)**, mas atualmente há **0 ensaios clínicos** e **0 publicações** apoiando esta direção; trata-se apenas de uma previsão do modelo.

## Visão Geral Rápida

| Item | Conteúdo |
|------|------|
| Indicação Original | Não consta nos dados locais |
| Nova Indicação Prevista | Esotropia |
| Pontuação de Previsão TxGNN | 0.9938 |
| Nível de Evidência | L5 |
| Situação no Mercado Brasileiro | Comercializado (registros ativos: 5 de 6) |
| Número de Registros | 6 (ativos: 5) |
| Decisão Recomendada | Hold |

## Por que Esta Previsão é Razoável?

Segundo a seção “Mechanism of Action” da bula aprovada pela FDA dos EUA (Prescribing Information) para Aflibercepte (tradução não oficial): “O fator de crescimento endotelial vascular A (VEGF-A) e o fator de crescimento placentário (PlGF) são membros da família VEGF de fatores angiogênicos que podem atuar como fatores mitogênicos, quimiotáticos e de permeabilidade vascular para as células endoteliais. O VEGF atua por meio de dois receptores tirosina-quinase, VEGFR-1 e VEGFR-2, presentes na superfície das células endoteliais. […] Os produtos à base de aflibercepte atuam como um receptor solúvel chamariz que se liga ao VEGF-A e ao PlGF e, desse modo, pode inibir a ligação e a ativação desses receptores cognatos de VEGF.” Texto original em inglês: "Vascular endothelial growth factor-A (VEGF-A) and placental growth factor (PlGF) are members of the VEGF family of angiogenic factors that can act as mitogenic, chemotactic, and vascular permeability factors for endothelial cells. VEGF acts via two receptor tyrosine kinases, VEGFR-1 and VEGFR-2, present on the surface of endothelial cells. […] Aflibercept products act as a soluble decoy receptor that binds VEGF - A and PlGF, and thereby can inhibit the binding and activation of these cognate VEGF receptors." ([DailyMed: Pavblu (aflibercept-ayyh) prescribing information, Amgen, Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=c61062f3-80ec-4a20-8c28-46e468592a06), versão de 2026-10-29; acessado em 2026-11-19). Segundo informações conhecidas, o aflibercepte se liga ao VEGF-A, ao VEGF-B e ao fator de crescimento placentário (PlGF), impedindo que estimulem a formação e a permeabilidade de vasos sanguíneos. É usado em doenças vasculares da retina.

A esotropia é um desvio do alinhamento ocular, causado sobretudo por fatores neuromusculares, refrativos ou de desenvolvimento sensorial. Não há, nos dados compilados, uma via mecanística que ligue a inibição do VEGF à esotropia. Uma ligação plausível, mas não verificada, seria indireta: doenças vasculares da retina (como a retinopatia da prematuridade) e déficits sensoriais podem se associar a estrabismo. Assim, o sinal do modelo pode refletir comorbidade ou proximidade nos dados de treinamento, e não um efeito terapêutico.

Apesar da pontuação alta, a injeção intraocular de anti-VEGF não é um tratamento estabelecido para esotropia. A previsão deve ser tratada como hipótese, sem suporte clínico até o momento.

<!-- review:begin br-lt-20261225-aflibercepte-1 -->

## Ensaios clínicos registrados no Brasil

Esta tabela lista os ensaios clínicos intervencionais registrados no ClinicalTrials.gov que indicam Aflibercepte como intervenção estudada e que têm pelo menos um centro de pesquisa no Brasil. Ela não é a mesma coisa que a seção “Evidências de Ensaios Clínicos” desta página: aquela seção trata dos ensaios das indicações previstas pelo modelo, sem filtro de país, enquanto esta tabela responde se o medicamento tem ensaios registrados no Brasil. Os títulos dos ensaios e os nomes dos centros são transcritos do registro e não foram traduzidos. O registro de um ensaio não é evidência de que o medicamento funcione para aquela indicação e não altera o nível de evidência nem a recomendação desta página.

| Número de registro | Título do ensaio | Fase | Situação | Participantes | Centro de pesquisa no Brasil | Período |
|------|------|------|------|------|------|------|
| [NCT02033018](https://clinicaltrials.gov/study/NCT02033018) | Aflibercept Intravitreal Injection for Myopic Choroidal Neovascularization | Phase 4 | Unknown | 20 | Instituto de Olhos de Goiania | 2013-10 – 2014-11 |
| [NCT00637377](https://clinicaltrials.gov/study/NCT00637377) | Vascular Endothelial Growth Factor (VEGF) Trap-Eye: Investigation of Efficacy and Safety in Wet Age-Related Macular Degeneration (AMD) | Phase 3 | Completed | 1240 | Ribeirão Preto · São Paulo · Minas Gerais | 2008-04 – 2011-08 |
| [NCT00561470](https://clinicaltrials.gov/study/NCT00561470) | Aflibercept Versus Placebo in Combination With Irinotecan and 5-FU in the Treatment of Patients With Metastatic Colorectal Cancer After Failure of an… | Phase 3 | Completed | 1226 | Sanofi-Aventis Investigational Site Number 076004 · Sanofi-Aventis Investigational Site Number 076005 · Sanofi-Aventis Investigational Site Number 076002 e mais 5 | 2007-11 – 2012-06 |
| [NCT00519285](https://clinicaltrials.gov/study/NCT00519285) | Aflibercept in Combination With Docetaxel in Metastatic Androgen Independent Prostate Cancer | Phase 3 | Completed | 1224 | Sanofi-Aventis Administrative Office | 2007-08 – 2012-04 |
| [NCT07705607](https://clinicaltrials.gov/study/NCT07705607) | A Clinical Trial of MK-8748 Compared to Aflibercept in Participants With Diabetic Macular Edema (MK-8748-005) | Phase 3 | Recruiting | 1104 | Instituto Lavinsky de Oftalmologia ( Site 0505) · Centro Brasileiro de Pesquisa Clinica Blumenau ( Site 0506) · Retina Clinic ( Site 0510) | 2026-09-25 – 2029-11-30 |
| [NCT04757636](https://clinicaltrials.gov/study/NCT04757636) | OPT-302 With Aflibercept in Neovascular Age-related Macular Degeneration (nAMD) | Phase 3 | Terminated | 998 | COAST Investigational Site | 2021-03-12 – 2025-03-31 |
| [NCT07496567](https://clinicaltrials.gov/study/NCT07496567) | A Clinical Trial of EYE201/MK-8748 in People With Macular Degeneration (MK-8748-003) | Phase 2/3 | Recruiting | 960 | Retina Prime · Retinapro · Centro de Ensino e Pesquisa do Instituto de Visao e mais 11 | 2026-04-15 – 2028-07-31 |
| [NCT03622593](https://clinicaltrials.gov/study/NCT03622593) | A Study to Evaluate the Efficacy and Safety of Faricimab (RO6867461) in Participants With Diabetic Macular Edema | Phase 3 | Completed | 951 | Hospital de Olhos de Aparecida - HOA · Centro Brasileiro de Cirurgia · Hospital das Clinicas - UFRGS e mais 6 | 2018-10-09 – 2023-05-31 |
| [NCT00532155](https://clinicaltrials.gov/study/NCT00532155) | A Study of Aflibercept Versus Placebo in Patients With Second-Line Docetaxel for Locally Advanced or Metastatic Non-Small-Cell Lung Cancer | Phase 3 | Completed | 913 | Sanofi-Aventis Administrative Office | 2007-09 – 2011-10 |
| [NCT01571284](https://clinicaltrials.gov/study/NCT01571284) | Safety and Quality of Life Study of Aflibercept in Patients With Metastatic Colorectal Cancer Previously Treated With an Oxaliplatin-Based Regimen | Phase 3 | Completed | 781 | Investigational Site Number 008 · Investigational Site Number 009 · Investigational Site Number 012 e mais 8 | 2012-05-30 – 2017-01-31 |
| [NCT04740931](https://clinicaltrials.gov/study/NCT04740931) | A Study to Evaluate the Efficacy and Safety of Faricimab in Participants With Macular Edema Secondary to Central Retinal or Hemiretinal Vein Occlusion | Phase 3 | Completed | 729 | Hospital de Olhos de Aparecida - HOA · Hospital das Clinicas - UFRGS · Botelho Hospital da Visao e mais 2 | 2021-03-02 – 2023-07-12 |
| [NCT03823300](https://clinicaltrials.gov/study/NCT03823300) | A Study to Evaluate the Efficacy and Safety of Faricimab in Participants With Neovascular Age-Related Macular Degeneration (LUCERNE) | Phase 3 | Completed | 658 | Hospital de Olhos de Aparecida - HOA · Universidade Federal de Sao Paulo - UNIFESP*X | 2019-03-11 – 2022-01-07 |

Fonte: ClinicalTrials.gov (filtro AREA[LocationCountry]Brazil AND AREA[StudyType]INTERVENTIONAL); 20 registros encontrados, 12 exibidos, em ordem de fase e número de participantes. Consultado em 2026-12-25.

<!-- review:end br-lt-20261225-aflibercepte-1 -->

## Informações de Comercialização no Brasil

<!-- licenses:begin -->

| Registro | Produto | Empresa detentora | Situação |
|------|------|------|------|
| 102440027 | PAVBLU | AMGEN BIOTECNOLOGIA DO BRASIL LTDA. | Ativo |
| 116640011 | YESAFILI | BIOCON BIOLOGICS DO BRASIL LTDA | Ativo |
| 170560097 | EYLIA | BAYER S.A. | Ativo |
| 183260338 | ZALTRAP | SANOFI MEDLEY FARMACÊUTICA LTDA. | Ativo |
| 192160007 | EYDENZELT | CELLTRION HEALTHCARE DISTRIBUICAO DE PRODUTOS FARM | Ativo |
| 113001148 | ZALTRAP | SANOFI-AVENTIS FARMACÊUTICA LTDA | Cancelado |

<!-- licenses:end -->

A tabela acima traz os registros do medicamento nos dados (situação e números atualizados no resumo rápido), entre eles (um registro antigo do ZALTRAP).

<!-- review:begin br-lic-20261124b-aflibercepte-1 -->

> **Correção de verificação (2026-11-24)**: Texto original: “(um registro antigo do ZALTRAP, omitido da tabela acima)” Removido: a frase descrevia quantos registros a tabela antiga mostrava; a tabela de registros desta seção agora é gerada por programa a partir dos dados abertos de medicamentos da ANVISA (os ativos primeiro), e os números atualizados estão no resumo rápido. Fonte: [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv).

<!-- review:end br-lic-20261124b-aflibercepte-1 -->

<!-- review:begin br-lic-20261201s-aflibercepte-1 -->

> **Correção de verificação (2026-12-01)**: Texto original: “Há 6 registros no total, dos quais 5 estão válidos e 1 cancelado” Removidos números ou situação fixos dos registros (revisão de 2026-12-01): mudam com os dados semanais da ANVISA; os números e a situação atualizados estão no resumo rápido e na tabela de registros da seção de comercialização. Fonte: [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv).

<!-- review:end br-lic-20261201s-aflibercepte-1 -->

<!-- review:begin br-lf-20261225-aflibercepte-1 -->

## Resumo dos fatos dos registros no Brasil

Esta tabela é gerada pelo programa a partir dos dados abertos de medicamentos da ANVISA usados neste relatório. Os dados de Aflibercepte têm 6 registros: 5 vigente(s) e 1 cancelado(s). Os números da tabela contam apenas os registros vigentes, e o texto da coluna de itens é transcrito da ANVISA, sem tradução.

| Categoria | Item (como consta na ANVISA) | Registros vigentes |
|------|------|------|
| Classe terapêutica | OUTROS MEDICAMENTOS COM ACAO NO APARELHO VISUAL | 3 |
| Classe terapêutica | OUTROS ANTINEOPLASICOS | 1 |
| Classe terapêutica | AGENTES ANTINEOVASCULARIZAÇÃO | 1 |
| Categoria regulatória | Biológico | 5 |
| Composição | Monofármaco | 5 |
| Empresa detentora | 18774815000193 - AMGEN BIOTECNOLOGIA DO BRASIL LTDA. | 1 |
| Empresa detentora | 38108988000180 - BIOCON BIOLOGICS DO BRASIL LTDA | 1 |
| Empresa detentora | 18459628000115 - BAYER S.A. | 1 |
| Empresa detentora | 10588595001092 - SANOFI MEDLEY FARMACÊUTICA LTDA. | 1 |
| Empresa detentora | 05452889000161 - CELLTRION HEALTHCARE DISTRIBUICAO DE PRODUTOS FARMACEUTICOS DOS | 1 |

Fonte: dados abertos de medicamentos da ANVISA, conforme os dados usados neste relatório; contagem sobre 5 registros vigentes. O programa recalcula esta tabela sempre que os dados de registro mudam. Consultado em 2026-12-25.

<!-- review:end br-lf-20261225-aflibercepte-1 -->

## Considerações de Segurança

Consulte a bula para informações de segurança.

## Conclusão e Próximos Passos

**Decisão: Hold**

**Justificativa:**
- Não há ensaios clínicos nem publicações sobre aflibercepte em esotropia, e não há mecanismo plausível que sustente a previsão. O nível de evidência é L5, apesar da pontuação alta do modelo.

**Para prosseguir, é necessário:**
- Obter e analisar as bulas na ANVISA (advertências e contraindicações), hoje ausentes.
- Complementar os dados de mecanismo de ação (por exemplo, via DrugBank).
- Revisão de literatura e de registros de ensaios para verificar se há qualquer relato de anti-VEGF em estrabismo/esotropia.
- Avaliar a via de administração (intravítrea) e sua compatibilidade com a nova indicação, ainda pendente.
- Estudos pré-clínicos ou mecanísticos que justifiquem uma hipótese biológica antes de qualquer investimento clínico.

<!-- review:begin log -->

## Registro de verificação

Abaixo está o registro de verificação desta página: afirmações conferidas com os dados oficiais de registro (dados abertos de medicamentos da ANVISA). As correções se limitam a fatos básicos; as previsões do modelo, os níveis de evidência e as conclusões não foram reescritos. A frase que dizia não haver dados sobre o mecanismo de ação foi substituída por um trecho da bula oficial ou da base de dados citada (com tradução não oficial).

| Data da verificação | Item | Ação | Fonte |
|------|------|------|------|
| 2026-11-06 | Removido: “Aflibercepte (AFLIBERCEPTE) é um fármaco atualmente comercializado no Brasil com 4 registros ativos na ANVISA” | Não aparece mais após a regeneração do relatório (2026-11-16: o relatório foi regenerado em novembro de 2026 e não contém mais esta afirmação; antes: Corrigido) | [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-11-19 | Frase “não há dados sobre o mecanismo de ação” substituída por trecho da bula dos EUA | Frase sobre a falta de dados do mecanismo de ação substituída por um trecho com fonte | [DailyMed: Pavblu (aflibercept-ayyh) prescribing information, Amgen, Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=c61062f3-80ec-4a20-8c28-46e468592a06) |
| 2026-11-24 | “(um registro antigo do ZALTRAP, omitido da tabela acima)” → “(um registro antigo do ZALTRAP)” | Corrigido | [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-12-01 | „Há 6 registros no total, dos quais 5 estão válidos e 1 cancelado“ → „A tabela acima traz os registros do medicamento nos dados (situação e números atualizados “ | Corrigido | [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-12-25 | Resumo dos fatos dos registros da ANVISA no Brasil (contagem sobre 5 registros vigentes) | Seção com fontes acrescentada | [ANVISA — dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-12-25 | Ensaios registrados no Brasil: 12 (selecionados no ClinicalTrials.gov pelo país do centro de pesquisa) | Seção com fontes acrescentada | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Aviso de isenção de responsabilidade

Este conteúdo é apenas para fins de pesquisa e não constitui aconselhamento médico.
É necessária validação clínica antes de qualquer aplicação clínica.

---


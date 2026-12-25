---
layout: default
title: Tiotropium Bromide
parent: Apenas Predição do Modelo (L5)
nav_order: 936
evidence_level: L5
indication_count: 4
drugbank_id: DB01409
monitor_inn: "Tiotropium"
predicted_indications: ["respiratory malformation", "Rienhoff syndrome", "hyperlucent lung", "tracheal stenosis"]
last_modified_at: 2026-12-22
description: "Tiotropium Bromide: nova indicação prevista, Malformação respiratória (respiratory malformation) (nível de evidência L5). Indicação original: BRONCODILATADORES"
---

# Tiotropium Bromide
{: .fs-9 }

Nível de evidência: **L5** | Indicações previstas: **4** 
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

## Tiotropium Bromide: Malformação respiratória (respiratory malformation)
{: .text-alpha }

## Resumo em Uma Frase

Tiotropium Bromide é um broncodilatador anticolinérgico de longa duração, com registros locais no Brasil.
O modelo TxGNN prevê que pode ser eficaz para **Malformação respiratória (respiratory malformation)**, mas as evidências são fracas: há **3 ensaios clínicos** e **5 publicações** vinculados, nenhum deles estudando diretamente essa doença.

## Visão Geral Rápida

| Item | Conteúdo |
|------|------|
| Indicação Original | BRONCODILATADORES |
| Nova Indicação Prevista | Malformação respiratória (respiratory malformation) |
| Pontuação de Previsão TxGNN | 0.9995 |
| Nível de Evidência | L5 |
| Situação no Mercado Brasileiro | Comercializado (registros ativos: 2 de 2) |
| Número de Registros | 2 (ativos: 2) |
| Decisão Recomendada | Hold |

## Por que Esta Previsão é Razoável?

Segundo a seção “Mechanism of Action” da bula aprovada pela FDA dos EUA (Prescribing Information) para Tiotropium Bromide (tradução não oficial): “O tiotrópio é um agente antimuscarínico de ação prolongada, frequentemente denominado anticolinérgico. Ele tem afinidade semelhante pelos subtipos de receptores muscarínicos, M 1 a M 5. Nas vias aéreas, exibe efeitos farmacológicos por meio da inibição dos receptores M 3 no músculo liso, levando à broncodilatação.” Texto original em inglês: "Tiotropium is a long-acting, antimuscarinic agent, which is often referred to as an anticholinergic. It has similar affinity to the subtypes of muscarinic receptors, M 1 to M 5. In the airways, it exhibits pharmacological effects through inhibition of M 3 -receptors at the smooth muscle leading to bronchodilation." ([DailyMed: Spiriva Handihaler (tiotropium bromide) prescribing information, Boehringer Ingelheim Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=820839ef-e53d-47e8-a3b9-d911ff92e6a9), versão de 2025-11-10; acessado em 2026-12-21). Pelo conhecimento farmacológico geral, o tiotrópio é um antagonista muscarínico de longa duração que provoca broncodilatação ao bloquear receptores M3 na musculatura lisa das vias aéreas.

Teoricamente, isso poderia aliviar a obstrução ao fluxo de ar secundária a anormalidades estruturais das vias aéreas ou da parede torácica. Qualquer benefício seria sintomático e indireto, sem modificar a doença de base.

A pontuação do modelo é alta (0,9995), mas não está sustentada por dados clínicos específicos da doença. Os ensaios e as publicações vinculados tratam de fibrose cística, DPOC ou outras doenças obstrutivas das vias aéreas, não de malformações respiratórias congênitas. Por isso, o nível de evidência é L5, e a previsão deve ser vista como hipótese.

## Evidências de Ensaios Clínicos

| Número do Ensaio | Fase | Status | Participantes | Principais Achados |
|---------|------|------|------|---------|
| [NCT02172534](https://clinicaltrials.gov/study/NCT02172534) | Phase 1 | Concluído | 113 | Segurança, tolerabilidade e farmacocinética de doses únicas e múltiplas (28 dias) de tiotrópio via Respimat® em pacientes com fibrose cística |
| [NCT01179347](https://clinicaltrials.gov/study/NCT01179347) | Phase 3 | Concluído | 464 | Ensaio controlado por placebo de eficácia em 12 semanas e segurança de tiotrópio 5 mcg via Respimat® em fibrose cística; população não é de malformação respiratória |
| [NCT00737100](https://clinicaltrials.gov/study/NCT00737100) | Phase 2 | Concluído | 510 | Duas doses de tiotrópio (2,5 e 5 mcg) vs placebo por 12 semanas, avaliando função pulmonar em fibrose cística |

Nenhum desses estudos incluiu pacientes com malformação respiratória; fornecem apenas informação geral de segurança e efeito broncodilatador.

## Evidências da Literatura

| PMID | Ano | Tipo | Periódico | Principais Achados |
|------|-----|------|------|---------|
| [31522031](https://pubmed.ncbi.nlm.nih.gov/31522031/) | 2019 | Estudo de fisiologia clínica | Respiratory Medicine | Desinsuflação pulmonar induzida por tiotrópio/olodaterol e respostas cardiocirculatórias ao exercício na DPOC |
| [26229457](https://pubmed.ncbi.nlm.nih.gov/26229457/) | 2015 | Revisão | Int J Chron Obstruct Pulmon Dis | Papel clínico da broncodilatação dupla (indacaterol-glicopirrônio) na DPOC |
| [22608352](https://pubmed.ncbi.nlm.nih.gov/22608352/) | 2012 | Observacional (mecanístico) | Respiratory Medicine | Batimento ciliar nasal reduzido em indivíduos com DPOC |
| [33787023](https://pubmed.ncbi.nlm.nih.gov/33787023/) | 2021 | Relato de caso | Rev Fac Cienc Med (Córdoba) | COVID-19 em paciente jovem com pectus excavatum, condição que altera a função pulmonar |
| [40850565](https://pubmed.ncbi.nlm.nih.gov/40850565/) | 2025 | Pré-clínico/mecanístico | Chem Biol Interact | Mecanismos da disfunção ventilatória em camundongos expostos a agente neurotóxico organofosforado |

<!-- review:begin br-lt-20261225-tiotropium_bromide-1 -->

## Ensaios clínicos registrados no Brasil

Esta tabela lista os ensaios clínicos intervencionais registrados no ClinicalTrials.gov que indicam Tiotropium Bromide como intervenção estudada e que têm pelo menos um centro de pesquisa no Brasil. Ela não é a mesma coisa que a seção “Evidências de Ensaios Clínicos” desta página: aquela seção trata dos ensaios das indicações previstas pelo modelo, sem filtro de país, enquanto esta tabela responde se o medicamento tem ensaios registrados no Brasil. Os títulos dos ensaios e os nomes dos centros são transcritos do registro e não foram traduzidos. O registro de um ensaio não é evidência de que o medicamento funcione para aquela indicação e não altera o nível de evidência nem a recomendação desta página.

| Número de registro | Título do ensaio | Fase | Situação | Participantes | Centro de pesquisa no Brasil | Período |
|------|------|------|------|------|------|------|
| [NCT00975195](https://clinicaltrials.gov/study/NCT00975195) | Inhaled Corticosteroid Withdrawal in Patients With Chronic Obstructive Pulmonary Disease | Phase 4 | Completed | 2488 | 352.2046.55002 Boehringer Ingelheim Investigational Site · 352.2046.55005 Boehringer Ingelheim Investigational Site · 352.2046.55001 Boehringer Ingelheim Investigational Site e mais 2 | 2009-02 – 2013-07 |
| [NCT00525512](https://clinicaltrials.gov/study/NCT00525512) | Tiotropium In Exercise | Phase 4 | Completed | 519 | 205.368.55003 Boehringer Ingelheim Investigational Site · 205.368.55004 Boehringer Ingelheim Investigational Site · 205.368.55002 Boehringer Ingelheim Investigational Site | 2007-08 |
| [NCT01727024](https://clinicaltrials.gov/study/NCT01727024) | Study Evaluating Preference, Satisfaction And Correct Use Of Inhalers In COPD Patients | Phase 4 | Completed | 140 | Novartis Investigative Site | 2013-04 – 2015-11 |
| [NCT00680056](https://clinicaltrials.gov/study/NCT00680056) | Add-on Effects of Tiotropium Over Formoterol in Exercise Tolerance on Chronic Obstructive Pulmonary Disease Patients | Phase 4 | Completed | 33 | Pulmonary Function and Clinical Exercise Physiology Unit (SEFICE) | 2007-11 – 2009-01 |
| [NCT01693003](https://clinicaltrials.gov/study/NCT01693003) | Indacaterol Versus Tiotropium on Dynamic Hyperinflation in COPD | Phase 4 | Completed | 20 | Pavilhão Pereira Filho | 2013-03 – 2013-10 |
| [NCT01126437](https://clinicaltrials.gov/study/NCT01126437) | Comparison of Tiotropium in the HandiHaler Versus the Respimat in Chronic Obstructive Pulmonary Disease | Phase 3 | Completed | 17183 | 205.452.55005 Boehringer Ingelheim Investigational Site · 205.452.55010 Boehringer Ingelheim Investigational Site · 205.452.55001 Boehringer Ingelheim Investigational Site e mais 8 | 2010-05 – 2013-05 |
| [NCT02296138](https://clinicaltrials.gov/study/NCT02296138) | Comparing the Efficacy of Tiotropium + Olodaterol (5/5 µg) Fixed Dose Combination (FDC) Over Tiotropium 5µg in Reducing Moderate to Severe Exacerbatio… | Phase 3 | Completed | 7903 | 1237.19.55007 Boehringer Ingelheim Investigational Site · 1237.19.55013 Boehringer Ingelheim Investigational Site · 1237.19.55011 Boehringer Ingelheim Investigational Site e mais 9 | 2015-01-13 – 2017-03-29 |
| [NCT00144339](https://clinicaltrials.gov/study/NCT00144339) | Evaluation of the Long- Term Effects of Spiriva on Lung Function in COPD Patients | Phase 3 | Completed | 5993 | 205.235.510 Servico de Pneumologia · 205.235.508 · 205.235.501 e mais 11 | 2002-12 |
| [NCT00387088](https://clinicaltrials.gov/study/NCT00387088) | Tiotropium / Respimat One Year Study in COPD. | Phase 3 | Completed | 3991 | 205.372.55012 Universidade Federal de Santa Catarina · 205.372.55009 Hospital das Clínicas de Goiânia · 205.372.55005 Hospital Geral Otávio de Freitas e mais 3 | 2006-09 |
| [NCT00845728](https://clinicaltrials.gov/study/NCT00845728) | Exacerbation Study | Phase 3 | Completed | 3439 | Novartis Investigative Site | 2009-03 – 2012-07 |
| [NCT01431287](https://clinicaltrials.gov/study/NCT01431287) | Tiotropium +Olodaterol Fixed Dose Combination (FDC) Versus Tiotropium and Olodaterol in Chronic Obstructive Pulmonary Disease (COPD) | Phase 3 | Completed | 2539 | 1237.6.55013 Boehringer Ingelheim Investigational Site · 1237.6.55010 Boehringer Ingelheim Investigational Site · 1237.6.55012 Boehringer Ingelheim Investigational Site e mais 8 | 2011-09 – 2013-11 |
| [NCT01172808](https://clinicaltrials.gov/study/NCT01172808) | Evaluation of Tiotropium 2.5 and 5 mcg Once Daily Delivered Via the Respimat® Inhaler Compared to Placebo and Salmeterol HydroFluoroAlkane (HFA) Meter… | Phase 3 | Completed | 1071 | 205.418.55002 Boehringer Ingelheim Investigational Site · 205.418.55001 Boehringer Ingelheim Investigational Site · 205.418.55004 Boehringer Ingelheim Investigational Site e mais 2 | 2010-08 – 2012-11 |

Fonte: ClinicalTrials.gov (filtro AREA[LocationCountry]Brazil AND AREA[StudyType]INTERVENTIONAL); 14 registros encontrados, 12 exibidos, em ordem de fase e número de participantes. Consultado em 2026-12-25.

<!-- review:end br-lt-20261225-tiotropium_bromide-1 -->

## Informações de Comercialização no Brasil

<!-- licenses:begin -->

| Registro | Produto | Situação |
|------|------|------|
| 103670137 | SPIRIVA RESPIMAT | Ativo |
| 103670177 | SPIOLTO | Ativo |

<!-- licenses:end -->

<!-- review:begin br-lf-20261225-tiotropium_bromide-1 -->

## Resumo dos fatos dos registros no Brasil

Esta tabela é gerada pelo programa a partir dos dados abertos de medicamentos da ANVISA usados neste relatório. Os dados de Tiotropium Bromide têm 2 registros: 2 vigente(s) e 0 cancelado(s). Os números da tabela contam apenas os registros vigentes, e o texto da coluna de itens é transcrito da ANVISA, sem tradução.

| Categoria | Item (como consta na ANVISA) | Registros vigentes |
|------|------|------|
| Classe terapêutica | BRONCODILATADORES | 2 |

Fonte: dados abertos de medicamentos da ANVISA, conforme os dados usados neste relatório; contagem sobre 2 registros vigentes. O programa recalcula esta tabela sempre que os dados de registro mudam. Consultado em 2026-12-25.

<!-- review:end br-lf-20261225-tiotropium_bromide-1 -->

## Considerações de Segurança

Consulte a bula para informações de segurança.

## Conclusão e Próximos Passos

**Decisão: Hold**

**Justificativa:**
- Nenhum estudo citado investiga diretamente a malformação respiratória; os dados disponíveis tratam de fibrose cística e DPOC. A pontuação alta do modelo, por si só, não sustenta o avanço do projeto.

**Para prosseguir, é necessário:**
- Dados de estudos clínicos ou observacionais em pacientes com malformação respiratória
- Dados detalhados do mecanismo de ação e da bula (advertências e contraindicações)
- Definição de qual malformação respiratória e de qual benefício clínico (por exemplo, sintomático) seria buscado
- Avaliação da compatibilidade das vias de administração com a população-alvo

<!-- review:begin log -->

## Registro de verificação

Abaixo está o registro de verificação desta página: afirmações conferidas com os dados oficiais de registro (dados abertos de medicamentos da ANVISA). As correções se limitam a fatos básicos; as previsões do modelo, os níveis de evidência e as conclusões não foram reescritos. A frase que dizia não haver dados sobre o mecanismo de ação foi substituída por um trecho da bula oficial ou da base de dados citada (com tradução não oficial).

| Data da verificação | Item | Ação | Fonte |
|------|------|------|------|
| 2026-12-21 | Frase “não há dados sobre o mecanismo de ação” substituída por trecho da bula dos EUA | Frase sobre a falta de dados do mecanismo de ação substituída por um trecho com fonte | [DailyMed: Spiriva Handihaler (tiotropium bromide) prescribing information, Boehringer Ingelheim Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=820839ef-e53d-47e8-a3b9-d911ff92e6a9) |
| 2026-12-25 | Resumo dos fatos dos registros da ANVISA no Brasil (contagem sobre 2 registros vigentes) | Seção com fontes acrescentada | [ANVISA — dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-12-25 | Ensaios registrados no Brasil: 12 (selecionados no ClinicalTrials.gov pelo país do centro de pesquisa) | Seção com fontes acrescentada | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Aviso de isenção de responsabilidade

Este conteúdo é apenas para fins de pesquisa e não constitui aconselhamento médico.
É necessária validação clínica antes de qualquer aplicação clínica.

---


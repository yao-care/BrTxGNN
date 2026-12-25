---
layout: default
title: Evolocumab
parent: Apenas Predição do Modelo (L5)
nav_order: 308
evidence_level: L5
indication_count: 6
last_modified_at: 2026-11-24
description: "Evolocumab: nova indicação prevista, Forma sintomática de hemofilia em portadoras do sexo feminino (sympto… (nível de evidência L5). Indicação original: Antilipêmicos"
monitor_inn: "evolocumab"
predicted_indications: ["symptomatic form of hemophilia in female carriers", "familial apolipoprotein C-II deficiency", "thrombocytopenic purpura", "factor XI deficiency", "hemophilia A with vascular abnormality", "disease of catalytic activity"]
---

# Evolocumab
{: .fs-9 }

Nível de evidência: **L5** | Indicações previstas: **6** 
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

## Evolocumabe: De antilipêmico a forma sintomática de hemofilia em portadoras do sexo feminino (previsão sem respaldo clínico)
{: .text-alpha }

## Resumo em Uma Frase

Evolocumabe é um anticorpo monoclonal inibidor da PCSK9, originalmente registrado no Brasil como antilipêmico (redução do colesterol).
O modelo TxGNN prevê que pode ser eficaz para **forma sintomática de hemofilia em portadoras do sexo feminino (symptomatic form of hemophilia in female carriers)**,
mas há **0 ensaios clínicos** e **0 publicações** apoiando esta direção; trata-se de uma previsão puramente computacional.

---

## Visão Geral Rápida

| Item | Conteúdo |
|------|------|
| Indicação Original | Antilipêmicos |
| Nova Indicação Prevista | Forma sintomática de hemofilia em portadoras do sexo feminino (symptomatic form of hemophilia in female carriers) |
| Pontuação de Previsão TxGNN | 0,9982 |
| Nível de Evidência | L5 |
| Situação no Mercado Brasileiro | Comercializado (registros ativos: 1 de 1) |
| Número de Registros | 1 (ativos: 1) |
| Decisão Recomendada | Hold |

---

## Por que Esta Previsão é Razoável?

Segundo a seção “Mechanism of Action” da bula aprovada pela FDA dos EUA (Prescribing Information) para Evolocumab (tradução não oficial): “O evolocumabe é uma IgG2 monoclonal humana dirigida contra a pró-proteína convertase subtilisina/kexina tipo 9 (PCSK9) humana. A PCSK9 liga-se ao receptor de lipoproteína de baixa densidade (LDLR) na superfície dos hepatócitos para promover a degradação do LDLR no fígado.” Texto original em inglês: "Evolocumab is a human monoclonal IgG2 directed against human proprotein convertase subtilisin kexin type 9 (PCSK9). PCSK9 binds to the low-density lipoprotein receptor (LDLR) on the surface of hepatocytes to promote LDLR degradation within the liver." ([DailyMed: Repatha (evolocumab) prescribing information, Amgen USA Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=cd61e902-166d-4aa6-9f3c-a18c1008d07e), versão de 2026-10-12; acessado em 2026-11-19). Segundo informações conhecidas, o evolocumabe é um anticorpo monoclonal que se liga à PCSK9 (proproteína convertase subtilisina/kexina tipo 9), aumentando a disponibilidade de receptores de LDL e reduzindo o LDL-colesterol. Foi aprovado na Europa (julho de 2015) e nos EUA (agosto de 2015) para hipercolesterolemia familiar heterozigótica e homozigótica e para hipercolesterolemia primária não familiar.

**Não foi identificada relação mecanística plausível** entre a inibição da PCSK9 e a deficiência dos fatores VIII/IX ligada ao X em portadoras. A pontuação muito alta (0,9982) vem do modelo TxGNN (deep learning) e pode refletir similaridades que o modelo aprendeu entre doenças relacionadas, não evidência biológica; não há respaldo em qualquer ensaio clínico ou publicação. A similaridade com a indicação original não foi avaliada.

### Outras previsões avaliadas

Todas as previsões a seguir também têm nível de evidência L5, sem ensaios nem literatura, e recomendação **Hold**:

| Posição | Indicação prevista | Pontuação TxGNN | Avaliação do vínculo mecanístico |
|------|------|------|------|
| 2 | Deficiência familiar de apolipoproteína C-II | 0,9950 | Vínculo lipídico, porém fraco: a deficiência causa quilomicronemia e hipertrigliceridemia grave, e a inibição da PCSK9 atua principalmente sobre o LDL-C, com efeito limitado sobre quilomícrons |
| 3 | Púrpura trombocitopênica | 0,9942 | Nenhum vínculo estabelecido |
| 4 | Deficiência de fator XI | 0,9929 | Sem mecanismo plausível; o fármaco não atua na cascata de coagulação |
| 5 | Hemofilia A com anormalidade vascular | 0,9922 | Sem efeito conhecido sobre o fator VIII; a pontuação do modelo TxGNN (deep learning) pode refletir similaridades aprendidas entre doenças relacionadas, não evidência biológica |
| 6 | Doença de atividade catalítica | 0,9908 | Categoria ampla e inespecífica de ontologia, não avaliável como indicação |

---

## Evidências de Ensaios Clínicos

Atualmente não há ensaios clínicos relacionados registrados.

---

## Evidências da Literatura

Atualmente não há literatura relacionada.

---

<!-- review:begin br-lt-20261225-evolocumab-1 -->

## Ensaios clínicos registrados no Brasil

Esta tabela lista os ensaios clínicos intervencionais registrados no ClinicalTrials.gov que indicam Evolocumab como intervenção estudada e que têm pelo menos um centro de pesquisa no Brasil. Ela não é a mesma coisa que a seção “Evidências de Ensaios Clínicos” desta página: aquela seção trata dos ensaios das indicações previstas pelo modelo, sem filtro de país, enquanto esta tabela responde se o medicamento tem ensaios registrados no Brasil. Os títulos dos ensaios e os nomes dos centros são transcritos do registro e não foram traduzidos. O registro de um ensaio não é evidência de que o medicamento funcione para aquela indicação e não altera o nível de evidência nem a recomendação desta página.

| Número de registro | Título do ensaio | Fase | Situação | Participantes | Centro de pesquisa no Brasil | Período |
|------|------|------|------|------|------|------|
| [NCT05284747](https://clinicaltrials.gov/study/NCT05284747) | EVOLVE-MI: EVOLocumab Very Early After Myocardial Infarction | Phase 4 | Active Not Recruiting | 6019 | Clínica Silvestre Sante · Instituto Cardiovascular de Linhares · Hospital Ruy Azeredo e mais 21 | 2022-10-26 – 2027-05-29 |
| [NCT03932721](https://clinicaltrials.gov/study/NCT03932721) | EXpanded Combination of Evolocumab Plus Empagliflozin on Diabetes: EXCEED-BHS3 Trial | Phase 4 | Completed | 110 | Centro de Pesquisa Clinica - FCM/Unicamp | 2018-10-01 – 2021-10-30 |
| [NCT01764633](https://clinicaltrials.gov/study/NCT01764633) | Further Cardiovascular Outcomes Research With PCSK9 Inhibition in Subjects With Elevated Risk | Phase 3 | Completed | 27564 | Research Site | 2013-02-08 – 2016-11-11 |
| [NCT03872401](https://clinicaltrials.gov/study/NCT03872401) | Effect of Evolocumab in Patients at High Cardiovascular Risk Without Prior Myocardial Infarction or Stroke | Phase 3 | Completed | 12301 | Centro de Pesquisas em Diabetes e Doencas Endocrino Metabolicas · Centro de Pesquisa Clinica do Brasil · Cardresearch Cardiologia Assistencial de Pesquisa e mais 17 | 2019-06-11 – 2025-07-25 |
| [NCT02662569](https://clinicaltrials.gov/study/NCT02662569) | Safety and Efficacy of Evolocumab in Combination With Statin Therapy in Adults With Diabetes and Hyperlipidemia or Mixed Dyslipidemia | Phase 3 | Completed | 986 | Research Site | 2016-04-14 – 2017-12-06 |
| [NCT01813422](https://clinicaltrials.gov/study/NCT01813422) | GLobal Assessment of Plaque reGression With a PCSK9 antibOdy as Measured by intraVascular Ultrasound | Phase 3 | Completed | 970 | Research Site | 2013-04-18 – 2016-07-29 |
| [NCT02304484](https://clinicaltrials.gov/study/NCT02304484) | Open-label Extension (OLE) Study to Assess Safety and Efficacy of Evolocumab | Phase 3 | Completed | 770 | Research Site | 2014-11-24 – 2018-03-09 |
| [NCT02833844](https://clinicaltrials.gov/study/NCT02833844) | Safety, Tolerability and Efficacy on Low Density Lipoprotein Cholesterol (LDL-C) of Evolocumab in Participants With Human Immunodeficiency Virus (HIV)… | Phase 3 | Completed | 467 | Research Site | 2017-05-22 – 2020-01-27 |
| [NCT01624142](https://clinicaltrials.gov/study/NCT01624142) | Trial Assessing Long Term USe of PCSK9 Inhibition in Subjects With Genetic LDL Disorders | Phase 2/3 | Completed | 300 | Research Site | 2012-06-01 – 2018-05-11 |
| [NCT02624869](https://clinicaltrials.gov/study/NCT02624869) | Safety, Tolerability and Efficacy of Evolocumab (AMG 145) in Children With Inherited Elevated Low-density Lipoprotein Cholesterol (Familial Hyperchole… | Phase 3 | Completed | 163 | Research Site | 2016-09-10 – 2021-06-01 |
| [NCT02392559](https://clinicaltrials.gov/study/NCT02392559) | Trial Assessing Efficacy, Safety and Tolerability of Proprotein Convertase Subtilisin/Kexin Type 9 (PCSK9) Inhibition in Paediatric Subjects With Gene… | Phase 3 | Completed | 158 | Research Site | 2016-03-24 – 2019-11-25 |

Fonte: ClinicalTrials.gov (filtro AREA[LocationCountry]Brazil AND AREA[StudyType]INTERVENTIONAL); 11 registros encontrados, 11 exibidos, em ordem de fase e número de participantes. Consultado em 2026-12-25.

<!-- review:end br-lt-20261225-evolocumab-1 -->

## Informações de Comercialização no Brasil

<!-- licenses:begin -->

| Registro | Produto | Empresa detentora | Situação |
|------|------|------|------|
| 102440007 | REPATHA | AMGEN BIOTECNOLOGIA DO BRASIL LTDA. | Ativo |

<!-- licenses:end -->

---

<!-- review:begin br-lf-20261225-evolocumab-1 -->

## Resumo dos fatos dos registros no Brasil

Esta tabela é gerada pelo programa a partir dos dados abertos de medicamentos da ANVISA usados neste relatório. Os dados de Evolocumab têm 1 registro: 1 vigente(s) e 0 cancelado(s). Os números da tabela contam apenas os registros vigentes, e o texto da coluna de itens é transcrito da ANVISA, sem tradução.

| Categoria | Item (como consta na ANVISA) | Registros vigentes |
|------|------|------|
| Classe terapêutica | ANTILIPEMICOS | 1 |
| Categoria regulatória | Biológico | 1 |
| Composição | Monofármaco | 1 |
| Empresa detentora | 18774815000193 - AMGEN BIOTECNOLOGIA DO BRASIL LTDA. | 1 |

Fonte: dados abertos de medicamentos da ANVISA, conforme os dados usados neste relatório; contagem sobre 1 registro vigente. O programa recalcula esta tabela sempre que os dados de registro mudam. Consultado em 2026-12-25.

<!-- review:end br-lf-20261225-evolocumab-1 -->

## Considerações de Segurança

- **Interações Medicamentosas**: foi registrada apenas uma relação farmacológica, com o alvo PCSK9 (o próprio alvo terapêutico do evolocumabe), sem classificação de gravidade. Não se trata de interação medicamentosa clinicamente relevante.

Os dados de advertências e contraindicações da bula não estavam disponíveis. Consulte a bula para informações de segurança.

---

## Conclusão e Próximos Passos

**Decisão: Hold**

**Justificativa:**
- A previsão não tem nenhum ensaio clínico ou publicação, não há vínculo mecanístico plausível com a deficiência de fatores de coagulação, e a alta pontuação do modelo TxGNN (deep learning) pode refletir similaridades aprendidas entre doenças relacionadas, não evidência biológica. No Brasil, o medicamento tem registro na ANVISA (situação e números atualizados no resumo rápido e na tabela de registros).

<!-- review:begin br-lic-20261201s-evolocumab-1 -->

> **Correção de verificação (2026-12-01)**: Texto original: “No Brasil, o medicamento é comercializado, com 1 registro válido de 1.” Removidos números ou situação fixos dos registros (revisão de 2026-12-01): mudam com os dados semanais da ANVISA; os números e a situação atualizados estão no resumo rápido e na tabela de registros da seção de comercialização. Fonte: [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv).

<!-- review:end br-lic-20261201s-evolocumab-1 -->

**Para prosseguir, é necessário:**
- Obter e analisar a bula da ANVISA (advertências e contraindicações), pendência que bloqueia a triagem de segurança
- Complementar os dados de mecanismo de ação (consulta ao DrugBank)
- Justificar biologicamente o vínculo entre a inibição da PCSK9 e a hemostasia, antes de qualquer estudo
- Se houver interesse em reposicionamento, priorizar indicações com maior plausibilidade biológica em vez das previsões listadas, todas com evidência L5
- Esclarecer a situação regulatória do produto no Brasil

<!-- review:begin br-lic-20261031-evolocumab-1 -->

> **Correção de verificação (2026-10-31)**: Texto original: “Esclarecer a situação regulatória do produto no Brasil (registro cancelado)” Removido: a afirmação de que os registros estariam cancelados, vencidos ou inválidos não correspondia aos dados de registro (dados abertos de medicamentos da ANVISA, em 2026-10-31). Os números atualizados de registros estão no resumo rápido e nas informações de comercialização. Fonte: [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv).

<!-- review:end br-lic-20261031-evolocumab-1 -->

<!-- review:begin log -->

## Registro de verificação

Abaixo está o registro de verificação desta página: afirmações conferidas com os dados oficiais de registro (dados abertos de medicamentos da ANVISA). As correções se limitam a fatos básicos; as previsões do modelo, os níveis de evidência e as conclusões não foram reescritos. A frase que dizia não haver dados sobre o mecanismo de ação foi substituída por um trecho da bula oficial ou da base de dados citada (com tradução não oficial).

| Data da verificação | Item | Ação | Fonte |
|------|------|------|------|
| 2026-10-31 | Removido: “(registro cancelado)” | Corrigido (revisado em 2026-11-24; versão anterior guardada no registro) | [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-11-19 | Frase “não há dados sobre o mecanismo de ação” substituída por trecho da bula dos EUA | Frase sobre a falta de dados do mecanismo de ação substituída por um trecho com fonte | [DailyMed: Repatha (evolocumab) prescribing information, Amgen USA Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=cd61e902-166d-4aa6-9f3c-a18c1008d07e) |
| 2026-12-01 | „No Brasil, o medicamento é comercializado, com 1 registro válido de 1.“ → „No Brasil, o medicamento tem registro na ANVISA (situação e números atualizados no resumo “ | Corrigido | [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-12-25 | Resumo dos fatos dos registros da ANVISA no Brasil (contagem sobre 1 registro vigente) | Seção com fontes acrescentada | [ANVISA — dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-12-25 | Ensaios registrados no Brasil: 11 (selecionados no ClinicalTrials.gov pelo país do centro de pesquisa) | Seção com fontes acrescentada | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Aviso de isenção de responsabilidade

Este conteúdo é apenas para fins de pesquisa e não constitui aconselhamento médico.
É necessária validação clínica antes de qualquer aplicação clínica.

---


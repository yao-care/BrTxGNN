---
layout: default
title: Cemiplimab
parent: Apenas Predição do Modelo (L5)
nav_order: 213
evidence_level: L5
indication_count: 5
last_modified_at: 2026-11-03
monitor_inn: "cemiplimab"
predicted_indications: ["gallbladder adenosquamous carcinoma", "rectal cloacogenic carcinoma", "adenosquamous prostate carcinoma", "urethral verrucous carcinoma", "pancreatic adenosquamous carcinoma"]
description: "Cemiplimab: nova indicação prevista, carcinoma adenoescamoso da vesícula biliar (gallbladder adenosquamous carcinoma) (nível de evidência L5). No Brasil, registros na ANVISA: 2 (ativos: 1)"
---

# Cemiplimab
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

## Cemiplimab: carcinoma adenoescamoso da vesícula biliar (gallbladder adenosquamous carcinoma)
{: .text-alpha }

## Resumo em Uma Frase

Cemiplimabe é um anticorpo monoclonal que bloqueia a proteína PD-1; nos dados da ANVISA, consta como LIBTAYO, na classe dos antineoplásicos.
O modelo TxGNN prevê que pode ser eficaz para **carcinoma adenoescamoso da vesícula biliar (gallbladder adenosquamous carcinoma)**,
mas, até o momento, **não há ensaios clínicos nem publicações** nos dados compilados para este relatório que apoiem essa direção.

<!-- review:begin br-lic-20261201s-cemiplimab-1 -->

> **Correção de verificação (2026-12-01)**: Texto original: “, comercializado no Brasil como LIBTAYO e registrado como antineoplásico” Removidos números ou situação fixos dos registros (revisão de 2026-12-01): mudam com os dados semanais da ANVISA; os números e a situação atualizados estão no resumo rápido e na tabela de registros da seção de comercialização. Fonte: [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv).

<!-- review:end br-lic-20261201s-cemiplimab-1 -->

## Visão Geral Rápida

| Item | Conteúdo |
|------|------|
| Indicação Original | Não consta nos dados locais |
| Nova Indicação Prevista | carcinoma adenoescamoso da vesícula biliar (gallbladder adenosquamous carcinoma) |
| Pontuação de Previsão TxGNN | 0.9999 |
| Nível de Evidência | L5 |
| Situação no Mercado Brasileiro | Comercializado (registros ativos: 1 de 2) |
| Número de Registros | 2 (ativos: 1) |
| Decisão Recomendada | Hold |

## Por que Esta Previsão é Razoável?

O cemiplimabe (DrugBank DB14707) é um anticorpo que se liga ao receptor PD-1 humano (gene PDCD1) e bloqueia sua interação com PD-L1, com CI50 inferior a 1 nM em ensaio ELISA. Ao liberar o "freio" imunológico sobre os linfócitos T, favorece a resposta do organismo contra células tumorais. Os dados compilados não trazem uma descrição formal do mecanismo de ação, mas essa informação farmacológica sobre o alvo está disponível.

O fármaco tem uso reconhecido em carcinoma espinocelular cutâneo, com respostas em cerca de 50% dos pacientes com doença avançada em ensaios publicados em 2018. Como o tumor previsto tem um componente escamoso, é possível traçar uma lógica de que o bloqueio de PD-1 poderia ser aplicável.

Essa ligação, porém, é puramente computacional. Não foram fornecidos ensaios ou literatura para este tumor biliar raro, e a plausibilidade mecanística não substitui evidência clínica.

<!-- review:begin br-lt-20261225-cemiplimab-1 -->

## Ensaios clínicos registrados no Brasil

Esta tabela lista os ensaios clínicos intervencionais registrados no ClinicalTrials.gov que indicam Cemiplimab como intervenção estudada e que têm pelo menos um centro de pesquisa no Brasil. Ela não é a mesma coisa que a seção “Evidências de Ensaios Clínicos” desta página: aquela seção trata dos ensaios das indicações previstas pelo modelo, sem filtro de país, enquanto esta tabela responde se o medicamento tem ensaios registrados no Brasil. Os títulos dos ensaios e os nomes dos centros são transcritos do registro e não foram traduzidos. O registro de um ensaio não é evidência de que o medicamento funcione para aquela indicação e não altera o nível de evidência nem a recomendação desta página.

| Número de registro | Título do ensaio | Fase | Situação | Participantes | Centro de pesquisa no Brasil | Período |
|------|------|------|------|------|------|------|
| [NCT05608291](https://clinicaltrials.gov/study/NCT05608291) | A Trial to See if the Combination of Fianlimab With Cemiplimab Works Better Than Pembrolizumab for Preventing or Delaying Melanoma From Coming Back Af… | Phase 3 | Active Not Recruiting | 1564 | Hospital das Clinicas da Universidade Federal de Minas Gerais · Liga Paranaense de Combate ao Cancer - Hospital Erasto Gaertner · INCA Instituto Nacional de Cancer e mais 15 | 2023-01-16 – 2030-04-03 |
| [NCT05352672](https://clinicaltrials.gov/study/NCT05352672) | Clinical Study of Fianlimab in Combination With Cemiplimab Versus Pembrolizumab in Adolescent and Adult Patients With Previously Untreated Unresectabl… | Phase 3 | Active Not Recruiting | 1546 | Hospital Sao Rafael · Hospital das Clinicas da Universidade Federal de Minas Gerais · Liga Paranaense de Combate ao Cancer - Hospital Erasto Gaertner e mais 17 | 2022-07-14 – 2031-09-16 |
| [NCT03088540](https://clinicaltrials.gov/study/NCT03088540) | Study of REGN 2810 Compared to Platinum-Based Chemotherapies in Participants With Metastatic Non-Small Cell Lung Cancer (NSCLC) | Phase 3 | Completed | 712 | Clinical Study Site 1 · Clinical Study Site · Clinical Study Site 2 e mais 3 | 2017-05-29 – 2025-04-18 |
| [NCT03257267](https://clinicaltrials.gov/study/NCT03257267) | Study of Cemiplimab in Adults With Cervical Cancer | Phase 3 | Completed | 608 | Liga Norte Riograndense Contra o Câncer · Hosptial Sao Lucas da PUC de Porto Alegre · Irmandade da Santa Casa de Misericórdia de Porto Alegre e mais 5 | 2017-09-05 – 2023-04-20 |
| [NCT03969004](https://clinicaltrials.gov/study/NCT03969004) | Study of Adjuvant Cemiplimab Versus Placebo After Surgery and Radiation Therapy in Patients With High Risk Cutaneous Squamous Cell Carcinoma | Phase 3 | Active Not Recruiting | 415 | Fundacao Sao Francisco Xavier - Hospital Marcio Cunha (HMC) - Unidade I · Fundacao Pio XII - Hospital de Cancer de Barretos · Instituto Nacional de Cancer Jose Alencar Gomes da Silva ¿ INCA e mais 8 | 2019-06-04 – 2028-01-07 |
| [NCT04590326](https://clinicaltrials.gov/study/NCT04590326) | A Study to Find Out How Safe REGN5668 is and How Well it Works In Adult Women When Given With Either Cemiplimab, or Cemiplimab + Fianlimab, or Ubamata… | Phase 1/2 | Recruiting | 612 | Centro de Pesquisa em Oncologia PUCRS · Fundacao Pio XII - Hospital de Cancer de Barretos · Unimed Sorocaba e mais 1 | 2020-12-08 – 2028-11-08 |
| [NCT02760498](https://clinicaltrials.gov/study/NCT02760498) | Study of REGN2810 in Patients With Advanced Cutaneous Squamous Cell Carcinoma | Phase 2 | Completed | 432 | Hospital de Clinicas de Porto Alegre · Liga Paranaense de Combate Ao Cancer - Hospital Erasto Gaertner · Fundação São Francisco Xavier-Hospital Márcio Cunha e mais 3 | 2016-04-07 – 2023-10-18 |
| [NCT03669718](https://clinicaltrials.gov/study/NCT03669718) | A Randomized Phase 2 Study of Cemiplimab ± ISA101b in HPV16-Positive OPC | Phase 2 | Unknown | 194 | DFSATR/Oncologia D'Or · Instituto do Cancer do Estado de Sao Paulo | 2018-11-30 – 2025-06 |
| [NCT06465329](https://clinicaltrials.gov/study/NCT06465329) | A Study of Cemiplimab Plus Chemotherapy Versus Cemiplimab Plus Chemotherapy Plus Other Cancer Treatments for Adult Patients With Operable Non-Small Ce… | Phase 2 | Active Not Recruiting | 184 | Oncology Clinical Research Center · Instituto Mario Penna · Instituto Sul Mineiro De Oncologia LTDA e mais 8 | 2024-11-18 – 2034-12-27 |
| [NCT04646005](https://clinicaltrials.gov/study/NCT04646005) | Cemiplimab and ISA101b Vaccine in Adult Participants With Recurrent/Metastatic Human Papillomavirus (HPV)16 Cervical Cancer Who Have Experienced Disea… | Phase 2 | Completed | 113 | Instituto Nacional de Cancer Jose Alencar Gomes da Silva ¿ INCA · Centro de Pesquisa em Oncologia - Uniao Brasileira de Educacao e Assistencia Hospital Sao Lucas da PUCRS · Centro De Novos Tratamentos Itajai e mais 2 | 2021-06-28 – 2024-05-29 |
| [NCT03194867](https://clinicaltrials.gov/study/NCT03194867) | Isatuximab in Combination With Cemiplimab in Relapsed/Refractory Multiple Myeloma (RRMM) Patients | Phase 1/2 | Completed | 109 | Investigational Site Number :0760003 · Investigational Site Number :0760001 · Investigational Site Number :0760004 | 2018-02-21 – 2023-04-05 |
| [NCT06162572](https://clinicaltrials.gov/study/NCT06162572) | Phase 1b/2 Platform Study of Select Immunotherapy Combinations in Participants With Advanced Non-small Cell Lung Cancer (NSCLC) | Phase 1/2 | Active Not Recruiting | 102 | Hospital de Amor - Barretos · Supera Oncologia · CIONC e mais 8 | 2024-08-07 – 2027-07 |

Fonte: ClinicalTrials.gov (filtro AREA[LocationCountry]Brazil AND AREA[StudyType]INTERVENTIONAL); 17 registros encontrados, 12 exibidos, em ordem de fase e número de participantes. Consultado em 2026-12-25.

<!-- review:end br-lt-20261225-cemiplimab-1 -->

## Informações de Comercialização no Brasil

<!-- licenses:begin -->

| Registro | Produto | Empresa detentora | Situação |
|------|------|------|------|
| 122140130 | LIBTAYO | ADIUM S.A. | Ativo |
| 183260303 | LIBTAYO | SANOFI MEDLEY FARMACÊUTICA LTDA. | Cancelado |

<!-- licenses:end -->

<!-- review:begin br-lic-20261201s-cemiplimab-2 -->

> **Correção de verificação (2026-12-01)**: Texto original: “Há 1 registro válido e 1 cancelado, num total de 2 registros.” Removidos números ou situação fixos dos registros (revisão de 2026-12-01): mudam com os dados semanais da ANVISA; os números e a situação atualizados estão no resumo rápido e na tabela de registros da seção de comercialização. Fonte: [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv).

<!-- review:end br-lic-20261201s-cemiplimab-2 -->

<!-- review:begin br-lf-20261225-cemiplimab-1 -->

## Resumo dos fatos dos registros no Brasil

Esta tabela é gerada pelo programa a partir dos dados abertos de medicamentos da ANVISA usados neste relatório. Os dados de Cemiplimab têm 2 registros: 1 vigente(s) e 1 cancelado(s). Os números da tabela contam apenas os registros vigentes, e o texto da coluna de itens é transcrito da ANVISA, sem tradução.

| Categoria | Item (como consta na ANVISA) | Registros vigentes |
|------|------|------|
| Classe terapêutica | ANTINEOPLASICO | 1 |
| Categoria regulatória | Biológico | 1 |
| Composição | Monofármaco | 1 |
| Empresa detentora | 55980684000127 - ADIUM S.A. | 1 |

Fonte: dados abertos de medicamentos da ANVISA, conforme os dados usados neste relatório; contagem sobre 1 registro vigente. O programa recalcula esta tabela sempre que os dados de registro mudam. Consultado em 2026-12-25.

<!-- review:end br-lf-20261225-cemiplimab-1 -->

## Considerações de Segurança

**Interações Medicamentosas** (10 registradas; 9 de gravidade moderada, todas com corticosteroides):
- Hidrocortisona, triancinolona, dexametasona, betametasona, budesonida, prednisolona, prednisona, metilprednisolona e deflazacorte.
- Os corticosteroides podem reduzir a atividade de um imunoterápico como o cemiplimabe; a combinação exige avaliação clínica.

Consulte a bula para as demais informações de segurança, como advertências e contraindicações.

## Conclusão e Próximos Passos

**Decisão: Hold**

**Justificativa:**
- A previsão tem pontuação alta (0,9999), mas não há ensaios clínicos nem literatura sobre este tumor. O nível de evidência é L5.

**Para prosseguir, é necessário:**
- Revisão sistemática da literatura sobre bloqueio de PD-1 em carcinomas adenoescamosos biliares.
- Dados de mecanismo de ação e avaliação de biomarcadores (como expressão de PD-L1 e instabilidade de microssatélites) neste tipo de tumor.
- Obtenção e análise da bula na ANVISA (advertências e contraindicações).
- Avaliação da via de administração e da viabilidade de um estudo exploratório de fase 2.

<!-- review:begin log -->

## Registro de verificação

Abaixo está o registro de verificação desta página: afirmações conferidas com os dados oficiais de registro (dados abertos de medicamentos da ANVISA). As correções se limitam a fatos básicos; as previsões do modelo, os níveis de evidência e as conclusões não foram reescritos.

| Data da verificação | Item | Ação | Fonte |
|------|------|------|------|
| 2026-12-01 | „, comercializado no Brasil como LIBTAYO e registrado como antineoplásico“ → „; nos dados da ANVISA, consta como LIBTAYO, na classe dos antineoplásicos“ | Corrigido | [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-12-01 | „Há 1 registro válido e 1 cancelado, num total de 2 registros.“ → removido | Corrigido | [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-12-25 | Resumo dos fatos dos registros da ANVISA no Brasil (contagem sobre 1 registro vigente) | Seção com fontes acrescentada | [ANVISA — dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-12-25 | Ensaios registrados no Brasil: 12 (selecionados no ClinicalTrials.gov pelo país do centro de pesquisa) | Seção com fontes acrescentada | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Aviso de isenção de responsabilidade

Este conteúdo é apenas para fins de pesquisa e não constitui aconselhamento médico.
É necessária validação clínica antes de qualquer aplicação clínica.

---


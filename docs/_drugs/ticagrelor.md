---
layout: default
title: Ticagrelor
parent: Apenas Predição do Modelo (L5)
nav_order: 636
evidence_level: L5
indication_count: 9
last_modified_at: 2026-11-24
monitor_inn: "TICAGRELOR"
predicted_indications: ["intracranial arteriosclerosis", "Monckeberg arteriosclerosis", "priapism", "ischemic disease", "May-Thurner syndrome", "livedo reticularis", "vascular ectasia", "angiodysplasia", "fibrocartilaginous embolism"]
description: "Ticagrelor: nova indicação prevista, Arteriosclerose Intracraniana (intracranial arteriosclerosis) (nível de evidência L5). No Brasil, registros na ANVISA: 11 (ativos: 9)"
---

# Ticagrelor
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

## Ticagrelor: Arteriosclerose Intracraniana (intracranial arteriosclerosis)
{: .text-alpha }

## Resumo em Uma Frase

Ticagrelor é um antiagregante plaquetário que inibe de forma reversível o receptor P2Y12, originalmente usado no tratamento da síndrome coronariana aguda e de doenças vasculares periféricas.
O modelo TxGNN prevê que pode ser eficaz para **Arteriosclerose Intracraniana (Intracranial Arteriosclerosis)**,
atualmente com **2 ensaios clínicos** e **2 publicações** diretamente associados a esta direção, ainda sem resultados conclusivos.

## Visão Geral Rápida

| Item | Conteúdo |
|------|------|
| Indicação Original | Não consta nos dados locais |
| Nova Indicação Prevista | Arteriosclerose Intracraniana (intracranial arteriosclerosis) |
| Pontuação de Previsão TxGNN | 0.9997 |
| Nível de Evidência | L5 (limitado: o único ensaio de Phase 3 ainda está em andamento e não tem resultados; ver nota abaixo) |
| Situação no Mercado Brasileiro | Comercializado (registros ativos: 9 de 11) |
| Número de Registros | 11 (ativos: 9) |
| Decisão Recomendada | Proceed with Guardrails |

> Nota: o nível L2 segue a classificação dos dados compilados. Em termos estritos, o ensaio de Phase 3 (CAPTIVA) ainda não foi concluído, de modo que a evidência direta para esta indicação é, na prática, inferior ao previsto para L2.

## Por que Esta Previsão é Razoável?

Segundo a seção “Mechanism of Action” da bula aprovada pela FDA dos EUA (Prescribing Information) para Ticagrelor (tradução não oficial): “Ticagrelor e seu principal metabólito interagem reversivelmente com o receptor de ADP P2Y 12 plaquetário para impedir a transdução de sinal e a ativação plaquetária. Ticagrelor e seu metabólito ativo são aproximadamente equipotentes.” Texto original em inglês: "Ticagrelor and its major metabolite reversibly interact with the platelet P2Y 12 ADP-receptor to prevent signal transduction and platelet activation. Ticagrelor and its active metabolite are approximately equipotent." ([DailyMed: Brilinta (ticagrelor) prescribing information, AstraZeneca Pharmaceuticals LP](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=f7b3f443-e83d-4bf2-0e96-023448fed9a8), versão de 2026-05-07; acessado em 2026-11-19). Segundo informações conhecidas, o ticagrelor é um inibidor reversível do receptor plaquetário P2Y12, reduzindo a agregação plaquetária e os eventos trombóticos. Diferentemente do clopidogrel, não depende de ativação pela enzima CYP2C19.

A estenose aterosclerótica intracraniana sintomática envolve trombose mediada por plaquetas e embolia artéria-artéria. Como o ticagrelor já é usado em doença aterosclerótica coronariana (síndrome coronariana aguda), é mecanisticamente plausível estender o uso à circulação cerebral.

A ausência de dependência de CYP2C19 é uma vantagem potencial em pacientes com perda de função desta enzima, que respondem mal ao clopidogrel. O ensaio CHANCE-2 (publicado no NEJM, em AVC/AIT) apoia essa lógica em doença cerebrovascular de forma mais ampla.

## Evidências de Ensaios Clínicos

| Número do Ensaio | Fase | Status | Participantes | Principais Achados |
|---------|------|------|------|---------|
| [NCT05047172](https://clinicaltrials.gov/study/NCT05047172) | Phase 3 | Ativo, sem recrutamento | 1683 | CAPTIVA: avalia se rivaroxabana, ticagrelor ou ambos são superiores ao clopidogrel na redução de AVC isquêmico, hemorragia intracerebral ou morte vascular em 1 ano. Sem resultados ainda. |
| [NCT06714526](https://clinicaltrials.gov/study/NCT06714526) | N/A | Recrutando | 100 | Estudo piloto de seleção de inibidor de P2Y12 guiada por genótipo (inclui ticagrelor) versus clopidogrel em doença aterosclerótica intracraniana sintomática. Sem resultados ainda. |

## Evidências da Literatura

| PMID | Ano | Tipo | Periódico | Principais Achados |
|------|-----|------|------|---------|
| [39658130](https://pubmed.ncbi.nlm.nih.gov/39658130/) | 2025 | Coorte | Journal of NeuroInterventional Surgery | Experiência com ticagrelor 60 mg duas vezes ao dia + AAS 81 mg versus AAS + clopidogrel em stent intracraniano |
| [39862061](https://pubmed.ncbi.nlm.nih.gov/39862061/) | 2025 | Revisão | International Journal of Stroke | Desenho e progresso inicial do ensaio CAPTIVA em estenose aterosclerótica intracraniana |

<!-- review:begin br-lt-20261225-ticagrelor-1 -->

## Ensaios clínicos registrados no Brasil

Esta tabela lista os ensaios clínicos intervencionais registrados no ClinicalTrials.gov que indicam Ticagrelor como intervenção estudada e que têm pelo menos um centro de pesquisa no Brasil. Ela não é a mesma coisa que a seção “Evidências de Ensaios Clínicos” desta página: aquela seção trata dos ensaios das indicações previstas pelo modelo, sem filtro de país, enquanto esta tabela responde se o medicamento tem ensaios registrados no Brasil. Os títulos dos ensaios e os nomes dos centros são transcritos do registro e não foram traduzidos. O registro de um ensaio não é evidência de que o medicamento funcione para aquela indicação e não altera o nível de evidência nem a recomendação desta página.

| Número de registro | Título do ensaio | Fase | Situação | Participantes | Centro de pesquisa no Brasil | Período |
|------|------|------|------|------|------|------|
| [NCT02428374](https://clinicaltrials.gov/study/NCT02428374) | Role of Immune Responses After Acute Myocardial Infarction | Phase 4 | Unknown | 300 | Hospital Sao Paulo - UNIFESP | 2015-05 – 2019-07 |
| [NCT05247385](https://clinicaltrials.gov/study/NCT05247385) | Platelet Aggregation and Adenosine Levels Among Patients Taking Ticagrelor or Prasugrel | Phase 4 | Completed | 87 | Heart Institute (InCor) / University of São Paulo | 2017-03-20 – 2021-12-20 |
| [NCT02215993](https://clinicaltrials.gov/study/NCT02215993) | Sampling P2Y12 Receptor Inhibition With Prasugrel and Ticagrelor in Patients Submitted to Thrombolysis | Phase 4 | Completed | 50 | Federal University of São Paulo | 2013-07 – 2014-10 |
| [NCT05767723](https://clinicaltrials.gov/study/NCT05767723) | Platelet Sub-study of the Neomindset Trial | Phase 4 | Active Not Recruiting | 48 | Hospital Israelita Albert Einstein | 2023-02-06 – 2025-06-30 |
| [NCT01225562](https://clinicaltrials.gov/study/NCT01225562) | Prevention of Cardiovascular Events (eg, Death From Heart or Vascular Disease, Heart Attack, or Stroke) in Patients With Prior Heart Attack Using Tica… | Phase 3 | Completed | 21379 | Research Site | 2010-10 – 2014-12 |
| [NCT01991795](https://clinicaltrials.gov/study/NCT01991795) | A Study Comparing Cardiovascular Effects of Ticagrelor Versus Placebo in Patients With Type 2 Diabetes Mellitus | Phase 3 | Completed | 19271 | Research Site | 2014-02-10 – 2019-01-25 |
| [NCT00391872](https://clinicaltrials.gov/study/NCT00391872) | A Comparison of Ticagrelor (AZD6140) and Clopidogrel in Patients With Acute Coronary Syndrome | Phase 3 | Completed | 18624 | Research Site | 2006-10 – 2009-03 |
| [NCT01813435](https://clinicaltrials.gov/study/NCT01813435) | GLOBAL LEADERS: A Clinical Study Comparing Two Forms of Anti-platelet Therapy After Stent Implantation | Phase 3 | Completed | 15991 | Research centre Rio de Janeiro, 5503 · Research centre Rio de Janeiro, 5504 · Research centre Sao Paulo, 5501 e mais 2 | 2013-07-01 – 2018-04-26 |
| [NCT01732822](https://clinicaltrials.gov/study/NCT01732822) | A Study Comparing Cardiovascular Effects of Ticagrelor and Clopidogrel in Patients With Peripheral Artery Disease | Phase 3 | Completed | 13885 | Research Site | 2012-12-04 – 2016-09-26 |
| [NCT01994720](https://clinicaltrials.gov/study/NCT01994720) | [SOCRATES -Acute Stroke Or Transient IsChaemic Attack TReated With Aspirin or Ticagrelor and Patient OutcomES] | Phase 3 | Completed | 13307 | Research Site | 2014-01-07 – 2016-03-02 |
| [NCT03354429](https://clinicaltrials.gov/study/NCT03354429) | THALES - Acute STroke or Transient IscHaemic Attack Treated With TicAgreLor and ASA for PrEvention of Stroke and Death | Phase 3 | Completed | 11016 | Research Site | 2018-01-22 – 2019-12-13 |
| [NCT02298088](https://clinicaltrials.gov/study/NCT02298088) | Ticagrelor in Patients With ST Elevation Myocardial Infarction Treated With Pharmacological Thrombolysis | Phase 3 | Completed | 3799 | Hospital das Clínicas - UFMG · Hospital Lifecenter · Hospital Universitario Sao Jose e mais 23 | 2015-08 – 2019-01 |

Fonte: ClinicalTrials.gov (filtro AREA[LocationCountry]Brazil AND AREA[StudyType]INTERVENTIONAL); 17 registros encontrados, 12 exibidos, em ordem de fase e número de participantes. Consultado em 2026-12-25.

<!-- review:end br-lt-20261225-ticagrelor-1 -->

## Informações de Comercialização no Brasil

<!-- licenses:begin -->

| Registro | Produto | Empresa detentora | Situação |
|------|------|------|------|
| 100330221 | ARTAG | LIBBS FARMACÊUTICA LTDA | Ativo |
| 102351242 | TICAGRELOR | EMS S/A | Ativo |
| 105250087 | TIAG | TORRENT DO BRASIL LTDA | Ativo |
| 105250094 | TICAGRELOR | TORRENT DO BRASIL LTDA | Ativo |
| 105830920 | TICAGRELOR | GERMED FARMACEUTICA LTDA | Ativo |
| 116180238 | BRILINTA | ASTRAZENECA DO BRASIL LTDA | Ativo |
| 123520295 | TICAGRELOR | RANBAXY FARMACÊUTICA LTDA | Ativo |
| 167730577 | TICAGRELOR | LEGRAND PHARMA INDÚSTRIA FARMACÊUTICA LTDA | Ativo |
| 167730613 | COALY | LEGRAND PHARMA INDÚSTRIA FARMACÊUTICA LTDA | Ativo |
| 116180293 | TICAGRELOR | ASTRAZENECA DO BRASIL LTDA | Cancelado |
| 116180294 | ALMINDA | ASTRAZENECA DO BRASIL LTDA | Cancelado |

<!-- licenses:end -->

<!-- review:begin br-lf-20261225-ticagrelor-1 -->

## Resumo dos fatos dos registros no Brasil

Esta tabela é gerada pelo programa a partir dos dados abertos de medicamentos da ANVISA usados neste relatório. Os dados de Ticagrelor têm 11 registros: 9 vigente(s) e 2 cancelado(s). Os números da tabela contam apenas os registros vigentes, e o texto da coluna de itens é transcrito da ANVISA, sem tradução.

| Categoria | Item (como consta na ANVISA) | Registros vigentes |
|------|------|------|
| Classe terapêutica | ANTIAGREGANTE PLAQUETARIO | 9 |
| Categoria regulatória | Genérico | 5 |
| Categoria regulatória | Similar | 3 |
| Categoria regulatória | Novo | 1 |
| Composição | Monofármaco | 9 |
| Empresa detentora | 33078528000132 - TORRENT DO BRASIL LTDA | 2 |
| Empresa detentora | 05044984000126 - LEGRAND PHARMA INDÚSTRIA FARMACÊUTICA LTDA | 2 |
| Empresa detentora | 61230314000175 - LIBBS FARMACÊUTICA LTDA | 1 |
| Empresa detentora | 57507378000365 - EMS S/A | 1 |
| Empresa detentora | 45992062000165 - GERMED FARMACEUTICA LTDA | 1 |
| Empresa detentora | mais 2 itens | 2 |

Fonte: dados abertos de medicamentos da ANVISA, conforme os dados usados neste relatório; contagem sobre 9 registros vigentes. O programa recalcula esta tabela sempre que os dados de registro mudam. Consultado em 2026-12-25.

<!-- review:end br-lf-20261225-ticagrelor-1 -->

## Considerações de Segurança

- **Contraindicações (segundo o grafo de conhecimento, não texto de bula)**: insuficiência hepática, doença hepática, doença da vesícula biliar e hemorragia intracraniana. A hemorragia intracraniana é particularmente relevante para a nova indicação cerebrovascular.
- **Interações Medicamentosas**: foram identificadas 100 interações; as principais incluem:
  - **Grave**: claritromicina.
  - **Moderada**: ácido acetilsalicílico, morfina, aprepitanto, dexametasona, budesonida, sinvastatina, saxagliptina, miconazol, cisaprida, clotrimazol, entre outros.
  - **Leve**: naloxegol, prucaloprida.

Consulte a bula para as demais informações de segurança.

## Conclusão e Próximos Passos

**Decisão: Proceed with Guardrails**

**Justificativa:**
- A previsão é mecanisticamente plausível e há um ensaio de Phase 3 (CAPTIVA) em andamento na indicação, mas ainda sem resultados.

**Para prosseguir, é necessário:**
- Aguardar os resultados do CAPTIVA (conclusão prevista para 2027) e do estudo guiado por genótipo.
- Obter a bula da ANVISA com advertências e contraindicações oficiais.
- Obter dados detalhados do mecanismo de ação.
- Definir plano de mitigação do risco de hemorragia intracraniana e das interações medicamentosas (especialmente inibidores potentes de CYP3A4, como a claritromicina).
- Avaliar a viabilidade regulatória no Brasil.

<!-- review:begin br-lic-20261106-ticagrelor-1 -->

> **Correção de verificação (2026-11-06)**: Texto original: “Avaliar a viabilidade regulatória no Brasil, dado que não há registro vigente.” Removido: a afirmação de que os registros estariam cancelados, vencidos ou inválidos não correspondia aos dados de registro (dados abertos de medicamentos da ANVISA, em 2026-11-06). Os números atualizados de registros estão no resumo rápido e nas informações de comercialização. Fonte: [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv).

<!-- review:end br-lic-20261106-ticagrelor-1 -->

<!-- review:begin log -->

## Registro de verificação

Abaixo está o registro de verificação desta página: afirmações conferidas com os dados oficiais de registro (dados abertos de medicamentos da ANVISA). As correções se limitam a fatos básicos; as previsões do modelo, os níveis de evidência e as conclusões não foram reescritos. A frase que dizia não haver dados sobre o mecanismo de ação foi substituída por um trecho da bula oficial ou da base de dados citada (com tradução não oficial).

| Data da verificação | Item | Ação | Fonte |
|------|------|------|------|
| 2026-11-06 | Removido: “dado que não há registro vigente” | Corrigido (revisado em 2026-11-24; versão anterior guardada no registro) | [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-11-19 | Frase “não há dados sobre o mecanismo de ação” substituída por trecho da bula dos EUA | Frase sobre a falta de dados do mecanismo de ação substituída por um trecho com fonte | [DailyMed: Brilinta (ticagrelor) prescribing information, AstraZeneca Pharmaceuticals LP](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=f7b3f443-e83d-4bf2-0e96-023448fed9a8) |
| 2026-12-25 | Resumo dos fatos dos registros da ANVISA no Brasil (contagem sobre 9 registros vigentes) | Seção com fontes acrescentada | [ANVISA — dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-12-25 | Ensaios registrados no Brasil: 12 (selecionados no ClinicalTrials.gov pelo país do centro de pesquisa) | Seção com fontes acrescentada | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Aviso de isenção de responsabilidade

Este conteúdo é apenas para fins de pesquisa e não constitui aconselhamento médico.
É necessária validação clínica antes de qualquer aplicação clínica.

---


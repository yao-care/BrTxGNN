---
layout: default
title: Ramipril
parent: Apenas Predição do Modelo (L5)
nav_order: 558
evidence_level: L5
indication_count: 9
monitor_inn: "RAMIPRIL"
predicted_indications: ["pulmonary hypertension with unclear multifactorial mechanism", "pulmonary hypertension owing to lung disease and/or hypoxia", "malignant hypertensive renal disease", "Braddock syndrome", "brain stem infarction", "Prinzmetal angina", "intracerebral hemorrhage", "ABri amyloidosis", "cerebral artery occlusion"]
last_modified_at: 2026-11-24
description: "Ramipril: nova indicação prevista, Hipertensão pulmonar de mecanismo multifatorial incerto (nível de evidência L5). Indicação original: Hipertensão arterial e doenças cerebrovasculares"
---

# Ramipril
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

## Ramipril: Da hipertensão arterial à hipertensão pulmonar de mecanismo multifatorial incerto
{: .text-alpha }

## Resumo em Uma Frase

Ramipril é um inibidor da enzima conversora de angiotensina (ECA). Nas predições do modelo TxGNN (deep learning), ele aparece associado à hipertensão arterial e a doenças cerebrovasculares, como acidente vascular cerebral (AVC) e infarto cerebral. Essas associações podem refletir similaridades que o modelo aprendeu entre doenças relacionadas, não evidência biológica.
O modelo TxGNN prevê que pode ser útil para **hipertensão pulmonar de mecanismo multifatorial incerto**, mas atualmente há **0 ensaios clínicos** e **0 publicações** que estudem diretamente essa doença. A previsão se baseia apenas no modelo.

---

## Visão Geral Rápida

| Item | Conteúdo |
|------|------|
| Indicação Original | Hipertensão arterial e doenças cerebrovasculares (relação registrada no grafo de conhecimento; os registros brasileiros compilados não trazem texto de indicação) |
| Nova Indicação Prevista | Hipertensão pulmonar de mecanismo multifatorial incerto |
| Pontuação de Previsão TxGNN | 0,9993 |
| Nível de Evidência | L5 |
| Situação no Mercado Brasileiro | Comercializado (registros ativos: 4 de 32) |
| Número de Registros | 32 (ativos: 4) |
| Decisão Recomendada | Hold |

---

## Por que Esta Previsão é Razoável?

Segundo a seção “Mechanism of Action” da bula aprovada pela FDA dos EUA (Prescribing Information) para Ramipril (tradução não oficial): “O ramipril e o ramiprilato inibem a ECA em seres humanos e em animais. A enzima conversora de angiotensina é uma peptidil dipeptidase que catalisa a conversão da angiotensina I na substância vasoconstritora angiotensina II. A angiotensina II também estimula a secreção de aldosterona pelo córtex adrenal.” Texto original em inglês: "Ramipril and ramiprilat inhibit ACE in human subjects and animals. Angiotensin converting enzyme is a peptidyl dipeptidase that catalyzes the conversion of angiotensin I to the vasoconstrictor substance, angiotensin II. Angiotensin II also stimulates aldosterone secretion by the adrenal cortex." ([DailyMed: ramipril prescribing information, Bryant Ranch Prepack](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=245d3580-77c6-4c0f-b324-c8514b792c59), versão de 2026-11-11; acessado em 2026-11-19). Segundo informações conhecidas, o ramipril é um inibidor da ECA. Ele reduz a angiotensina II e, com isso, pode influenciar o tônus e o remodelamento dos vasos. Esse efeito é relevante para a hipertensão arterial e para a proteção cerebrovascular.

A relação com a nova indicação é indireta. A hipertensão arterial sistêmica e a hipertensão pulmonar são doenças distintas, embora ambas envolvam alterações do tônus e da estrutura vascular. Por isso, mecanisticamente o sistema renina-angiotensina poderia ter algum papel. No entanto, a previsão para esta doença específica é apenas uma saída do modelo (TxGNN), sem ensaios clínicos nem literatura que a sustentem.

Como contexto, outra previsão para o mesmo fármaco, a hipertensão pulmonar por doença pulmonar e/ou hipóxia, tem um estudo em ratos. Nele, o ramipril atenuou os efeitos da hipóxia crônica sobre os vasos pulmonares (PMID 9200213). Esse achado é animal e relativo a outra doença, portanto não eleva o nível de evidência da indicação analisada aqui.

---

## Evidências de Ensaios Clínicos

Atualmente não há ensaios clínicos relacionados registrados.

---

## Evidências da Literatura

Atualmente não há literatura relacionada.

---

<!-- review:begin br-lt-20261225-ramipril-1 -->

## Ensaios clínicos registrados no Brasil

Esta tabela lista os ensaios clínicos intervencionais registrados no ClinicalTrials.gov que indicam Ramipril como intervenção estudada e que têm pelo menos um centro de pesquisa no Brasil. Ela não é a mesma coisa que a seção “Evidências de Ensaios Clínicos” desta página: aquela seção trata dos ensaios das indicações previstas pelo modelo, sem filtro de país, enquanto esta tabela responde se o medicamento tem ensaios registrados no Brasil. Os títulos dos ensaios e os nomes dos centros são transcritos do registro e não foram traduzidos. O registro de um ensaio não é evidência de que o medicamento funcione para aquela indicação e não altera o nível de evidência nem a recomendação desta página.

| Número de registro | Título do ensaio | Fase | Situação | Participantes | Centro de pesquisa no Brasil | Período |
|------|------|------|------|------|------|------|
| [NCT00153101](https://clinicaltrials.gov/study/NCT00153101) | Effectiveness and Safety of Ramipril Alone Compared With Telmisartan Alone and in Combination With Ramipril in Patients at High Risk for Cardiovascula… | Phase 4 | Completed | 31546 | 502.373.405 Boehringer Ingelheim Investigational Site · 502.373.412 Boehringer Ingelheim Investigational Site · 502.373.426 Boehringer Ingelheim Investigational Site e mais 23 | 2001-11 |
| [NCT00502242](https://clinicaltrials.gov/study/NCT00502242) | Study Evaluating The Effect Of Ramipril On Urinary Protein Excretion In Renal Transplant Patients Converted To Sirolimus | Phase 4 | Completed | 229 | Pfizer Investigational Site | 2007-12 – 2013-09 |
| [NCT02832973](https://clinicaltrials.gov/study/NCT02832973) | Sequential Nephron Blockade vs. Dual Blockade Renin-angiotensin System + Bisoprolol in Resistant Arterial Hypertension | Phase 4 | Completed | 72 | Juan Carlos Yugar-Toledo | 2015-09 – 2018-03 |
| [NCT02924727](https://clinicaltrials.gov/study/NCT02924727) | Prospective ARNI vs ACE Inhibitor Trial to DetermIne Superiority in Reducing Heart Failure Events After MI | Phase 3 | Completed | 5669 | Novartis Investigative Site | 2016-12-09 – 2021-02-26 |
| [NCT01321255](https://clinicaltrials.gov/study/NCT01321255) | Fixed Dose Combination Drug (Polypill)for Secondary Cardiovascular Prevention. | Phase 3 | Completed | 2118 | INOVAR Pesquisas clínicas · Centro de Pesquisa SeÇão de Hipeertensão e Nefrología - Instituto Dante Pazzanese · Nefrología Centro de Pesquisa Clínica do Hospital do Rim e Hipertensão e mais 2 | 2012-01 – 2014-06 |
| [NCT03979976](https://clinicaltrials.gov/study/NCT03979976) | Ramipril, Endothelial Function and Endothelial Progenitor Cells in Patients With Systemic Lupus Erythematosus | Phase 2/3 | Completed | 37 | Federal University of São Paulo | 2011-03 – 2013-09 |

Fonte: ClinicalTrials.gov (filtro AREA[LocationCountry]Brazil AND AREA[StudyType]INTERVENTIONAL); 6 registros encontrados, 6 exibidos, em ordem de fase e número de participantes. Consultado em 2026-12-25.

<!-- review:end br-lt-20261225-ramipril-1 -->

## Informações de Comercialização no Brasil

Os registros não trazem texto de indicação aprovada nem forma farmacêutica. Alguns nomes comerciais podem corresponder a associações, o que deve ser confirmado na bula.

<!-- licenses:begin -->

| Registro | Produto | Empresa detentora | Situação |
|------|------|------|------|
| 100330086 | NAPRIX | LIBBS FARMACÊUTICA LTDA | Ativo |
| 100330096 | NAPRIX A | LIBBS FARMACÊUTICA LTDA | Ativo |
| 100330178 | NAPRIX D | LIBBS FARMACÊUTICA LTDA | Ativo |
| 183260185 | RAMIPRIL | SANOFI MEDLEY FARMACÊUTICA LTDA. | Ativo |
| 100330094 | NAPRIX D | LIBBS FARMACÊUTICA LTDA | Cancelado |
| 100470443 | RAMIPRIL | SANDOZ DO BRASIL INDÚSTRIA FARMACÊUTICA LTDA | Cancelado |
| 100680953 | RAMIPRIL | NOVARTIS BIOCIENCIAS S.A | Cancelado |
| 101810590 | RAMIPRIL | MEDLEY INDÚSTRIA FARMACÊUTICA LTDA | Cancelado |
| 102350767 | RAMIPRIL + HIDROCLOROTIAZIDA | EMS S/A | Cancelado |
| 102980007 | RAMIPRIL | CRISTÁLIA PRODUTOS QUÍMICOS FARMACÊUTICOS LTDA. | Cancelado |
| 104650351 | ATENSEC | LABORATÓRIO NEO QUÍMICA COMÉRCIO E INDÚSTRIA LTDA | Cancelado |
| 105250022 | ECATOR | TORRENT DO BRASIL LTDA | Cancelado |
| 105250028 | ECATOR H | TORRENT DO BRASIL LTDA | Cancelado |
| 105250048 | RAMIPRIL + BESILATO DE ANLODIPINO | TORRENT DO BRASIL LTDA | Cancelado |
| 105250052 | ECATOR ANLO | TORRENT DO BRASIL LTDA | Cancelado |
| 105830439 | RAMIPRIL + HIDROCLOROTIAZIDA | GERMED FARMACEUTICA LTDA | Cancelado |
| 109740150 | RAMIZ A | BIOLAB SANUS FARMACÊUTICA LTDA | Cancelado |
| 109740156 | PRESSNOR | BIOLAB SANUS FARMACÊUTICA LTDA | Cancelado |
| 109740161 | PRESSNOR H | BIOLAB SANUS FARMACÊUTICA LTDA | Cancelado |
| 112130329 | RAMIPRIL | BIOSINTÉTICA FARMACÊUTICA LTDA | Cancelado |
| 113000150 | TRIATEC | SANOFI-AVENTIS FARMACÊUTICA LTDA | Cancelado |
| 113000159 | TRIATEC D | SANOFI-AVENTIS FARMACÊUTICA LTDA | Cancelado |
| 113001054 | RAMIPRIL | SANOFI-AVENTIS FARMACÊUTICA LTDA | Cancelado |
| 123520121 | RAMIPRIL | RANBAXY FARMACÊUTICA LTDA | Cancelado |
| 126750054 | RAMIPRIL | NOVA QUIMICA FARMACÊUTICA S/A | Cancelado |
| 135690308 | RAMIPRIL + HIDROCLOROTIAZIDA | EMS SIGMA PHARMA LTDA | Cancelado |
| 135690468 | RAMIPRESS HCT | EMS SIGMA PHARMA LTDA | Cancelado |
| 155840033 | RAMIPRIL | BRAINFARMA INDÚSTRIA QUÍMICA E FARMACÊUTICA S.A | Cancelado |
| 155840135 | ATENSEC | BRAINFARMA INDÚSTRIA QUÍMICA E FARMACÊUTICA S.A | Cancelado |
| 167730340 | RAMIPRIL + HIDROCLOROTIAZIDA | LEGRAND PHARMA INDÚSTRIA FARMACÊUTICA LTDA | Cancelado |

A tabela mostra até 30 registros (os ativos primeiro), de 32 registros nos dados. A lista completa está na consulta de medicamentos da ANVISA (https://consultas.anvisa.gov.br/#/medicamentos/).

<!-- licenses:end -->

<!-- review:begin br-lic-20261124b-ramipril-1 -->

> **Correção de verificação (2026-11-24)**: Texto original: “A lista abaixo mostra apenas os registros válidos. Há pelo menos 20 registros no total e a lista compilada pode ser parcial.” Removido: a afirmação de que a lista de registros seria parcial ou limitada a 20 não corresponde mais aos dados; a tabela desta seção é gerada por programa a partir dos dados abertos de medicamentos da ANVISA, e os números atualizados estão no resumo rápido. Fonte: [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv).

<!-- review:end br-lic-20261124b-ramipril-1 -->

---

<!-- review:begin br-lf-20261225-ramipril-1 -->

## Resumo dos fatos dos registros no Brasil

Esta tabela é gerada pelo programa a partir dos dados abertos de medicamentos da ANVISA usados neste relatório. Os dados de Ramipril têm 32 registros: 4 vigente(s) e 28 cancelado(s). Os números da tabela contam apenas os registros vigentes, e o texto da coluna de itens é transcrito da ANVISA, sem tradução.

| Categoria | Item (como consta na ANVISA) | Registros vigentes |
|------|------|------|
| Classe terapêutica | ANTI-HIPERTENSIVOS | 2 |
| Classe terapêutica | ANTI-HIPERTENSIVOS-ASSOCIACOES MEDICAMENTOSAS | 2 |
| Categoria regulatória | Novo | 2 |
| Categoria regulatória | Similar | 1 |
| Categoria regulatória | Genérico | 1 |
| Composição | Monofármaco | 2 |
| Composição | Associação | 2 |
| Empresa detentora | 61230314000175 - LIBBS FARMACÊUTICA LTDA | 3 |
| Empresa detentora | 10588595001092 - SANOFI MEDLEY FARMACÊUTICA LTDA. | 1 |

Fonte: dados abertos de medicamentos da ANVISA, conforme os dados usados neste relatório; contagem sobre 4 registros vigentes. O programa recalcula esta tabela sempre que os dados de registro mudam. Consultado em 2026-12-25.

<!-- review:end br-lf-20261225-ramipril-1 -->

## Considerações de Segurança

- **Contraindicações ou condições de risco registradas no grafo de conhecimento** (relações do grafo, não texto de bula): doença renal, doença hepática, doença da vesícula biliar, lúpus eritematoso sistêmico (inclusive pediátrico), neutropenia, agranulocitose, angioedema hereditário (inclusive com deficiência de C1 inibidor), distúrbios hipotensivos, doenças do tecido conjuntivo, doenças ósseas e cartilaginosas, obstrução da artéria renal, esclerodermia (localizada e sistêmica).
- **Interações medicamentosas** (100 interações encontradas; as mais relevantes entre as 20 listadas):
  - **Graves:** citrato de potássio e bicarbonato de potássio.
  - **Moderadas:** corticosteroides (hidrocortisona, dexametasona, betametasona, budesonida, triancinolona), antidiabéticos (metformina, glimepirida, clorpropamida, alogliptina, canagliflozina, dapagliflozina, empagliflozina), ácido acetilsalicílico, morfina, bupropiona, dronabinol, ácido picossulfúrico e polietilenoglicol com eletrólitos.

Para advertências e contraindicações oficiais, consulte a bula.

---

## Conclusão e Próximos Passos

**Decisão: Hold**

**Justificativa:**
- A previsão tem pontuação alta no modelo (0,9993), mas não há nenhum ensaio clínico nem publicação que estude diretamente essa forma de hipertensão pulmonar. O nível de evidência é L5 e a decisão é aguardar.

**Para prosseguir, é necessário:**
- Obter dados de mecanismo de ação e verificar a plausibilidade biológica na hipertensão pulmonar.
- Realizar busca bibliográfica dirigida e estudos pré-clínicos específicos para esta doença.
- Baixar e analisar a bula da ANVISA para avaliar advertências e contraindicações, em especial os riscos com hipotensão e função renal.
- Avaliar a compatibilidade de vias de administração e o perfil de segurança na população-alvo.

<!-- review:begin log -->

## Registro de verificação

Abaixo está o registro de verificação desta página: afirmações conferidas com os dados oficiais de registro (dados abertos de medicamentos da ANVISA). As correções se limitam a fatos básicos; as previsões do modelo, os níveis de evidência e as conclusões não foram reescritos. A frase que dizia não haver dados sobre o mecanismo de ação foi substituída por um trecho da bula oficial ou da base de dados citada (com tradução não oficial).

| Data da verificação | Item | Ação | Fonte |
|------|------|------|------|
| 2026-11-19 | Frase “não há dados sobre o mecanismo de ação” substituída por trecho da bula dos EUA | Frase sobre a falta de dados do mecanismo de ação substituída por um trecho com fonte | [DailyMed: ramipril prescribing information, Bryant Ranch Prepack](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=245d3580-77c6-4c0f-b324-c8514b792c59) |
| 2026-11-24 | Removido: “A lista abaixo mostra apenas os registros válidos. Há pelo menos 20 registros no total e a lista compilada pode ser parcial.” | Corrigido | [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-12-25 | Resumo dos fatos dos registros da ANVISA no Brasil (contagem sobre 4 registros vigentes) | Seção com fontes acrescentada | [ANVISA — dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-12-25 | Ensaios registrados no Brasil: 6 (selecionados no ClinicalTrials.gov pelo país do centro de pesquisa) | Seção com fontes acrescentada | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Aviso de isenção de responsabilidade

Este conteúdo é apenas para fins de pesquisa e não constitui aconselhamento médico.
É necessária validação clínica antes de qualquer aplicação clínica.

---


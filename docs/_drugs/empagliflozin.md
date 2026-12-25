---
layout: default
title: Empagliflozin
parent: Apenas Predição do Modelo (L5)
nav_order: 287
evidence_level: L5
indication_count: 3
monitor_inn: "EMPAGLIFLOZIN"
predicted_indications: ["focal stiff limb syndrome", "classic stiff person syndrome", "opsismodysplasia"]
last_modified_at: 2026-12-21
description: "Empagliflozin: nova indicação prevista, Síndrome do membro rígido focal (focal stiff limb syndrome) (nível de evidência L5). No Brasil, registros na ANVISA: 34 (ativos: 34)"
---

# Empagliflozin
{: .fs-9 }

Nível de evidência: **L5** | Indicações previstas: **3** 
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

## Empagliflozin: Síndrome do membro rígido focal (focal stiff limb syndrome)
{: .text-alpha }

## Resumo em Uma Frase

Empagliflozina é um inibidor do SGLT2, originalmente usado no tratamento do diabetes mellitus tipo 2.
O modelo TxGNN prevê que pode ser eficaz para a **síndrome do membro rígido focal (focal stiff limb syndrome)**,
mas atualmente há **0 ensaios clínicos** e **0 publicações** apoiando esta direção; trata-se apenas de uma previsão do modelo.

## Visão Geral Rápida

| Item | Conteúdo |
|------|------|
| Indicação Original | Não consta nos dados locais |
| Nova Indicação Prevista | Síndrome do membro rígido focal (focal stiff limb syndrome) |
| Pontuação de Previsão TxGNN | 0.9906 |
| Nível de Evidência | L5 |
| Situação no Mercado Brasileiro | Comercializado (registros ativos: 34 de 34) |
| Número de Registros | 34 (ativos: 34) |
| Decisão Recomendada | Hold |

Outras previsões do modelo, também sem qualquer evidência: síndrome da pessoa rígida clássica (0.9906) e opsismodisplasia (0.9903).

## Por que Esta Previsão é Razoável?

Segundo a seção “Mechanism of Action” da bula aprovada pela FDA dos EUA (Prescribing Information) para Empagliflozin (tradução não oficial): “A empagliflozina é um inibidor do SGLT2, o transportador predominante responsável pela reabsorção da glicose do filtrado glomerular de volta para a circulação. Ao inibir o SGLT2, a empagliflozina reduz a reabsorção renal da glicose filtrada e diminui o limiar renal para a glicose, aumentando assim a excreção urinária de glicose.” Texto original em inglês: "Empagliflozin is an inhibitor of SGLT2, the predominant transporter responsible for reabsorption of glucose from the glomerular filtrate back into the circulation. By inhibiting SGLT2, empagliflozin reduces renal reabsorption of filtered glucose and lowers the renal threshold for glucose, and thereby increases urinary glucose excretion." ([DailyMed: Jardiance (empagliflozin) prescribing information, Boehringer Ingelheim Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=faf3dd6a-9cd0-39c2-0d2e-232cb3f67565), versão de 2026-11-10; acessado em 2026-11-19). Segundo informações conhecidas, a empagliflozina inibe o cotransportador sódio-glicose tipo 2 (SGLT2) nos rins, reduzindo a reabsorção de glicose e a glicemia.

A análise do mecanismo **não identificou um vínculo biológico crível**. A síndrome do membro rígido focal é um distúrbio neurológico raro, de natureza provavelmente autoimune, associado a prejuízo da inibição GABAérgica (frequentemente com anticorpos anti-GAD65 ou anti-anfifisina). Não se conhece nenhuma via que ligue a inibição do SGLT2 a esse mecanismo.

A pontuação alta (0,9903) vem do modelo TxGNN (deep learning) e pode refletir semelhanças que o modelo aprendeu entre doenças relacionadas, como a autoimunidade anti-GAD associada ao diabetes, e não evidência biológica direta. A previsão deve ser tratada apenas como geradora de hipóteses. O mesmo raciocínio vale para a síndrome da pessoa rígida clássica. Para a opsismodisplasia (mutações em INPPL1/SHIP2, via de sinalização da insulina), a sobreposição temática é tênue e o uso pediátrico levantaria preocupações de segurança (depleção de volume, cetoacidose, efeitos sobre o crescimento).

<!-- review:begin br-lt-20261225-empagliflozin-1 -->

## Ensaios clínicos registrados no Brasil

Esta tabela lista os ensaios clínicos intervencionais registrados no ClinicalTrials.gov que indicam Empagliflozin como intervenção estudada e que têm pelo menos um centro de pesquisa no Brasil. Ela não é a mesma coisa que a seção “Evidências de Ensaios Clínicos” desta página: aquela seção trata dos ensaios das indicações previstas pelo modelo, sem filtro de país, enquanto esta tabela responde se o medicamento tem ensaios registrados no Brasil. Os títulos dos ensaios e os nomes dos centros são transcritos do registro e não foram traduzidos. O registro de um ensaio não é evidência de que o medicamento funcione para aquela indicação e não altera o nível de evidência nem a recomendação desta página.

| Número de registro | Título do ensaio | Fase | Situação | Participantes | Centro de pesquisa no Brasil | Período |
|------|------|------|------|------|------|------|
| [NCT04523064](https://clinicaltrials.gov/study/NCT04523064) | POST-CABGDM: Empagliflozin in Perioperative CABG | Phase 4 | Completed | 155 | University of Sao Paulo Medical School - The Heart Institute | 2020-09-22 – 2024-01-30 |
| [NCT04117763](https://clinicaltrials.gov/study/NCT04117763) | Effect of Empagliflozin on Ventricular Repolarization. | Phase 4 | Completed | 90 | InCor | 2019-10-04 – 2024-03-31 |
| [NCT05037695](https://clinicaltrials.gov/study/NCT05037695) | SGLT-2 Inhibitors in Prevention of Post-procedural Renal and Cardiovascular Complications aFter PCI Among Patients With Diabetes Mellitus and Coronary… | Phase 4 | Unknown | 40 | Instituto do Coracao - HCFMUSP | 2021-07-21 – 2022-12 |
| [NCT07064473](https://clinicaltrials.gov/study/NCT07064473) | EASi-PROTKT™ - A Study to Test Vicadrostat (BI 690517) Taken Together With Empagliflozin in People With Type 2 Diabetes, High Blood Pressure, and Card… | Phase 3 | Recruiting | 11800 | Centro de Pesquisa Clínica do Coração · Centro de Pesquisa do Hospital Evangelico de Belo Horizonte · AngioKormann Blumenau e mais 20 | 2025-07-22 – 2029-12-21 |
| [NCT06531824](https://clinicaltrials.gov/study/NCT06531824) | EASi-KIDNEY™ (The Studies of Heart & Kidney Protection With BI 690517 in Combination With Empagliflozin) | Phase 3 | Active Not Recruiting | 8371 | Centro de Pesquisa Clínica do Coração · Santa Casa de Belo Horizonte · Centro de Pesquisa do Hospital Evangelico de Belo Horizonte e mais 29 | 2024-08-30 – 2026-12-31 |
| [NCT01131676](https://clinicaltrials.gov/study/NCT01131676) | BI 10773 (Empagliflozin) Cardiovascular Outcome Event Trial in Type 2 Diabetes Mellitus Patients (EMPA-REG OUTCOME). | Phase 3 | Completed | 7064 | 1245.25.55014 Boehringer Ingelheim Investigational Site · 1245.25.55019 Boehringer Ingelheim Investigational Site · 1245.25.55007 Boehringer Ingelheim Investigational Site e mais 22 | 2010-07 – 2015-04 |
| [NCT06424288](https://clinicaltrials.gov/study/NCT06424288) | A Study to Test Whether Vicadrostat in Combination With Empagliflozin Helps People With Heart Failure | Phase 3 | Recruiting | 6712 | Centro de Pesquisa Clínica do Coração · Hospital Felicio Rocho · Hospital Vera Cruz e mais 39 | 2024-06-17 – 2028-05-22 |
| [NCT04509674](https://clinicaltrials.gov/study/NCT04509674) | EMPACT-MI: A Study to Test Whether Empagliflozin Can Lower the Risk of Heart Failure and Death in People Who Had a Heart Attack (Myocardial Infarction… | Phase 3 | Completed | 6522 | JMF Clinica Do Coracao LTDA · Hospital Santa Isabel · Hospital Madre Teresa e mais 23 | 2020-12-16 – 2023-11-05 |
| [NCT03057951](https://clinicaltrials.gov/study/NCT03057951) | EMPagliflozin outcomE tRial in Patients With chrOnic heaRt Failure With Preserved Ejection Fraction (EMPEROR-Preserved) | Phase 3 | Completed | 5988 | FGM - Clínica Paulista de Doenças Cardiovasculares · Hospital Felicio Rocho · Hospital Vera Cruz e mais 34 | 2017-03-02 – 2021-04-26 |
| [NCT06935370](https://clinicaltrials.gov/study/NCT06935370) | A Study to Test Whether Vicadrostat (BI 690517) in Combination With Empagliflozin Helps People With Heart Failure and a Weak Pumping Function of the L… | Phase 3 | Recruiting | 4200 | Hospital Sirio Libanes · Hospital Felicio Rocho · Cardresearch Cardiologia Assistencial e de Pesquisas Ltda e mais 35 | 2025-05-20 – 2029-02-22 |
| [NCT03057977](https://clinicaltrials.gov/study/NCT03057977) | EMPagliflozin outcomE tRial in Patients With chrOnic heaRt Failure With Reduced Ejection Fraction (EMPEROR-Reduced) | Phase 3 | Completed | 3730 | Hospital Felicio Rocho · Hospital Vera Cruz · Cardresearch Cardiologia Assistencial e de Pesquisas Ltda e mais 35 | 2017-03-06 – 2020-05-28 |
| [NCT06024746](https://clinicaltrials.gov/study/NCT06024746) | A Study to Determine the Efficacy and Safety of Finerenone and SGLT2i in Combination in Hospitalized Patients With Heart Failure (CONFIRMATION-HF) | Phase 3 | Recruiting | 1500 | CON-21036, Rio Branco, Acre · CON-21064, Arapiraca, Alagoas, Brazil · Fortaleza, Ceará Investigative Site CON-21076 e mais 47 | 2024-07-09 – 2027-11 |

Fonte: ClinicalTrials.gov (filtro AREA[LocationCountry]Brazil AND AREA[StudyType]INTERVENTIONAL); 26 registros encontrados, 12 exibidos, em ordem de fase e número de participantes. Consultado em 2026-12-25.

<!-- review:end br-lt-20261225-empagliflozin-1 -->

## Informações de Comercialização no Brasil

<!-- licenses:begin -->

| Registro | Produto | Empresa detentora | Situação |
|------|------|------|------|
| 100330234 | EMPATIQ | LIBBS FARMACÊUTICA LTDA | Ativo |
| 100431588 | EMP | EUROFARMA LABORATORIOS S.A. | Ativo |
| 100431593 | EMPAGLIFLOZINA | EUROFARMA LABORATORIOS S.A. | Ativo |
| 102351414 | GLEMPA | EMS S/A | Ativo |
| 102351416 | EMPAGLIFLOZINA | EMS S/A | Ativo |
| 102351486 | EMPAGLIFLOZINA + LINAGLIPTINA | EMS S/A | Ativo |
| 102980617 | EMFLOZ | CRISTÁLIA PRODUTOS QUÍMICOS FARMACÊUTICOS LTDA. | Ativo |
| 103670172 | JARDIANCE | BOEHRINGER INGELHEIM DO BRASIL QUÍMICA E FARMACÊUT | Ativo |
| 103670176 | GLYXAMBI | BOEHRINGER INGELHEIM DO BRASIL QUÍMICA E FARMACÊUT | Ativo |
| 103670178 | JARDIANCE DUO | BOEHRINGER INGELHEIM DO BRASIL QUÍMICA E FARMACÊUT | Ativo |
| 104971585 | EMPAGLIFLOZINA | UNIÃO QUÍMICA FARMACÊUTICA NACIONAL S/A | Ativo |
| 104971586 | ZAEMP | UNIÃO QUÍMICA FARMACÊUTICA NACIONAL S/A | Ativo |
| 105250136 | EMPAGLIFLOZINA | TORRENT DO BRASIL LTDA | Ativo |
| 105250137 | EPAG | TORRENT DO BRASIL LTDA | Ativo |
| 105350259 | EMPAGLIFLOZINA | LABORATÓRIO GLOBO SA | Ativo |
| 105730196 | EMPRELIA | ACHÉ LABORATÓRIOS FARMACÊUTICOS S.A | Ativo |
| 105831024 | EMPAGLIFLOZINA | GERMED FARMACEUTICA LTDA | Ativo |
| 105831026 | EMPAFLO | GERMED FARMACEUTICA LTDA | Ativo |
| 109170149 | EMPAGLIFLOZINA | MEDQUIMICA INDUSTRIA FARMACEUTICA LTDA. | Ativo |
| 109170150 | GLUZERA | MEDQUIMICA INDUSTRIA FARMACEUTICA LTDA. | Ativo |
| 123520304 | EMPAGLIFLOZINA | RANBAXY FARMACÊUTICA LTDA | Ativo |
| 125680391 | EMPAGLIFLOZINA | PRATI DONADUZZI & CIA LTDA | Ativo |
| 135170096 | EMPAGLIFLOZINA | ALTHAIA S.A. INDUSTRIA FARMACEUTICA | Ativo |
| 138450009 | EMPAGLIFLOZINA | SANUSPHAR PESQUISA E DESENVOVIMENTO LTDA | Ativo |
| 138450010 | ARDIC | SANUSPHAR PESQUISA E DESENVOVIMENTO LTDA | Ativo |
| 138450011 | EMBARD | SANUSPHAR PESQUISA E DESENVOVIMENTO LTDA | Ativo |
| 151430102 | EMPAGLIFLOZINA | DR. REDDYS FARMACÊUTICA DO BRASIL LTDA | Ativo |
| 154230372 | EMPAGLIFLOZINA | GEOLAB INDÚSTRIA FARMACÊUTICA S/A | Ativo |
| 155730076 | DIAXEMP | TEVA FARMACÊUTICA LTDA. | Ativo |
| 155840730 | EMPAGLIFLOZINA | BRAINFARMA INDÚSTRIA QUÍMICA E FARMACÊUTICA S.A | Ativo |

A tabela mostra até 30 registros (os ativos primeiro), de 34 registros nos dados. A lista completa está na consulta de medicamentos da ANVISA (https://consultas.anvisa.gov.br/#/medicamentos/).

<!-- licenses:end -->

<!-- review:begin br-lic-20261106-empagliflozin-1 -->

> **Correção de verificação (2026-11-24)**: Texto original: “Há 8 registros válidos no total; são listados os 5 principais.” Removido: a frase descrevia quantos registros a tabela antiga mostrava; a tabela de registros desta seção agora é gerada por programa a partir dos dados abertos de medicamentos da ANVISA (os ativos primeiro), e os números atualizados estão no resumo rápido. Fonte: [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv).

<!-- review:end br-lic-20261106-empagliflozin-1 -->

 Os registros constam como produto isolado nos dados compilados.

<!-- review:begin br-lf-20261225-empagliflozin-1 -->

## Resumo dos fatos dos registros no Brasil

Esta tabela é gerada pelo programa a partir dos dados abertos de medicamentos da ANVISA usados neste relatório. Os dados de Empagliflozin têm 34 registros: 34 vigente(s) e 0 cancelado(s). Os números da tabela contam apenas os registros vigentes, e o texto da coluna de itens é transcrito da ANVISA, sem tradução.

| Categoria | Item (como consta na ANVISA) | Registros vigentes |
|------|------|------|
| Classe terapêutica | ANTIDIABETICOS | 34 |
| Categoria regulatória | Genérico | 17 |
| Categoria regulatória | Similar | 14 |
| Categoria regulatória | Novo | 3 |
| Composição | Monofármaco | 31 |
| Composição | Associação | 3 |
| Empresa detentora | 57507378000365 - EMS S/A | 3 |
| Empresa detentora | 60831658000177 - BOEHRINGER INGELHEIM DO BRASIL QUÍMICA E FARMACÊUTICA LTDA. | 3 |
| Empresa detentora | 36130126000128 - SANUSPHAR PESQUISA E DESENVOVIMENTO LTDA | 3 |
| Empresa detentora | 61190096000192 - EUROFARMA LABORATORIOS S.A. | 2 |
| Empresa detentora | 60665981000118 - UNIÃO QUÍMICA FARMACÊUTICA NACIONAL S/A | 2 |
| Empresa detentora | mais 17 itens | 21 |

Fonte: dados abertos de medicamentos da ANVISA, conforme os dados usados neste relatório; contagem sobre 34 registros vigentes. O programa recalcula esta tabela sempre que os dados de registro mudam. Consultado em 2026-12-25.

<!-- review:end br-lf-20261225-empagliflozin-1 -->

## Considerações de Segurança

- **Interações Medicamentosas**: foram identificadas 100 interações no total; a maioria dos exemplos é de gravidade moderada. Entre as principais: fenilefrina, acebutolol, acetazolamida, formoterol, pseudoefedrina, nifedipino, epinefrina, etinilestradiol, hidrocortisona, salbutamol, etanol, furosemida e fosinopril. Há também interações menores com corticoides tópicos (hidrocortisona tópica e alclometasona tópica).

Para advertências e contraindicações, consulte a bula.

## Conclusão e Próximos Passos

**Decisão: Hold**

**Justificativa:**
- Não há ensaios clínicos nem publicações para nenhuma das indicações previstas, e não se identificou vínculo mecanístico crível. A pontuação alta do modelo, isoladamente, não sustenta avanço.

**Para prosseguir, é necessário:**
- Obter os dados de mecanismo de ação da empagliflozina e reavaliar o vínculo biológico com a doença prevista
- Baixar e analisar a bula na ANVISA (advertências e contraindicações), etapa que bloqueia a triagem de segurança
- Realizar revisão da literatura e estudos pré-clínicos que abordem diretamente a síndrome do membro rígido focal
- Avaliar a plausibilidade clínica frente a alternativas terapêuticas imunomoduladoras já utilizadas nessas síndromes

<!-- review:begin log -->

## Registro de verificação

Abaixo está o registro de verificação desta página: afirmações conferidas com os dados oficiais de registro (dados abertos de medicamentos da ANVISA). As correções se limitam a fatos básicos; as previsões do modelo, os níveis de evidência e as conclusões não foram reescritos. A frase que dizia não haver dados sobre o mecanismo de ação foi substituída por um trecho da bula oficial ou da base de dados citada (com tradução não oficial).

| Data da verificação | Item | Ação | Fonte |
|------|------|------|------|
| 2026-11-24 | Removido: “Há 8 registros válidos no total; são listados os 5 principais.” | Corrigido (revisado em 2026-11-24; versão anterior guardada no registro) | [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-11-19 | Frase “não há dados sobre o mecanismo de ação” substituída por trecho da bula dos EUA | Frase sobre a falta de dados do mecanismo de ação substituída por um trecho com fonte | [DailyMed: Jardiance (empagliflozin) prescribing information, Boehringer Ingelheim Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=faf3dd6a-9cd0-39c2-0d2e-232cb3f67565) |
| 2026-12-25 | Resumo dos fatos dos registros da ANVISA no Brasil (contagem sobre 34 registros vigentes) | Seção com fontes acrescentada | [ANVISA — dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-12-25 | Ensaios registrados no Brasil: 12 (selecionados no ClinicalTrials.gov pelo país do centro de pesquisa) | Seção com fontes acrescentada | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Aviso de isenção de responsabilidade

Este conteúdo é apenas para fins de pesquisa e não constitui aconselhamento médico.
É necessária validação clínica antes de qualquer aplicação clínica.

---


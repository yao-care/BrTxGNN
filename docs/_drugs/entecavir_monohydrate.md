---
layout: default
title: Entecavir Monohydrate
parent: Apenas Predição do Modelo (L5)
nav_order: 362
evidence_level: L5
indication_count: 9
drugbank_id: DB00442
monitor_inn: "Entecavir"
predicted_indications: ["chronic hepatitis C virus infection", "HIV infectious disease", "hepatitis C virus infection", "feline acquired immunodeficiency syndrome", "simian immunodeficiency virus infection", "neurodevelopmental disorder with ataxic gait, absent speech, and decreased cortical white matter", "hepatitis, viral, animal", "hepatitis E virus infection", "hepatitis A virus infection"]
last_modified_at: 2026-12-22
description: "Entecavir Monohydrate: nova indicação prevista, Infecção crônica pelo vírus da hepatite C (chronic hepatitis C virus infection) (nível de evidência L5)."
---

# Entecavir Monohydrate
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

## Entecavir Monohydrate: Infecção crônica pelo vírus da hepatite C (chronic hepatitis C virus infection)
{: .text-alpha }

## Resumo em Uma Frase

Entecavir é um antiviral análogo nucleosídeo que inibe a replicação viral.
O modelo TxGNN prevê que pode ser eficaz para **infecção crônica pelo vírus da hepatite C (chronic hepatitis C virus infection)**, mas os dados compilados para este relatório trazem apenas **2 ensaios clínicos** indiretos (em coinfecção HCV/HBV) e nenhum estudo que teste o entecavir contra o HCV propriamente dito.

## Visão Geral Rápida

| Item | Conteúdo |
|------|------|
| Indicação Original | ANTIVIROTICOS (INIBE REPLICACAO VIROTICA) |
| Nova Indicação Prevista | Infecção crônica pelo vírus da hepatite C (chronic hepatitis C virus infection) |
| Pontuação de Previsão TxGNN | 0.9998 |
| Nível de Evidência | L5 |
| Situação no Mercado Brasileiro | Comercializado (registros ativos: 1 de 1) |
| Número de Registros | 1 (ativos: 1) |
| Decisão Recomendada | Hold |

## Por que Esta Previsão é Razoável?

Segundo as seções “Mechanism of Action” e “Microbiology” da bula aprovada pela FDA dos EUA (Prescribing Information) para Entecavir Monohydrate (tradução não oficial): “O entecavir é um medicamento antiviral contra o vírus da hepatite B. […] O entecavir, um análogo do nucleosídeo desoxiguanosina com atividade contra a transcriptase reversa (rt) do HBV, é eficientemente fosforilado à forma trifosfato ativa, que tem meia-vida intracelular de 15 horas. Ao competir com o substrato natural trifosfato de desoxiguanosina, o trifosfato de entecavir inibe funcionalmente todas as três atividades da transcriptase reversa do HBV: iniciação (priming) de bases, transcrição reversa da fita negativa a partir do RNA mensageiro pré-genômico e síntese da fita positiva do DNA do HBV.” Texto original em inglês: "Entecavir is an antiviral drug against hepatitis B virus. […] Entecavir, a deoxyguanosine nucleoside analogue with activity against HBV reverse transcriptase (rt), is efficiently phosphorylated to the active triphosphate form, which has an intracellular half-life of 15 hours. By competing with the natural substrate deoxyguanosine triphosphate, entecavir triphosphate functionally inhibits all three activities of the HBV reverse transcriptase: base priming, reverse transcription of the negative strand from the pregenomic messenger RNA, and synthesis of the positive strand of HBV DNA." ([DailyMed: Baraclude (entecavir) prescribing information, E.R. Squibb & Sons, L.L.C.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=046e61c9-9298-4b2e-b76e-b26b81fecd20), versão de 2019-11-06; acessado em 2026-12-21). Segundo informações conhecidas, o entecavir é um análogo nucleosídeo da guanosina que inibe a polimerase do vírus da hepatite B (HBV), bloqueando o início da síntese, a transcrição reversa e a síntese do DNA viral.

O vírus da hepatite C (HCV) é um vírus de RNA, replicado pela polimerase NS5B (RNA-dependente), e não há atividade conhecida do entecavir contra ela. Ou seja, o vínculo mecanístico é fraco. Os dois ensaios disponíveis envolvem pacientes coinfectados HCV/HBV, nos quais o análogo nucleosídeo serve para tratar ou prevenir a reativação do HBV durante o tratamento do HCV, e não para combater o HCV.

A pontuação elevada do modelo provavelmente reflete a proximidade entre doenças hepáticas virais no contexto da rede de dados, e não evidência de eficácia anti-HCV. Por isso, a previsão deve ser tratada com cautela.

## Evidências de Ensaios Clínicos

| Número do Ensaio | Fase | Status | Participantes | Principais Achados |
|---------|------|------|------|---------|
| [NCT02555943](https://clinicaltrials.gov/study/NCT02555943) | Phase 2/3 | Concluído | 23 | Estudo prospectivo de antivirais de ação direta em coinfecção HCV/HBV, focado na incidência e nos fatores de risco de reativação do HBV. Não testa o entecavir contra o HCV. |
| [NCT04405011](https://clinicaltrials.gov/study/NCT04405011) | Não se aplica | Desconhecido | 60 | Ensaio randomizado, aberto, de três braços, sobre profilaxia com análogo nucleos(t)ídico (12 vs. 24 semanas) para prevenir a reativação do HBV durante o tratamento do HCV. O desfecho é o HBV, não o HCV. |

## Evidências da Literatura

| PMID | Ano | Tipo | Periódico | Principais Achados |
|------|-----|------|------|---------|
| [34864158](https://pubmed.ncbi.nlm.nih.gov/34864158/) | 2022 | Ensaio randomizado | Clin Gastroenterol Hepatol | O entecavir previne a reativação do HBV durante o uso de antivirais de ação direta na coinfecção HCV/HBV. |
| [36146665](https://pubmed.ncbi.nlm.nih.gov/36146665/) | 2022 | Coorte | Viruses | Reativação do HCV em pacientes anti-HCV positivos com hepatite B crônica tratados com análogos nucleos(t)ídicos (n=66). |
| [29194858](https://pubmed.ncbi.nlm.nih.gov/29194858/) | 2018 | Observacional | J Viral Hepat | Baixa incidência de reativação do HBV em pacientes com hepatite C tratados com antivirais de ação direta. |
| [28230928](https://pubmed.ncbi.nlm.nih.gov/28230928/) | 2017 | Observacional | J Gastroenterol Hepatol | Risco de reativação do HBV durante o tratamento do HCV com antivirais de ação direta. |
| [24773464](https://pubmed.ncbi.nlm.nih.gov/24773464/) | 2014 | Revisão | Expert Opin Pharmacother | Avanços no tratamento da coinfecção HBV/HCV. |
| [16937041](https://pubmed.ncbi.nlm.nih.gov/16937041/) | 2006 | Revisão | Wien Med Wochenschr | Tratamento atual e perspectivas nas hepatites B e C crônicas. |
| [25027705](https://pubmed.ncbi.nlm.nih.gov/25027705/) | 2014 | Revisão | Minerva Gastroenterol Dietol | Antivirais para hepatites B e C e seus efeitos na função renal. |

<!-- review:begin br-lt-20261225-entecavir_monohydrate-1 -->

## Ensaios clínicos registrados no Brasil

Esta tabela lista os ensaios clínicos intervencionais registrados no ClinicalTrials.gov que indicam Entecavir Monohydrate como intervenção estudada e que têm pelo menos um centro de pesquisa no Brasil. Ela não é a mesma coisa que a seção “Evidências de Ensaios Clínicos” desta página: aquela seção trata dos ensaios das indicações previstas pelo modelo, sem filtro de país, enquanto esta tabela responde se o medicamento tem ensaios registrados no Brasil. Os títulos dos ensaios e os nomes dos centros são transcritos do registro e não foram traduzidos. O registro de um ensaio não é evidência de que o medicamento funcione para aquela indicação e não altera o nível de evidência nem a recomendação desta página.

| Número de registro | Título do ensaio | Fase | Situação | Participantes | Centro de pesquisa no Brasil | Período |
|------|------|------|------|------|------|------|
| [NCT00371150](https://clinicaltrials.gov/study/NCT00371150) | Effect of Entecavir in Blacks/African Americans and Hispanics With Chronic Hepatitis B Virus (HBV) Infection | Phase 4 | Completed | 131 | Local Institution | 2006-11 – 2011-03 |
| [NCT00410072](https://clinicaltrials.gov/study/NCT00410072) | Entecavir Plus Tenofovir Combination Therapy Versus Entecavir Monotherapy in Naive Subjects With Chronic Hepatitis B | Phase 3 | Completed | 669 | Local Institution | 2007-04 – 2010-10 |
| [NCT00410202](https://clinicaltrials.gov/study/NCT00410202) | Entecavir Plus Adefovir Combination Therapy Versus Entecavir Monotherapy vs Therapy With Adefovir Plus Lamivudine for Chronic Hepatitis B Infected Sub… | Phase 3 | Completed | 629 | Local Institution | 2008-03 – 2012-07 |
| [NCT00065507](https://clinicaltrials.gov/study/NCT00065507) | Comparison of Entecavir to Adefovir in Chronic Hepatitis B Virus (HBV) Patients With Hepatic Decompensation | Phase 3 | Completed | 195 | Local Institution | 2003-08 – 2013-05 |
| [NCT00395018](https://clinicaltrials.gov/study/NCT00395018) | Antiviral Activity of Entecavir in Patients Receiving Liver Transplant Due to Chronic Hepatitis B Virus Infection | Phase 3 | Completed | 109 | Local Institution | 2007-04 – 2011-03 |
| [NCT00423891](https://clinicaltrials.gov/study/NCT00423891) | A Study of Entecavir in Pediatric Patients With Chronic Hepatitis B Virus (HBV)-Infection | Phase 1/2 | Completed | 64 | Local Institution | 2007-06-30 – 2017-09-04 |
| [NCT04535544](https://clinicaltrials.gov/study/NCT04535544) | A Study of JNJ-73763989 + Nucleos(t)Ide Analog in Participants Co-Infected With Hepatitis B and Hepatitis D Virus | Phase 2 | Completed | 52 | Centro Oncológico De Roraima · Fundacao De Medicina Tropical Doutor Heitor Vieira Dourado · Cepem - Centro de Pesquisa Em Medicina Tropical | 2020-09-17 – 2025-03-05 |

Fonte: ClinicalTrials.gov (filtro AREA[LocationCountry]Brazil AND AREA[StudyType]INTERVENTIONAL); 7 registros encontrados, 7 exibidos, em ordem de fase e número de participantes. Consultado em 2026-12-25.

<!-- review:end br-lt-20261225-entecavir_monohydrate-1 -->

## Informações de Comercialização no Brasil

<!-- licenses:begin -->

| Registro | Produto | Situação |
|------|------|------|
| 112090141 | ENTECAVIR | Ativo |

<!-- licenses:end -->

<!-- review:begin br-lf-20261225-entecavir_monohydrate-1 -->

## Resumo dos fatos dos registros no Brasil

Esta tabela é gerada pelo programa a partir dos dados abertos de medicamentos da ANVISA usados neste relatório. Os dados de Entecavir Monohydrate têm 1 registro: 1 vigente(s) e 0 cancelado(s). Os números da tabela contam apenas os registros vigentes, e o texto da coluna de itens é transcrito da ANVISA, sem tradução.

| Categoria | Item (como consta na ANVISA) | Registros vigentes |
|------|------|------|
| Classe terapêutica | ANTIVIROTICOS (INIBE REPLICACAO VIROTICA) | 1 |

Fonte: dados abertos de medicamentos da ANVISA, conforme os dados usados neste relatório; contagem sobre 1 registro vigente. O programa recalcula esta tabela sempre que os dados de registro mudam. Consultado em 2026-12-25.

<!-- review:end br-lf-20261225-entecavir_monohydrate-1 -->

## Considerações de Segurança

Consulte a bula para informações de segurança.

## Conclusão e Próximos Passos

**Decisão: Hold**

**Justificativa:**
- Nenhum ensaio ou publicação estuda o entecavir como tratamento da hepatite C; as evidências tratam do manejo do HBV em pessoas com HCV. Não há plausibilidade mecanística, e a pontuação alta do modelo não é respaldada por dados reais. Por isso, o nível de evidência é L5.

**Para prosseguir, é necessário:**
- Dados de mecanismo de ação e de atividade in vitro contra o HCV, caso se queira sustentar a hipótese
- Informações de segurança da bula da ANVISA (advertências e contraindicações)
- Estudos que avaliem diretamente o entecavir contra o HCV, dado que já existem antivirais de ação direta altamente eficazes para a hepatite C

<!-- review:begin log -->

## Registro de verificação

Abaixo está o registro de verificação desta página: afirmações conferidas com os dados oficiais de registro (dados abertos de medicamentos da ANVISA). As correções se limitam a fatos básicos; as previsões do modelo, os níveis de evidência e as conclusões não foram reescritos. A frase que dizia não haver dados sobre o mecanismo de ação foi substituída por um trecho da bula oficial ou da base de dados citada (com tradução não oficial).

| Data da verificação | Item | Ação | Fonte |
|------|------|------|------|
| 2026-12-21 | Frase “não há dados sobre o mecanismo de ação” substituída por trecho da bula dos EUA | Frase sobre a falta de dados do mecanismo de ação substituída por um trecho com fonte | [DailyMed: Baraclude (entecavir) prescribing information, E.R. Squibb & Sons, L.L.C.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=046e61c9-9298-4b2e-b76e-b26b81fecd20) |
| 2026-12-25 | Resumo dos fatos dos registros da ANVISA no Brasil (contagem sobre 1 registro vigente) | Seção com fontes acrescentada | [ANVISA — dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-12-25 | Ensaios registrados no Brasil: 7 (selecionados no ClinicalTrials.gov pelo país do centro de pesquisa) | Seção com fontes acrescentada | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Aviso de isenção de responsabilidade

Este conteúdo é apenas para fins de pesquisa e não constitui aconselhamento médico.
É necessária validação clínica antes de qualquer aplicação clínica.

---


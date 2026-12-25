---
layout: default
title: Irinotecan Trihydrate Hydrochloride
parent: Apenas Predição do Modelo (L5)
nav_order: 500
evidence_level: L5
indication_count: 1
drugbank_id: DB00762
monitor_inn: "Irinotecan"
predicted_indications: ["female breast carcinoma"]
last_modified_at: 2026-12-22
description: "Irinotecan Trihydrate Hydrochloride: nova indicação prevista, carcinoma de mama feminino (female breast carcinoma) (nível de evidência L5). Indicação original: ANTINEOPLASICO"
---

# Irinotecan Trihydrate Hydrochloride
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

## Irinotecan Trihydrate Hydrochloride: carcinoma de mama feminino (female breast carcinoma)
{: .text-alpha }

## Resumo em Uma Frase

Irinotecano é um antineoplásico inibidor de topoisomerase I, com registros ativos no Brasil.
O modelo TxGNN prevê que pode ser eficaz para **carcinoma de mama feminino (female breast carcinoma)**, com apoio de **1 ensaio clínico de Fase 1 específico em mama** (n=12), outros ensaios de tumores sólidos que não isolam o câncer de mama e **publicações** centradas sobretudo no conjugado anticorpo-fármaco sacituzumabe govitecano, que usa o metabólito ativo do irinotecano.

## Visão Geral Rápida

| Item | Conteúdo |
|------|------|
| Indicação Original | ANTINEOPLASICO; AGENTES ANTINEOPLÁSICOS |
| Nova Indicação Prevista | carcinoma de mama feminino (female breast carcinoma) |
| Pontuação de Previsão TxGNN | 0.9908 |
| Nível de Evidência | L5 |
| Situação no Mercado Brasileiro | Comercializado (registros ativos: 14 de 15) |
| Número de Registros | 15 (ativos: 14) |
| Decisão Recomendada | Hold |

## Por que Esta Previsão é Razoável?

Segundo a seção “Mechanism of Action” da bula aprovada pela FDA dos EUA (Prescribing Information) para Irinotecan Trihydrate Hydrochloride (tradução não oficial): “O irinotecano é um derivado da camptotecina. As camptotecinas interagem especificamente com a enzima topoisomerase I, que alivia a tensão torcional no DNA ao induzir quebras reversíveis de fita simples. O irinotecano e seu metabólito ativo SN-38 ligam-se ao complexo topoisomerase I-DNA e impedem a religação dessas quebras de fita simples.” Texto original em inglês: "Irinotecan is a derivative of camptothecin. Camptothecins interact specifically with the enzyme topoisomerase I, which relieves torsional strain in DNA by inducing reversible single-strand breaks. Irinotecan and its active metabolite SN-38 bind to the topoisomerase I-DNA complex and prevent religation of these single-strand breaks." ([DailyMed: Camptosar (irinotecan hydrochloride) prescribing information, Pharmacia & Upjohn Company LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=e518dfc6-7e93-4fee-a66c-51e1ab71c056), versão de 2026-05-12; acessado em 2026-12-21). Pelo conhecimento farmacológico geral, o irinotecano é um pró-fármaco convertido por carboxilesterases em SN-38, um inibidor de topoisomerase I que causa dano ao DNA na fase S e apoptose em células tumorais de divisão rápida. Isso oferece uma justificativa plausível de atividade no carcinoma de mama.

O SN-38 é clinicamente validado no câncer de mama por meio do sacituzumabe govitecano, um conjugado anticorpo-fármaco anti-Trop-2, com dados de Fase 1/2 em câncer de mama triplo-negativo metastático e o estudo de Fase 3 TROPiCS-02 na doença HR+/HER2-. Isso apoia a classe do alvo e da carga citotóxica, mas **não demonstra** que o irinotecano sistêmico funcione em câncer de mama, pois o conjugado altera distribuição, exposição e toxicidade.

O escore do TxGNN (0,9908) é uma previsão computacional e não conta como evidência clínica. Não há, nos dados compilados, ensaio de Fase 2 ou 3 randomizado de irinotecano em câncer de mama.

## Evidências de Ensaios Clínicos

| Número do Ensaio | Fase | Status | Participantes | Principais Achados |
|---------|------|------|------|---------|
| [NCT00083148](https://clinicaltrials.gov/study/NCT00083148) | Phase 1 | Concluído | 12 | Irinotecano seguido de capecitabina em carcinoma de mama avançado; único ensaio com irinotecano em população específica de mama, limitado a segurança e dose |
| [NCT00031681](https://clinicaltrials.gov/study/NCT00031681) | Phase 1 | Concluído | 41 | UCN-01 com irinotecano em tumores sólidos resistentes e câncer de mama triplo-negativo recorrente; segurança e dose da combinação |
| [NCT00004095](https://clinicaltrials.gov/study/NCT00004095) | Phase 1 | Concluído | 38 | Irinotecano com gencitabina em tumores sólidos; sem coorte dedicada à mama |
| [NCT02419495](https://clinicaltrials.gov/study/NCT02419495) | Phase 1 | Terminado | 221 | Selinexor com diversas quimioterapias em neoplasias avançadas; inclusão de irinotecano e de pacientes com mama não confirmada |
| [NCT05453825](https://clinicaltrials.gov/study/NCT05453825) | Phase 2 | Desconhecido | 180 | Estudo basket de navicixizumabe isolado ou com paclitaxel ou irinotecano, incluindo coorte de TNBC; foco no agente experimental |
| [NCT03678883](https://clinicaltrials.gov/study/NCT03678883) | Phase 1/2 | Ativo, sem recrutamento | 350 | 9-ING-41 isolado ou com quimioterapia em cânceres refratários; braço de irinotecano e coorte de mama não confirmados |
| [NCT06840886](https://clinicaltrials.gov/study/NCT06840886) | Phase 1 | Recrutando | 426 | PHST001 em tumores sólidos avançados; papel do irinotecano não evidente |
| [NCT06769425](https://clinicaltrials.gov/study/NCT06769425) | Phase 1 | Recrutando | 157 | HS-10502 (inibidor de PARP1) em combinação em tumores sólidos; envolvimento do irinotecano não confirmado |
| [NCT05238831](https://clinicaltrials.gov/study/NCT05238831) | Early Phase 1 | Retirado | 0 | Plataforma de oncologia de precisão; sem participantes e sem dados |

## Evidências da Literatura

| PMID | Ano | Tipo | Periódico | Principais Achados |
|------|-----|------|------|---------|
| [41371050](https://pubmed.ncbi.nlm.nih.gov/41371050/) | 2026 | Fase 2 | Eur J Cancer | Irinotecano lipossomal em câncer de mama HER2-negativo com metástases cerebrais (PHENOMENAL) |
| [28291390](https://pubmed.ncbi.nlm.nih.gov/28291390/) | 2017 | Fase 1/2 | J Clin Oncol | Sacituzumabe govitecano em câncer de mama triplo-negativo metastático muito pré-tratado |
| [32223649](https://pubmed.ncbi.nlm.nih.gov/32223649/) | 2020 | Desenho de RCT Fase 3 | Future Oncol | TROPiCS-02: sacituzumabe govitecano em câncer de mama metastático HR+/HER2- |
| [41931218](https://pubmed.ncbi.nlm.nih.gov/41931218/) | 2026 | Coorte | Drugs | Uso sequencial de trastuzumabe deruxtecano e sacituzumabe govitecano em câncer de mama |
| [12800602](https://pubmed.ncbi.nlm.nih.gov/12800602/) | 2003 | Revisão | Oncology (Williston Park) | Racional para mitomicina e irinotecano em câncer de mama avançado; atividade marginal isolada, sinergia pré-clínica |
| [9726101](https://pubmed.ncbi.nlm.nih.gov/9726101/) | 1998 | Revisão | Oncology (Williston Park) | Atividade do irinotecano em diversos tumores, incluindo mama |
| [25944802](https://pubmed.ncbi.nlm.nih.gov/25944802/) | 2015 | Fase 1 | Clin Cancer Res | Primeiro uso em humanos de sacituzumabe govitecano em tumores sólidos metastáticos |
| [28503956](https://pubmed.ncbi.nlm.nih.gov/28503956/) | 2017 | Revisão | Expert Opin Biol Ther | Revisão sobre o conjugado sacituzumabe govitecano |
| [8826613](https://pubmed.ncbi.nlm.nih.gov/8826613/) | 1996 | Pré-clínico | Anti-Cancer Drugs | Atividade antitumoral e farmacocinética do irinotecano em camundongos, incluindo adenocarcinoma mamário |
| [7786821](https://pubmed.ncbi.nlm.nih.gov/7786821/) | 1995 | Fase 1 | Ann Oncol | Estudo de fase I e farmacocinética do irinotecano em tumores sólidos avançados |

<!-- review:begin br-lt-20261225-irinotecan_trihydrate_hydrochloride-1 -->

## Ensaios clínicos registrados no Brasil

Esta tabela lista os ensaios clínicos intervencionais registrados no ClinicalTrials.gov que indicam Irinotecan Trihydrate Hydrochloride como intervenção estudada e que têm pelo menos um centro de pesquisa no Brasil. Ela não é a mesma coisa que a seção “Evidências de Ensaios Clínicos” desta página: aquela seção trata dos ensaios das indicações previstas pelo modelo, sem filtro de país, enquanto esta tabela responde se o medicamento tem ensaios registrados no Brasil. Os títulos dos ensaios e os nomes dos centros são transcritos do registro e não foram traduzidos. O registro de um ensaio não é evidência de que o medicamento funcione para aquela indicação e não altera o nível de evidência nem a recomendação desta página.

| Número de registro | Título do ensaio | Fase | Situação | Participantes | Centro de pesquisa no Brasil | Período |
|------|------|------|------|------|------|------|
| [NCT05203172](https://clinicaltrials.gov/study/NCT05203172) | The FLOTILLA Study: Providing Continued Access to The Study Medicines Encorafenib and Binimetinib for Participants in Prior Clinical Trials | Phase 4 | Recruiting | 210 | Liga Norte Riograndense Contra o Câncer · ONCOSITE - Centro de Pesquisa Clinica em Oncologia · Hospital de Clinicas de Porto Alegre e mais 3 | 2022-07-05 – 2032-06-30 |
| [NCT00561470](https://clinicaltrials.gov/study/NCT00561470) | Aflibercept Versus Placebo in Combination With Irinotecan and 5-FU in the Treatment of Patients With Metastatic Colorectal Cancer After Failure of an… | Phase 3 | Completed | 1226 | Sanofi-Aventis Investigational Site Number 076004 · Sanofi-Aventis Investigational Site Number 076005 · Sanofi-Aventis Investigational Site Number 076002 e mais 5 | 2007-11 – 2012-06 |
| [NCT00154102](https://clinicaltrials.gov/study/NCT00154102) | Cetuximab Combined With Irinotecan in First-line Therapy for Metastatic Colorectal Cancer (CRYSTAL) | Phase 3 | Completed | 1221 | Research Site | 2004-05 – 2011-03 |
| [NCT01183780](https://clinicaltrials.gov/study/NCT01183780) | A Study in Second Line Metastatic Colorectal Cancer | Phase 3 | Completed | 1072 | For additional information regarding investigative sites for this trial, contact 1-877-CTLILLY (1-877-285-4559, 1-317-615-4559) Mon - Fri from 9 AM to 5 PM Eastern Time (UTC/GMT - 5 hours, EST), or speak with your personal physician. | 2010-12-02 – 2016-06-20 |
| [NCT06662786](https://clinicaltrials.gov/study/NCT06662786) | A Study of Amivantamab and mFOLFOX6 or FOLFIRI Versus Cetuximab and mFOLFOX6 or FOLFIRI as First-line Treatment in Participants With KRAS/NRAS and BRA… | Phase 3 | Recruiting | 1000 | Fundacao Pio XII · Fundacao Universidade de Caxias do Sul · Fundacao Doutor Amaral Carvalho e mais 8 | 2024-10-18 – 2032-01-20 |
| [NCT04607421](https://clinicaltrials.gov/study/NCT04607421) | A Study of Encorafenib Plus Cetuximab With or Without Chemotherapy in People With Previously Untreated Metastatic Colorectal Cancer | Phase 3 | Active Not Recruiting | 841 | Instituto Nacional de Câncer José Alencar Gomes da Silva - INCA · Hospital de Clinicas de Porto Alegre · Reichow - Centro de Ensino e Pesquisa e mais 5 | 2020-12-21 – 2027-07-29 |
| [NCT04008030](https://clinicaltrials.gov/study/NCT04008030) | A Study of Nivolumab, Nivolumab Plus Ipilimumab, or Investigator's Choice Chemotherapy for the Treatment of Participants With Deficient Mismatch Repai… | Phase 3 | Active Not Recruiting | 839 | Local Institution - 0096 · Local Institution - 0200 · Local Institution - 0192 e mais 5 | 2019-08-05 – 2027-03-23 |
| [NCT04083235](https://clinicaltrials.gov/study/NCT04083235) | A Study to Assess the Effectiveness and Safety of Irinotecan Liposome Injection, 5-fluorouracil/Leucovorin Plus Oxaliplatin in Patients Not Previously… | Phase 3 | Completed | 770 | Fundação Pio XII - Hospital de Câncer de Barretos · Centro Regional Integrado de Oncologia (CRIO) · Instituto de Oncologia do Parana - IOP e mais 12 | 2020-02-11 – 2025-02-18 |
| [NCT00457691](https://clinicaltrials.gov/study/NCT00457691) | Study Of FOLFIRI Chemotherapy With Or Without Sunitinib In Patients With Metastatic Colorectal Cancer | Phase 3 | Completed | 768 | Pfizer Investigational Site | 2007-06 – 2010-03 |
| [NCT05153239](https://clinicaltrials.gov/study/NCT05153239) | Clinical Trial of Lurbinectedin as Single-agent or in Combination With Irinotecan Versus Topotecan or Irinotecan in Patients With Relapsed Small-cell… | Phase 3 | Completed | 705 | Oncocentro-Centro de Oncologia do Parana · UPCO - Hospital de Clinicas de Porto Alegre · Nucleo de Oncologia da Bahia - NOB e mais 5 | 2022-07-22 – 2026-04-10 |
| [NCT02928224](https://clinicaltrials.gov/study/NCT02928224) | Study of Encorafenib + Cetuximab Plus or Minus Binimetinib vs. Irinotecan/Cetuximab or Infusional 5-Fluorouracil (5-FU)/Folinic Acid (FA)/Irinotecan (… | Phase 3 | Completed | 702 | CEMES Centro Medico Especializado em Oftalmologia · Centro de Pesquisas Clínicas em Oncologia · Hospital Evangelico de Cachoeiro de Itapemirim e mais 36 | 2016-10-13 – 2022-11-10 |
| [NCT06750094](https://clinicaltrials.gov/study/NCT06750094) | A Study of Amivantamab and FOLFIRI Versus Cetuximab/Bevacizumab and FOLFIRI in Participants With KRAS/NRAS and BRAF Wild-type Colorectal Cancer Who Ha… | Phase 3 | Recruiting | 700 | Fundacao Pio XII · Fundacao Universidade de Caxias do Sul · Fundacao Doutor Amaral Carvalho e mais 7 | 2024-12-12 – 2029-04-13 |

Fonte: ClinicalTrials.gov (filtro AREA[LocationCountry]Brazil AND AREA[StudyType]INTERVENTIONAL); 30 registros encontrados, 12 exibidos, em ordem de fase e número de participantes. Consultado em 2026-12-25.

<!-- review:end br-lt-20261225-irinotecan_trihydrate_hydrochloride-1 -->

## Informações de Comercialização no Brasil

<!-- licenses:begin -->

| Registro | Produto | Situação |
|------|------|------|
| 100410156 | CLORIDRATO DE IRINOTECANO | Ativo |
| 100430891 | CLORIDRATO DE IRINOTECANO | Ativo |
| 102980531 | CLORIDRATO DE IRINOTECANO | Ativo |
| 102980547 | IRO | Ativo |
| 106460193 | TREBYXAN | Ativo |
| 106460216 | CAMPTRIX | Ativo |
| 112780092 | ONIVYDE | Ativo |
| 116370159 | CLORIDRATO DE IRINOTECANO | Ativo |
| 116880022 | EVOTERIN | Ativo |
| 121100434 | CAMPTOSAR | Ativo |
| 155370013 | CLORIDRATO DE IRINOTECANO | Ativo |
| 155620031 | PROTO-ITECAN | Ativo |
| 165070009 | IRNO | Ativo |
| 165070014 | CLORIDRATO DE IRINOTECANO TRIIDRATADO | Ativo |
| 155370056 | CLORITECAN | Cancelado |

<!-- licenses:end -->

A lista completa tem 15 registros (14 válidos e 1 cancelado); aqui são exibidos os 5 principais.

## Citotoxicidade

| Item | Conteúdo |
|------|------|
| Classificação de Citotoxicidade | Citotóxico convencional (inibidor de topoisomerase I, classe camptotecina) |
| Risco de Mielossupressão | Consulte as advertências e precauções na bula |
| Classificação de Emetogenicidade | Consulte as advertências e precauções na bula |
| Itens de Monitoramento | Hemograma completo com diferencial, função hepática e renal |
| Proteção no Manuseio | Seguir os regulamentos de manuseio de citotóxicos |

<!-- review:begin br-lf-20261225-irinotecan_trihydrate_hydrochloride-1 -->

## Resumo dos fatos dos registros no Brasil

Esta tabela é gerada pelo programa a partir dos dados abertos de medicamentos da ANVISA usados neste relatório. Os dados de Irinotecan Trihydrate Hydrochloride têm 15 registros: 14 vigente(s) e 1 cancelado(s). Os números da tabela contam apenas os registros vigentes, e o texto da coluna de itens é transcrito da ANVISA, sem tradução.

| Categoria | Item (como consta na ANVISA) | Registros vigentes |
|------|------|------|
| Classe terapêutica | ANTINEOPLASICO | 12 |
| Classe terapêutica | AGENTES ANTINEOPLÁSICOS | 2 |

Fonte: dados abertos de medicamentos da ANVISA, conforme os dados usados neste relatório; contagem sobre 14 registros vigentes. O programa recalcula esta tabela sempre que os dados de registro mudam. Consultado em 2026-12-25.

<!-- review:end br-lf-20261225-irinotecan_trihydrate_hydrochloride-1 -->

## Considerações de Segurança

Consulte a bula para informações de segurança.

## Conclusão e Próximos Passos

**Decisão: Hold**

**Justificativa:**
A única evidência direta em mama é um estudo de Fase 1 pequeno (n=12), e os demais dados vêm de combinações em tumores sólidos ou do conjugado sacituzumabe govitecano, que não comprova eficácia do irinotecano sistêmico. Não há ensaio de Fase 2 ou 3 de irinotecano em câncer de mama nos dados compilados.

**Para prosseguir, é necessário:**
- Obter e analisar as advertências e contraindicações da bula na ANVISA (lacuna de segurança bloqueante)
- Completar os dados de mecanismo de ação a partir do DrugBank
- Resultados de ensaios de Fase 2 ou 3 de irinotecano (inclusive lipossomal) em câncer de mama, como o estudo PHENOMENAL
- Definir subpopulações de mama (por exemplo, triplo-negativo ou com metástases cerebrais) e plano de monitoramento de segurança

<!-- review:begin log -->

## Registro de verificação

Abaixo está o registro de verificação desta página: afirmações conferidas com os dados oficiais de registro (dados abertos de medicamentos da ANVISA). As correções se limitam a fatos básicos; as previsões do modelo, os níveis de evidência e as conclusões não foram reescritos. A frase que dizia não haver dados sobre o mecanismo de ação foi substituída por um trecho da bula oficial ou da base de dados citada (com tradução não oficial).

| Data da verificação | Item | Ação | Fonte |
|------|------|------|------|
| 2026-12-21 | Frase “não há dados sobre o mecanismo de ação” substituída por trecho da bula dos EUA | Frase sobre a falta de dados do mecanismo de ação substituída por um trecho com fonte | [DailyMed: Camptosar (irinotecan hydrochloride) prescribing information, Pharmacia & Upjohn Company LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=e518dfc6-7e93-4fee-a66c-51e1ab71c056) |
| 2026-12-25 | Resumo dos fatos dos registros da ANVISA no Brasil (contagem sobre 14 registros vigentes) | Seção com fontes acrescentada | [ANVISA — dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-12-25 | Ensaios registrados no Brasil: 12 (selecionados no ClinicalTrials.gov pelo país do centro de pesquisa) | Seção com fontes acrescentada | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Aviso de isenção de responsabilidade

Este conteúdo é apenas para fins de pesquisa e não constitui aconselhamento médico.
É necessária validação clínica antes de qualquer aplicação clínica.

---


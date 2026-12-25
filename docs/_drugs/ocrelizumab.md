---
layout: default
title: Ocrelizumab
parent: Apenas Predição do Modelo (L5)
nav_order: 482
evidence_level: L5
indication_count: 5
last_modified_at: 2026-11-24
description: "Ocrelizumab: nova indicação prevista, Carcinoma de mama HER2 positivo (HER2 positive breast carcinoma) (nível de evidência L5). Indicação original: Imunossupressores seletivos"
monitor_inn: "ocrelizumab"
predicted_indications: ["HER2 positive breast carcinoma", "progesterone-receptor positive breast cancer", "normal breast-like subtype of breast carcinoma", "breast tumor luminal A or B", "progesterone-receptor negative breast cancer"]
---

# Ocrelizumab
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

## Ocrelizumabe: De imunossupressor seletivo a carcinoma de mama HER2 positivo
{: .text-alpha }

## Resumo em Uma Frase

Ocrelizumabe (OCREVUS) é um anticorpo monoclonal anti-CD20 que depleta células B, registrado na ANVISA na categoria de imunossupressores seletivos.
O modelo TxGNN prevê que pode ser eficaz para **carcinoma de mama HER2 positivo (HER2 positive breast carcinoma)**, mas **não há ensaios clínicos nem publicações** específicos para essa indicação que sustentem a previsão. Trata-se apenas de uma previsão computacional.

## Visão Geral Rápida

| Item | Conteúdo |
|------|------|
| Indicação Original | Imunossupressores seletivos |
| Nova Indicação Prevista | Carcinoma de mama HER2 positivo (HER2 positive breast carcinoma) |
| Pontuação de Previsão TxGNN | 0,9989 |
| Nível de Evidência | L5 |
| Situação no Mercado Brasileiro | Comercializado (registros ativos: 1 de 1) |
| Número de Registros | 1 (ativos: 1) |
| Decisão Recomendada | Hold |

## Por que Esta Previsão é Razoável?

Segundo a seção “Mechanism of Action” da bula aprovada pela FDA dos EUA (Prescribing Information) para Ocrelizumab (tradução não oficial): “O mecanismo exato pelo qual o ocrelizumabe exerce seus efeitos terapêuticos na esclerose múltipla é desconhecido, mas presume-se que envolva a ligação ao CD20, um antígeno de superfície celular presente em linfócitos pré-B e B maduros. Após a ligação à superfície celular dos linfócitos B, o ocrelizumabe resulta em citólise celular dependente de anticorpos e lise mediada por complemento.” Texto original em inglês: "The precise mechanism by which ocrelizumab exerts its therapeutic effects in multiple sclerosis is unknown, but is presumed to involve binding to CD20, a cell surface antigen present on pre-B and mature B lymphocytes. Following cell surface binding to B lymphocytes, ocrelizumab results in antibody-dependent cellular cytolysis and complement-mediated lysis." ([DailyMed: Ocrevus (ocrelizumab) prescribing information, Genentech, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=9da42362-3bb5-4b83-b4bb-b59fd4e55f0d), versão de 2026-05-14; acessado em 2026-11-19). Segundo informações conhecidas, o ocrelizumabe é um anticorpo monoclonal humanizado que se liga ao CD20 e depleta células B. Está aprovado em outros países para esclerose múltipla, e seu uso está ligado à imunossupressão seletiva.

Não se estabelece uma relação mecanística entre a indicação original e a nova indicação. O carcinoma de mama HER2 positivo é impulsionado pela amplificação do HER2, e o CD20 não é um alvo terapêutico reconhecido nessa doença. A pontuação elevada (0,9989) vem do modelo TxGNN (deep learning) e pode refletir semelhanças aprendidas pelo modelo entre doenças relacionadas, não evidência biológica.

As demais previsões do modelo TxGNN (deep learning) são câncer de mama com receptor de progesterona positivo (0,9981), subtipo normal-like do carcinoma de mama (0,9981), tumor de mama luminal A ou B (0,9981) e câncer de mama com receptor de progesterona negativo (0,9980), também sem evidências. Pontuações quase idênticas podem refletir semelhanças aprendidas pelo modelo entre doenças relacionadas, e não um sinal específico de doença.

<!-- review:begin br-lt-20261225-ocrelizumab-1 -->

## Ensaios clínicos registrados no Brasil

Esta tabela lista os ensaios clínicos intervencionais registrados no ClinicalTrials.gov que indicam Ocrelizumab como intervenção estudada e que têm pelo menos um centro de pesquisa no Brasil. Ela não é a mesma coisa que a seção “Evidências de Ensaios Clínicos” desta página: aquela seção trata dos ensaios das indicações previstas pelo modelo, sem filtro de país, enquanto esta tabela responde se o medicamento tem ensaios registrados no Brasil. Os títulos dos ensaios e os nomes dos centros são transcritos do registro e não foram traduzidos. O registro de um ensaio não é evidência de que o medicamento funcione para aquela indicação e não altera o nível de evidência nem a recomendação desta página.

| Número de registro | Título do ensaio | Fase | Situação | Participantes | Centro de pesquisa no Brasil | Período |
|------|------|------|------|------|------|------|
| [NCT05269004](https://clinicaltrials.gov/study/NCT05269004) | A Rollover Study to Evaluate the Long-Term Safety and Efficacy of Ocrelizumab In Patients With Multiple Sclerosis | Phase 3 | Active Not Recruiting | 1300 | HC-UFG - Hospital das Clínicas da Universidade Federal de Goiás · Hospital So Lucas da PUCRS · IMV Pesquisa Neurologica Sociedade Simples Ltda e mais 3 | 2022-05-03 – 2027-12-31 |
| [NCT03085810](https://clinicaltrials.gov/study/NCT03085810) | Study to Evaluate the Effectiveness and Safety of Ocrelizumab in Participants With Early Stage Relapsing Remitting Multiple Sclerosis (RRMS) | Phase 3 | Terminated | 1225 | Hospital das Clinicas - UFMG · Instituto de Neurologia de Curitiba · Hospital Sao Lucas - PUCRS e mais 1 | 2017-03-24 – 2023-04-27 |
| [NCT03599245](https://clinicaltrials.gov/study/NCT03599245) | This is an Extension Study of the Roche P-trials to Investigate Safety and Effectiveness of Ocrelizumab in Participants With Multiple Sclerosis (MS) | Phase 3 | Completed | 1055 | Instituto de Neurologia de Curitiba · Hospital Sao Lucas - PUCRS · Hospital das Clinicas - FMUSP | 2018-07-12 – 2025-07-17 |
| [NCT04544449](https://clinicaltrials.gov/study/NCT04544449) | A Study to Evaluate the Efficacy and Safety of Fenebrutinib Compared With Ocrelizumab in Adult Participants With Primary Progressive Multiple Sclerosi… | Phase 3 | Active Not Recruiting | 985 | Freire Pesquisa Clinica · Instituto de Neurologia de Curitiba · Núcleo de Pesquisa do Rio Grande do Sul e mais 4 | 2020-10-26 – 2027-07-21 |
| [NCT03523858](https://clinicaltrials.gov/study/NCT03523858) | A Study to Evaluate Ocrelizumab Treatment in Participants With Progressive Multiple Sclerosis (PMS); Spinal Cord Magnetic Resonance Imaging (MRI) Coun… | Phase 3 | Completed | 927 | Instituto de Neurologia de Curitiba · Hospital Sao Lucas - PUCRS · Hospital das Clínicas Faculdades Médicas de Ribeirão Preto e mais 1 | 2018-05-28 – 2026-10-27 |
| [NCT04544436](https://clinicaltrials.gov/study/NCT04544436) | A Study to Evaluate the Efficacy, Safety and Pharmacokinetics (PK) of a Higher Dose of Ocrelizumab in Adults With Relapsing Multiple Sclerosis (RMS) | Phase 3 | Active Not Recruiting | 864 | Instituto de Neurologia de Curitiba · IMV Pesquisa Neurológica · Clinica Neurologica e mais 1 | 2020-11-26 – 2027-04-01 |
| [NCT00476996](https://clinicaltrials.gov/study/NCT00476996) | A Study of Ocrelizumab Compared to Placebo in Patients With Active Rheumatoid Arthritis Who Don't Have a Response to Anti-TNF-α Therapy (SCRIPT) | Phase 3 | Terminated | 836 | Centro Internacional de Pesquisa; Reumatologia · Centro de Estudos em Terapias Inovadoras - CETI · Hospital Universitario Clementino Fraga Filho - UFRJ; Reumatologia e mais 2 | 2007-05-15 – 2018-05-14 |
| [NCT01412333](https://clinicaltrials.gov/study/NCT01412333) | A Study of Ocrelizumab in Comparison With Interferon Beta-1a (Rebif) in Participants With Relapsing Multiple Sclerosis | Phase 3 | Completed | 835 | Santa Casa de Misericordia; de Belo Horizonte · Hospital Universitario Gaffree e Guinle · Hospital das Clinicas - UNICAMP | 2011-09-20 – 2022-12-30 |
| [NCT01247324](https://clinicaltrials.gov/study/NCT01247324) | A Study of Ocrelizumab in Comparison With Interferon Beta-1a (Rebif) in Participants With Relapsing Multiple Sclerosis | Phase 3 | Completed | 821 | Hospital das Clinicas - UFG;Reumatologia · IMV Pesquisa Neurológica · Clinica Neurologica; Neurocirurgica de Joinville | 2011-08-31 – 2022-12-31 |
| [NCT04548999](https://clinicaltrials.gov/study/NCT04548999) | A Study to Evaluate the Efficacy, Safety and Pharmacokinetics (PK) of a Higher Dose of Ocrelizumab in Adults With Primary Progressive Multiple Scleros… | Phase 3 | Active Not Recruiting | 769 | L2 Ip Instituto de Pesquisas Clinicas Ltda ME · Hospital das Clinicas - UFG · Instituto de Neurologia de Curitiba e mais 8 | 2020-12-03 – 2027-09-08 |
| [NCT01194570](https://clinicaltrials.gov/study/NCT01194570) | A Study of Ocrelizumab in Participants With Primary Progressive Multiple Sclerosis | Phase 3 | Completed | 735 | Hospital das Clinicas - UFG;Reumatologia · Santa Casa de Misericordia; de Belo Horizonte · Hospital Universitario Clementino Fraga Filho - UFRJ e mais 1 | 2011-03-02 – 2022-12-31 |
| [NCT06846281](https://clinicaltrials.gov/study/NCT06846281) | Efficacy and Safety of Remibrutinib After Switching From Ocrelizumab in Participants Living With Relapsing Multiple Sclerosis. | Phase 3 | Recruiting | 400 | Novartis Investigative Site | 2025-06-23 – 2031-06-25 |

Fonte: ClinicalTrials.gov (filtro AREA[LocationCountry]Brazil AND AREA[StudyType]INTERVENTIONAL); 17 registros encontrados, 12 exibidos, em ordem de fase e número de participantes. Consultado em 2026-12-25.

<!-- review:end br-lt-20261225-ocrelizumab-1 -->

## Informações de Comercialização no Brasil

<!-- licenses:begin -->

| Registro | Produto | Empresa detentora | Situação |
|------|------|------|------|
| 101000666 | OCREVUS | PRODUTOS ROCHE QUÍMICOS E FARMACÊUTICOS S.A. | Ativo |

<!-- licenses:end -->

<!-- review:begin br-lf-20261225-ocrelizumab-1 -->

## Resumo dos fatos dos registros no Brasil

Esta tabela é gerada pelo programa a partir dos dados abertos de medicamentos da ANVISA usados neste relatório. Os dados de Ocrelizumab têm 1 registro: 1 vigente(s) e 0 cancelado(s). Os números da tabela contam apenas os registros vigentes, e o texto da coluna de itens é transcrito da ANVISA, sem tradução.

| Categoria | Item (como consta na ANVISA) | Registros vigentes |
|------|------|------|
| Classe terapêutica | IMUNOSSUPRESSORES SELETIVOS | 1 |
| Categoria regulatória | Biológico | 1 |
| Composição | Monofármaco | 1 |
| Empresa detentora | 33009945000123 - PRODUTOS ROCHE QUÍMICOS E FARMACÊUTICOS S.A. | 1 |

Fonte: dados abertos de medicamentos da ANVISA, conforme os dados usados neste relatório; contagem sobre 1 registro vigente. O programa recalcula esta tabela sempre que os dados de registro mudam. Consultado em 2026-12-25.

<!-- review:end br-lf-20261225-ocrelizumab-1 -->

## Considerações de Segurança

- **Interações Medicamentosas**: foram identificadas 280 interações no total. Entre as principais:
  - **Moderadas**: corticosteroides (hidrocortisona, triamcinolona, dexametasona, betametasona, budesonida, prednisolona, prednisona); radiofármacos e agentes radiomarcados (iobenguano I-131, ibritumomabe tiuxetana, tositumomabe, samário-153 lexidronam); albendazol, pentamidina e levamisol.
  - **Leves**: sais de zinco (sulfato, acetato, gluconato, cloreto).

Consulte a bula para advertências e contraindicações.

## Conclusão e Próximos Passos

**Decisão: Hold**

**Justificativa:**
- A previsão tem alta pontuação no modelo, mas nenhum ensaio clínico nem publicação a sustenta, e não há plausibilidade mecanística (CD20 não é alvo reconhecido no câncer de mama HER2 positivo). O nível de evidência é L5.
- Não há dados de segurança da bula.

<!-- review:begin br-lic-20261106-ocrelizumab-1 -->

> **Correção de verificação (2026-11-06)**: Texto original: “O único registro no Brasil está cancelado, e não há dados de segurança da bula.” Removido: a afirmação de que os registros estariam cancelados, vencidos ou inválidos não correspondia aos dados de registro (dados abertos de medicamentos da ANVISA, em 2026-11-06). Os números atualizados de registros estão no resumo rápido e nas informações de comercialização. Fonte: [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv).

<!-- review:end br-lic-20261106-ocrelizumab-1 -->

**Para prosseguir, é necessário:**
- Obter a bula na ANVISA para análise de advertências e contraindicações
- Complementar os dados de mecanismo de ação (por exemplo, via DrugBank)
- Realizar estudos pré-clínicos que testem se a depleção de células B/CD20 tem papel biológico no câncer de mama HER2 positivo
- Verificar a situação regulatória atual do produto no Brasil

<!-- review:begin br-lic-20261106-ocrelizumab-2 -->

> **Correção de verificação (2026-11-06)**: Texto original: “Verificar a situação regulatória atual do produto no Brasil, já que o registro consta como cancelado” Removido: a afirmação de que os registros estariam cancelados, vencidos ou inválidos não correspondia aos dados de registro (dados abertos de medicamentos da ANVISA, em 2026-11-06). Os números atualizados de registros estão no resumo rápido e nas informações de comercialização. Fonte: [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv).

<!-- review:end br-lic-20261106-ocrelizumab-2 -->

<!-- review:begin log -->

## Registro de verificação

Abaixo está o registro de verificação desta página: afirmações conferidas com os dados oficiais de registro (dados abertos de medicamentos da ANVISA). As correções se limitam a fatos básicos; as previsões do modelo, os níveis de evidência e as conclusões não foram reescritos. A frase que dizia não haver dados sobre o mecanismo de ação foi substituída por um trecho da bula oficial ou da base de dados citada (com tradução não oficial).

| Data da verificação | Item | Ação | Fonte |
|------|------|------|------|
| 2026-11-06 | Removido: “O único registro no Brasil está cancelado, e n” | Corrigido (revisado em 2026-11-24; versão anterior guardada no registro) | [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-11-06 | Removido: “já que o registro consta como cancelado” | Corrigido (revisado em 2026-11-24; versão anterior guardada no registro) | [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-11-19 | Frase “não há dados sobre o mecanismo de ação” substituída por trecho da bula dos EUA | Frase sobre a falta de dados do mecanismo de ação substituída por um trecho com fonte | [DailyMed: Ocrevus (ocrelizumab) prescribing information, Genentech, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=9da42362-3bb5-4b83-b4bb-b59fd4e55f0d) |
| 2026-12-25 | Resumo dos fatos dos registros da ANVISA no Brasil (contagem sobre 1 registro vigente) | Seção com fontes acrescentada | [ANVISA — dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-12-25 | Ensaios registrados no Brasil: 12 (selecionados no ClinicalTrials.gov pelo país do centro de pesquisa) | Seção com fontes acrescentada | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Aviso de isenção de responsabilidade

Este conteúdo é apenas para fins de pesquisa e não constitui aconselhamento médico.
É necessária validação clínica antes de qualquer aplicação clínica.

---


---
layout: default
title: Imatinib
parent: Apenas Predição do Modelo (L5)
nav_order: 362
drugbank_id: DB00619
evidence_level: L5
indication_count: 10
monitor_inn: "Imatinib"
predicted_indications: ["heart fibrosarcoma", "fibroblastic neoplasm", "conventional fibrosarcoma", "kidney fibrosarcoma", "low grade fibromyxoid sarcoma", "liposarcoma", "liver fibrosarcoma", "autosomal recessive familial Mediterranean fever", "ovarian myxoid liposarcoma", "familial rhabdoid tumor"]
last_modified_at: 2026-11-24
description: "Imatinib: nova indicação prevista, fibrossarcoma cardíaco (heart fibrosarcoma) (nível de evidência L5). No Brasil, registros na ANVISA: 29 (ativos: 17)"
---

# Imatinib
{: .fs-9 }

Nível de evidência: **L5** | Indicações previstas: **10** 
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

## Imatinibe: inibidor de tirosina quinase (BCR-ABL, KIT, PDGFR) → fibrossarcoma cardíaco (heart fibrosarcoma)
{: .text-alpha }

## Resumo em Uma Frase

Imatinibe é um inibidor de tirosina quinase que atua sobre as quinases ABL, KIT e PDGFR.
O modelo TxGNN prevê que pode ser eficaz para **fibrossarcoma cardíaco (heart fibrosarcoma)**, mas, nos dados compilados para este relatório, há **0 ensaios clínicos** e apenas **1 publicação** (um comentário geral sobre novas indicações do imatinibe), sem estudo que investigue diretamente essa doença.

## Visão Geral Rápida

| Item | Conteúdo |
|------|------|
| Indicação Original | Não consta nos dados locais |
| Nova Indicação Prevista | fibrossarcoma cardíaco (heart fibrosarcoma) |
| Pontuação de Previsão TxGNN | 0,9994 |
| Nível de Evidência | L5 |
| Situação no Mercado Brasileiro | Comercializado (registros ativos: 17 de 29) |
| Número de Registros | 29 (ativos: 17) |
| Decisão Recomendada | Hold |

## Por que Esta Previsão é Razoável?

Segundo a seção “Mechanism of Action” da bula aprovada pela FDA dos EUA (Prescribing Information) para Imatinib (tradução não oficial): “O mesilato de imatinibe é um inibidor da proteína tirosina quinase que inibe a tirosina quinase BCR-ABL, a tirosina quinase anormal constitutiva criada pela anomalia do cromossomo Filadélfia na LMC. O imatinibe inibe a proliferação e induz a apoptose em linhagens celulares BCR-ABL positivas, bem como em células leucêmicas frescas de leucemia mieloide crônica com cromossomo Filadélfia positivo.” Texto original em inglês: "Imatinib mesylate is a protein-tyrosine kinase inhibitor that inhibits the BCR-ABL tyrosine kinase, the constitutive abnormal tyrosine kinase created by the Philadelphia chromosome abnormality in CML. Imatinib inhibits proliferation and induces apoptosis in BCR-ABL positive cell lines as well as fresh leukemic cells from Philadelphia chromosome positive chronic myeloid leukemia." ([DailyMed: Gleevec (imatinib mesylate) prescribing information, Novartis Pharmaceuticals Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=211ef2da-2868-4a77-8055-1cb2cd78e24b), versão de 2026-07-13; acessado em 2026-11-19). Segundo informações conhecidas e a literatura citada, o imatinibe inibe as quinases PDGFR, KIT e ABL.

Alguns tumores do tipo fibrossarcoma podem ser dependentes de PDGFB, como ocorre na fusão COL1A1-PDGFB do dermatofibrossarcoma protuberans. Isso fornece uma ponte mecanística plausível, pois a inibição de PDGFR poderia, em teoria, atingir tumores com esse tipo de sinalização.

No entanto, não existem dados específicos para tumores cardíacos. A única publicação disponível é uma revisão geral sobre novas indicações do imatinibe, com a observação de que as evidências não são robustas. A previsão, portanto, é sustentada essencialmente pelo modelo e por um raciocínio mecanístico indireto.

## Evidências de Ensaios Clínicos

Atualmente não há ensaios clínicos relacionados registrados.

## Evidências da Literatura

| PMID | Ano | Tipo | Periódico | Principais Achados |
|------|-----|------|------|---------|
| [18623899](https://pubmed.ncbi.nlm.nih.gov/18623899/) | 2008 | Revisão | Prescrire International | Comentário sobre as novas indicações do imatinibe, concluindo que, apesar da expansão progressiva, as evidências não são robustas. Não aborda fibrossarcoma cardíaco. |

<!-- review:begin br-lt-20261225-imatinib-1 -->

## Ensaios clínicos registrados no Brasil

Esta tabela lista os ensaios clínicos intervencionais registrados no ClinicalTrials.gov que indicam Imatinib como intervenção estudada e que têm pelo menos um centro de pesquisa no Brasil. Ela não é a mesma coisa que a seção “Evidências de Ensaios Clínicos” desta página: aquela seção trata dos ensaios das indicações previstas pelo modelo, sem filtro de país, enquanto esta tabela responde se o medicamento tem ensaios registrados no Brasil. Os títulos dos ensaios e os nomes dos centros são transcritos do registro e não foram traduzidos. O registro de um ensaio não é evidência de que o medicamento funcione para aquela indicação e não altera o nível de evidência nem a recomendação desta página.

| Número de registro | Título do ensaio | Fase | Situação | Participantes | Centro de pesquisa no Brasil | Período |
|------|------|------|------|------|------|------|
| [NCT04877522](https://clinicaltrials.gov/study/NCT04877522) | Asciminib Roll-over Study | Phase 4 | Recruiting | 347 | Novartis Investigative Site | 2022-08-30 – 2030-08-30 |
| [NCT00471497](https://clinicaltrials.gov/study/NCT00471497) | A Study of Imatinib Versus Nilotinib in Adult Patients With Newly Diagnosed Philadelphia Chromosome Positive (Ph+) Chronic Myelogenous Leukemia in Chr… | Phase 3 | Completed | 846 | Novartis Investigative Site | 2007-07-31 – 2019-08-21 |
| [NCT07585266](https://clinicaltrials.gov/study/NCT07585266) | A Study to Investigate Velzatinib Compared With Imatinib in Adult Participants With Previously Untreated Metastatic and/or Unresectable Gastrointestin… | Phase 3 | Recruiting | 800 | GSK Investigational Site | 2026-07-27 – 2032-09-28 |
| [NCT00785785](https://clinicaltrials.gov/study/NCT00785785) | A Study of Nilotinib Versus Imatinib in GIST Patients | Phase 3 | Completed | 644 | Novartis Investigative Site | 2009-03 – 2014-10 |
| [NCT00481247](https://clinicaltrials.gov/study/NCT00481247) | A Phase III Study of Dasatinib vs Imatinib in Patients With Newly Diagnosed Chronic Phase Chronic Myeloid Leukemia | Phase 3 | Completed | 547 | Local Institution | 2007-09 – 2015-12 |
| [NCT00574873](https://clinicaltrials.gov/study/NCT00574873) | Compare Bosutinib To Imatinib In Subjects With Newly Diagnosed Chronic Phase Philadelphia Chromosome Positive CML | Phase 3 | Completed | 502 | Centro De Hematologia E Hemoterapia Da Unicamp | 2008-02-05 – 2015-05-27 |
| [NCT00124748](https://clinicaltrials.gov/study/NCT00124748) | Efficacy of 400 Mg Versus 800 Mg Imatinib in Chronic Myeloid Leukemia in Chronic Phase Patients - TOPS (Tyrosine Kinase Inhibitor Optimization and Sel… | Phase 3 | Terminated | 476 | Novartis Investigative Site | 2005-06 – 2010-11 |
| [NCT03589326](https://clinicaltrials.gov/study/NCT03589326) | A Study of Ponatinib Versus Imatinib in Adults With Acute Lymphoblastic Leukemia | Phase 3 | Active Not Recruiting | 245 | Hospital Sao Rafael-Monte Tabor · Hospital Erasto Gaertner · Hospital da Cidade e mais 7 | 2018-10-04 – 2030-06-30 |
| [NCT00760877](https://clinicaltrials.gov/study/NCT00760877) | Nilotinib Versus Standard Imatinib (400/600 mg Every Day (QD)) Comparing the Kinetics of Complete Molecular Response for Chronic Myelogenous Leukemia… | Phase 3 | Completed | 207 | Novartis Investigative Site | 2009-06 – 2015-07 |
| [NCT00802841](https://clinicaltrials.gov/study/NCT00802841) | Randomized Phase Lll Study of Imatinib Dose Optimization vs Nilotinib in CML Patients With Suboptimal Response to Imatinib | Phase 3 | Completed | 191 | Novartis Investigative Site | 2009-05 – 2014-07 |
| [NCT00751036](https://clinicaltrials.gov/study/NCT00751036) | Nilotinib 800 Mg And Imatinib 800 Mg For The Treatment Of Patients With Gastrointestinal Stromal Tumors (Gist) Refractory To Imatinib 400 Mg | Phase 3 | Terminated | 94 | Novartis Investigative Site | 2009-06 – 2012-08 |
| [NCT00519090](https://clinicaltrials.gov/study/NCT00519090) | Nilotinib vs Imatinib in Adult Patients With Philadelphia (Ph+) Chronic Myelogenous Leukemia in Chronic Phase (CML-CP) | Phase 3 | Terminated | 6 | Novartis Investigative Site | 2007-10 – 2008-10 |

Fonte: ClinicalTrials.gov (filtro AREA[LocationCountry]Brazil AND AREA[StudyType]INTERVENTIONAL); 20 registros encontrados, 12 exibidos, em ordem de fase e número de participantes. Consultado em 2026-12-25.

<!-- review:end br-lt-20261225-imatinib-1 -->

## Informações de Comercialização no Brasil

<!-- licenses:begin -->

| Registro | Produto | Empresa detentora | Situação |
|------|------|------|------|
| 100431056 | MESILATO DE IMATINIBE | EUROFARMA LABORATORIOS S.A. | Ativo |
| 100470644 | BEIZOM | SANDOZ DO BRASIL INDÚSTRIA FARMACÊUTICA LTDA | Ativo |
| 100680174 | GLIVEC | NOVARTIS BIOCIENCIAS S.A | Ativo |
| 102351080 | MESILATO DE IMATINIBE | EMS S/A | Ativo |
| 102351164 | GLIMATIN | EMS S/A | Ativo |
| 102980398 | MESILATO DE IMATINIBE | CRISTÁLIA PRODUTOS QUÍMICOS FARMACÊUTICOS LTDA. | Ativo |
| 102980562 | LEUVEC | CRISTÁLIA PRODUTOS QUÍMICOS FARMACÊUTICOS LTDA. | Ativo |
| 103870084 | HYPONIBE | HYPOFARMA - INSTITUTO DE HYPODERMIA E FARMÁCIA LTD | Ativo |
| 104070104 | MESILATO DE IMATINIBE | INSTITUTO VITAL BRAZIL S/A | Ativo |
| 110630132 | MESILATO DE IMATINIBE | FUNDAÇÃO OSWALDO CRUZ | Ativo |
| 112330051 | MESILATO DE IMATINIBE | LABORATORIO QUIMICO FARMACEUTICO DA AERONAUTICA | Ativo |
| 116370222 | MESILATO DE IMATINIBE | BLAU FARMACÊUTICA S.A. | Ativo |
| 116370232 | IMVECS | BLAU FARMACÊUTICA S.A. | Ativo |
| 123520261 | MESILATO DE IMATINIBE | RANBAXY FARMACÊUTICA LTDA | Ativo |
| 146820096 | MESILATO DE IMATINIBE | SUN FARMACÊUTICA DO BRASIL LTDA | Ativo |
| 146820097 | PLUTO | SUN FARMACÊUTICA DO BRASIL LTDA | Ativo |
| 156510099 | MESILATO DE IMATINIBE | ZYDUS NIKKHO FARMACÊUTICA LTDA | Ativo |
| 100470546 | MESILATO DE IMATINIBE | SANDOZ DO BRASIL INDÚSTRIA FARMACÊUTICA LTDA | Cancelado |
| 100470638 | MESILATO DE IMATINIBE | SANDOZ DO BRASIL INDÚSTRIA FARMACÊUTICA LTDA | Cancelado |
| 100630271 | IMATINIBE | INSTITUTO BIOCHIMICO INDÚSTRIA FARMACÊUTICA LTDA | Cancelado |
| 102351098 | GLIMATIN | EMS S/A | Cancelado |
| 102980401 | LEUVEC | CRISTÁLIA PRODUTOS QUÍMICOS FARMACÊUTICOS LTDA. | Cancelado |
| 102980441 | LEUVEC | CRISTÁLIA PRODUTOS QUÍMICOS FARMACÊUTICOS LTDA. | Cancelado |
| 105830775 | YVEC | GERMED FARMACEUTICA LTDA | Cancelado |
| 105830776 | MESILATO DE IMATINIBE | GERMED FARMACEUTICA LTDA | Cancelado |
| 105830833 | MESILATO DE IMATINIBE | GERMED FARMACEUTICA LTDA | Cancelado |
| 105830834 | YVEC | GERMED FARMACEUTICA LTDA | Cancelado |
| 167730400 | LEUPHILA | LEGRAND PHARMA INDÚSTRIA FARMACÊUTICA LTDA | Cancelado |
| 167730470 | LEUPHILA | LEGRAND PHARMA INDÚSTRIA FARMACÊUTICA LTDA | Cancelado |

<!-- licenses:end -->

<!-- review:begin br-lf-20261225-imatinib-1 -->

## Resumo dos fatos dos registros no Brasil

Esta tabela é gerada pelo programa a partir dos dados abertos de medicamentos da ANVISA usados neste relatório. Os dados de Imatinib têm 29 registros: 17 vigente(s) e 12 cancelado(s). Os números da tabela contam apenas os registros vigentes, e o texto da coluna de itens é transcrito da ANVISA, sem tradução.

| Categoria | Item (como consta na ANVISA) | Registros vigentes |
|------|------|------|
| Classe terapêutica | ANTINEOPLASICO | 15 |
| Classe terapêutica | AGENTES ANTINEOPLÁSICOS | 2 |
| Categoria regulatória | Genérico | 10 |
| Categoria regulatória | Similar | 6 |
| Categoria regulatória | Novo | 1 |
| Composição | Monofármaco | 17 |
| Empresa detentora | 57507378000365 - EMS S/A | 2 |
| Empresa detentora | 44734671000151 - CRISTÁLIA PRODUTOS QUÍMICOS FARMACÊUTICOS LTDA. | 2 |
| Empresa detentora | 58430828000160 - BLAU FARMACÊUTICA S.A. | 2 |
| Empresa detentora | 05035244000123 - SUN FARMACÊUTICA DO BRASIL LTDA | 2 |
| Empresa detentora | 61190096000192 - EUROFARMA LABORATORIOS S.A. | 1 |
| Empresa detentora | mais 8 itens | 8 |

Fonte: dados abertos de medicamentos da ANVISA, conforme os dados usados neste relatório; contagem sobre 17 registros vigentes. O programa recalcula esta tabela sempre que os dados de registro mudam. Consultado em 2026-12-25.

<!-- review:end br-lf-20261225-imatinib-1 -->

## Considerações de Segurança

- **Interações Medicamentosas** (100 interações registradas; exemplos):
  - Gravidade maior: eliglustate, naloxegol.
  - Gravidade moderada: hidrocortisona, dexametasona, betametasona, budesonida, triancinolona, pioglitazona, glimepirida, claritromicina, cimetidina, aprepitanto, morfina, lansoprazol, entre outras.

Para advertências e contraindicações, consulte a bula.

## Conclusão e Próximos Passos

**Decisão: Hold**

**Justificativa:**
- A previsão tem pontuação alta no modelo (0,9994), mas não há ensaios clínicos nem estudos que avaliem diretamente o imatinibe em fibrossarcoma cardíaco (nível L5). O raciocínio mecanístico é plausível, porém indireto.

**Para prosseguir, é necessário:**
- Dados de mecanismo de ação detalhados e verificação da dependência de PDGFR/KIT em tumores cardíacos.
- Relatos de casos, séries ou estudos pré-clínicos específicos de fibrossarcoma cardíaco.
- Obtenção e análise da bula registrada na ANVISA (advertências e contraindicações).
- Plano de monitoramento de segurança, considerando as interações de gravidade maior e a cardiotoxicidade em população com tumor cardíaco.

<!-- review:begin log -->

## Registro de verificação

Abaixo está o registro de verificação desta página: afirmações conferidas com os dados oficiais de registro (dados abertos de medicamentos da ANVISA). As correções se limitam a fatos básicos; as previsões do modelo, os níveis de evidência e as conclusões não foram reescritos. A frase que dizia não haver dados sobre o mecanismo de ação foi substituída por um trecho da bula oficial ou da base de dados citada (com tradução não oficial).

| Data da verificação | Item | Ação | Fonte |
|------|------|------|------|
| 2026-11-19 | Frase “não há dados sobre o mecanismo de ação” substituída por trecho da bula dos EUA | Frase sobre a falta de dados do mecanismo de ação substituída por um trecho com fonte | [DailyMed: Gleevec (imatinib mesylate) prescribing information, Novartis Pharmaceuticals Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=211ef2da-2868-4a77-8055-1cb2cd78e24b) |
| 2026-12-25 | Resumo dos fatos dos registros da ANVISA no Brasil (contagem sobre 17 registros vigentes) | Seção com fontes acrescentada | [ANVISA — dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-12-25 | Ensaios registrados no Brasil: 12 (selecionados no ClinicalTrials.gov pelo país do centro de pesquisa) | Seção com fontes acrescentada | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Aviso de isenção de responsabilidade

Este conteúdo é apenas para fins de pesquisa e não constitui aconselhamento médico.
É necessária validação clínica antes de qualquer aplicação clínica.

---


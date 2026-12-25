---
layout: default
title: Sorafenib
parent: Apenas Predição do Modelo (L5)
nav_order: 595
evidence_level: L5
indication_count: 6
last_modified_at: 2026-11-24
monitor_inn: "Sorafenib"
predicted_indications: ["liposarcoma", "ovarian myxoid liposarcoma", "female breast carcinoma", "renal pelvis carcinoma", "vulva sarcoma", "dermatofibrosarcoma protuberans"]
description: "Sorafenib: nova indicação prevista, lipossarcoma (liposarcoma) (nível de evidência L5). No Brasil, registros na ANVISA: 4 (ativos: 3)"
---

# Sorafenib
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

## Sorafenib: lipossarcoma (liposarcoma)
{: .text-alpha }

## Resumo em Uma Frase

Sorafenibe é um inibidor multiquinase de uso oncológico. O modelo TxGNN prevê que ele pode ser útil para **lipossarcoma (liposarcoma)**. Até o momento, **nenhum estudo testou o sorafenibe especificamente em lipossarcoma**: há **1 ensaio clínico** e **8 publicações** em sarcomas de partes moles em geral ou em temas relacionados, de modo que o nível de evidência é L5 (apenas previsão do modelo).

## Visão Geral Rápida

| Item | Conteúdo |
|------|------|
| Indicação Original | Não consta nos dados locais |
| Nova Indicação Prevista | lipossarcoma (liposarcoma) |
| Pontuação de Previsão TxGNN | 0.9982 |
| Nível de Evidência | L5 |
| Situação no Mercado Brasileiro | Comercializado (registros ativos: 3 de 4) |
| Número de Registros | 4 (ativos: 3) |
| Decisão Recomendada | Hold |

## Por que Esta Previsão é Razoável?

Segundo a seção “Mechanism of Action” da bula aprovada pela FDA dos EUA (Prescribing Information) para Sorafenib (tradução não oficial): “Sorafenibe é um inibidor de quinase que diminui a proliferação de células tumorais in vitro. Foi demonstrado que sorafenibe inibe múltiplas quinases intracelulares (c-CRAF, BRAF e BRAF mutante) e de superfície celular (KIT, FLT- 3, RET, RET/PTC, VEGFR-1, VEGFR- 2, VEGFR- 3 e PDGFR-ß).” Texto original em inglês: "Sorafenib is a kinase inhibitor that decreases tumor cell proliferation in vitro. Sorafenib was shown to inhibit multiple intracellular (c-CRAF, BRAF and mutant BRAF) and cell surface kinases (KIT, FLT- 3, RET, RET/PTC, VEGFR-1, VEGFR- 2, VEGFR- 3, and PDGFR-ß)." ([DailyMed: Nexavar (sorafenib) prescribing information, Bayer HealthCare Pharmaceuticals Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b50667e4-5ebc-4968-a646-d605058dbef0), versão de 2023-08-28; acessado em 2026-11-19). Pelo conhecimento geral, o sorafenibe inibe várias quinases: a via RAF/MEK/ERK, os receptores de VEGF (VEGFR), de PDGF (PDGFR) e o KIT. Por isso, atua tanto na proliferação das células tumorais quanto na formação de vasos sanguíneos do tumor.

A via MAPK e a angiogênese são vias plausíveis em sarcomas de partes moles, e um estudo pré-clínico mostrou inibição da sinalização MAPK em células de tumor de bainha de nervo periférico, incluindo linhagens de lipossarcoma desdiferenciado. No entanto, os subtipos de lipossarcoma, como a doença desdiferenciada, dependem sobretudo de alterações em MDM2 e CDK4, vias que o sorafenibe não alcança diretamente. A atividade específica em lipossarcoma permanece, portanto, incerta.

## Evidências de Ensaios Clínicos

| Número do Ensaio | Fase | Status | Participantes | Principais Achados |
|---------|------|------|------|---------|
| [NCT00217620](https://clinicaltrials.gov/study/NCT00217620) | Phase 2 | Concluído | 51 | Estudo de braço único de sorafenibe em sarcomas de partes moles avançados, com histologias mistas; os resultados específicos de lipossarcoma não são apresentados separadamente |

## Evidências da Literatura

| PMID | Ano | Tipo | Periódico | Principais Achados |
|------|-----|------|------|---------|
| [21751200](https://pubmed.ncbi.nlm.nih.gov/21751200/) | 2012 | Ensaio de Phase 2 (SWOG S0505) | Cancer | Sorafenibe, inibidor multiquinase, avaliado em sarcomas de partes moles avançados (histologias mistas) |
| [24554062](https://pubmed.ncbi.nlm.nih.gov/24554062/) | 2014 | Ensaio de Phase 1 | Annals of Surgical Oncology | Sorafenibe com radioterapia conformacional neoadjuvante em sarcoma de partes moles localmente avançado de extremidade |
| [18413802](https://pubmed.ncbi.nlm.nih.gov/18413802/) | 2008 | Pré-clínico | Molecular Cancer Therapeutics | Sorafenibe inibiu crescimento e sinalização MAPK em células de tumor de bainha de nervo periférico e em linhagens de lipossarcoma desdiferenciado |
| [22987955](https://pubmed.ncbi.nlm.nih.gov/22987955/) | 2012 | Revisão | Annals of Oncology | Tratamento de sarcomas de partes moles guiado pela histologia; destaca a trabectedina em lipossarcomas |
| [24712007](https://pubmed.ncbi.nlm.nih.gov/24712007/) | 2014 | Revisão | Magyar Onkologia | Tratamento medicamentoso de sarcomas de partes moles conforme o subtipo histológico |
| [23416162](https://pubmed.ncbi.nlm.nih.gov/23416162/) | 2013 | Pré-clínico | American Journal of Pathology | Modelos de xenoenxerto de lipossarcoma desdiferenciado e resposta à inibição da via PI3K (não envolve sorafenibe) |
| [36003796](https://pubmed.ncbi.nlm.nih.gov/36003796/) | 2022 | Revisão | Frontiers in Oncology | Modelos PDOX de sarcoma e terapias combinadas com palbociclibe |

<!-- review:begin br-lt-20261225-sorafenib-1 -->

## Ensaios clínicos registrados no Brasil

Esta tabela lista os ensaios clínicos intervencionais registrados no ClinicalTrials.gov que indicam Sorafenib como intervenção estudada e que têm pelo menos um centro de pesquisa no Brasil. Ela não é a mesma coisa que a seção “Evidências de Ensaios Clínicos” desta página: aquela seção trata dos ensaios das indicações previstas pelo modelo, sem filtro de país, enquanto esta tabela responde se o medicamento tem ensaios registrados no Brasil. Os títulos dos ensaios e os nomes dos centros são transcritos do registro e não foram traduzidos. O registro de um ensaio não é evidência de que o medicamento funcione para aquela indicação e não altera o nível de evidência nem a recomendação desta página.

| Número de registro | Título do ensaio | Fase | Situação | Participantes | Centro de pesquisa no Brasil | Período |
|------|------|------|------|------|------|------|
| [NCT00858871](https://clinicaltrials.gov/study/NCT00858871) | First Line Hepato Cellular Carcinoma (HCC) | Phase 3 | Completed | 1714 | Local Institution | 2009-05 – 2013-09 |
| [NCT03298451](https://clinicaltrials.gov/study/NCT03298451) | Study of Durvalumab and Tremelimumab as First-line Treatment in Patients With Advanced Hepatocellular Carcinoma | Phase 3 | Active Not Recruiting | 1324 | Research Site | 2017-10-11 – 2027-12-31 |
| [NCT00692770](https://clinicaltrials.gov/study/NCT00692770) | Sorafenib as Adjuvant Treatment in the Prevention Of Recurrence of Hepatocellular Carcinoma (STORM) | Phase 3 | Completed | 1114 | Porto Alegre · São Paulo | 2008-08-15 – 2014-11-28 |
| [NCT00300885](https://clinicaltrials.gov/study/NCT00300885) | A Randomized Controlled Trial Comparing Safety and Efficacy of Carboplatin and Paclitaxel Plus or Minus Sorafenib (BAY 43-9006) in Chemonaive Patients… | Phase 3 | Terminated | 926 | Fortaleza · Salvador · Brasília e mais 12 | 2006-02 – 2009-02 |
| [NCT00449033](https://clinicaltrials.gov/study/NCT00449033) | A Phase III Randomized, Double-blind, Placebo Controlled Trial Comparing the Efficacy of Gemcitabine, Cisplatin and Sorafenib to Gemcitabine, Cisplati… | Phase 3 | Completed | 904 | Salvador · Brasília · Goiânia e mais 7 | 2007-02 – 2011-06 |
| [NCT00073307](https://clinicaltrials.gov/study/NCT00073307) | Study of BAY43-9006 in Patients With Unresectable and/or Metastatic Renal Cell Cancer | Phase 3 | Completed | 903 | Curitiba · Porto Alegre | 2003-11 – 2010-04 |
| [NCT03755791](https://clinicaltrials.gov/study/NCT03755791) | Study of Cabozantinib in Combination With Atezolizumab Versus Sorafenib in Participants With Advanced Hepatocellular Carcinoma (HCC) Who Have Not Rece… | Phase 3 | Active Not Recruiting | 837 | Exelixis Clinical Site #184 · Exelixis Clinical Site #89 · Exelixis Clinical Site #98 e mais 9 | 2018-06-10 – 2026-07-31 |
| [NCT00901901](https://clinicaltrials.gov/study/NCT00901901) | Nexavar-Tarceva Combination Therapy for First Line Treatment of Patients Diagnosed With Hepatocellular Carcinoma | Phase 3 | Completed | 732 | Belo Horizonte · Porto Alegre · São Paulo e mais 1 | 2009-05-21 – 2018-05-23 |
| [NCT04039607](https://clinicaltrials.gov/study/NCT04039607) | A Study of Nivolumab in Combination With Ipilimumab in Participants With Advanced Hepatocellular Carcinoma | Phase 3 | Completed | 732 | Local Institution - 0278 · Local Institution · Local Institution - 0061 e mais 10 | 2019-09-30 – 2026-07-09 |
| [NCT00678392](https://clinicaltrials.gov/study/NCT00678392) | Axitinib (AG 013736) As Second Line Therapy For Metastatic Renal Cell Cancer | Phase 3 | Completed | 723 | Clinica Oncologistas Associados · Irmandade da Santa Casa de Misericordia de Porto Alegre (ISCMPA) - Hospital Santa Rita · Fundacao Pio XII Hospital de Cancer de Barretos e mais 1 | 2008-09-03 – 2016-02-25 |
| [NCT00863746](https://clinicaltrials.gov/study/NCT00863746) | A 3rd/4th Line Placebo-controlled Trial of Sorafenib in Patients With Predominantly Non Squamous Non-Small Cell Lung Cancer (NSCLC). | Phase 3 | Completed | 703 | Brasília · Belo Horizonte · Porto Alegre e mais 3 | 2009-04 – 2013-04 |
| [NCT00105443](https://clinicaltrials.gov/study/NCT00105443) | A Phase III Study of Sorafenib in Patients With Advanced Hepatocellular Carcinoma | Phase 3 | Completed | 602 | Porto Alegre · São Paulo · Belo Horizonte | 2005-03 – 2008-11 |

Fonte: ClinicalTrials.gov (filtro AREA[LocationCountry]Brazil AND AREA[StudyType]INTERVENTIONAL); 15 registros encontrados, 12 exibidos, em ordem de fase e número de participantes. Consultado em 2026-12-25.

<!-- review:end br-lt-20261225-sorafenib-1 -->

## Informações de Comercialização no Brasil

<!-- licenses:begin -->

| Registro | Produto | Empresa detentora | Situação |
|------|------|------|------|
| 155370120 | TOSILATO DE SORAFENIBE | ACCORD FARMACÊUTICA LTDA | Ativo |
| 155370124 | SOFANYR | ACCORD FARMACÊUTICA LTDA | Ativo |
| 170560029 | NEXAVAR | BAYER S.A. | Ativo |
| 104290176 | NEXAVAR | BAYER S.A. | Cancelado |

<!-- licenses:end -->

O medicamento consta como comercializado no Brasil, com registros válidos e cancelados (números atualizados no resumo rápido).

<!-- review:begin br-lic-20261106-sorafenib-1 -->

> **Correção de verificação (2026-11-24)**: Texto original: “O medicamento consta como comercializado no Brasil, com 3 registros válidos e 1 cancelado, totalizando 4 registros. Os detalhes de cada registro (nome comercial, forma farmacêutica) não estão disponíveis nos dados compilados para este relatório.” Corrigido conforme os dados abertos de medicamentos da ANVISA: o número ou a situação dos registros informado não correspondia aos dados; o texto não traz mais números fixos, e os números atualizados estão no resumo rápido e na tabela de registros desta página. Fonte: [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv).

<!-- review:end br-lic-20261106-sorafenib-1 -->

## Citotoxicidade

| Item | Conteúdo |
|------|------|
| Classificação de Citotoxicidade | Terapia alvo (inibidor multiquinase) |
| Risco de Mielossupressão | Consulte as advertências e precauções na bula |
| Classificação de Emetogenicidade | Consulte as advertências e precauções na bula |
| Itens de Monitoramento | Hemograma completo, função hepática e renal, pressão arterial |
| Proteção no Manuseio | Consulte as advertências e precauções na bula |

<!-- review:begin br-lf-20261225-sorafenib-1 -->

## Resumo dos fatos dos registros no Brasil

Esta tabela é gerada pelo programa a partir dos dados abertos de medicamentos da ANVISA usados neste relatório. Os dados de Sorafenib têm 4 registros: 3 vigente(s) e 1 cancelado(s). Os números da tabela contam apenas os registros vigentes, e o texto da coluna de itens é transcrito da ANVISA, sem tradução.

| Categoria | Item (como consta na ANVISA) | Registros vigentes |
|------|------|------|
| Classe terapêutica | ANTINEOPLASICO | 3 |
| Categoria regulatória | Genérico | 1 |
| Categoria regulatória | Similar | 1 |
| Categoria regulatória | Novo | 1 |
| Composição | Monofármaco | 3 |
| Empresa detentora | 64171697000146 - ACCORD FARMACÊUTICA LTDA | 2 |
| Empresa detentora | 18459628000115 - BAYER S.A. | 1 |

Fonte: dados abertos de medicamentos da ANVISA, conforme os dados usados neste relatório; contagem sobre 3 registros vigentes. O programa recalcula esta tabela sempre que os dados de registro mudam. Consultado em 2026-12-25.

<!-- review:end br-lf-20261225-sorafenib-1 -->

## Considerações de Segurança

- **Interações Medicamentosas**: foram identificadas 100 interações nos dados compilados; entre as listadas, a de gravidade **maior** é com **dolasetrona**. Há interações de gravidade moderada com, por exemplo, claritromicina, levofloxacino, dexametasona, famotidina, loperamida, palonosetrona, naltrexona e metreleptina, além de vários laxantes e preparos intestinais (bisacodil, picossulfato, polietilenoglicol, sulfato de sódio, lactitol, lactulose). Há interações menores com dapagliflozina, metronidazol e naloxegol.

Para advertências e contraindicações, consulte a bula.

## Conclusão e Próximos Passos

**Decisão: Hold**

**Justificativa:**
- Nenhum estudo testa o sorafenibe diretamente em lipossarcoma; os dados vêm de sarcomas de partes moles em geral e de modelos pré-clínicos em outro tipo de tumor. A pontuação do modelo (0,9982) é alta, mas não substitui evidência clínica, e o mecanismo do sorafenibe não coincide com as principais vias do lipossarcoma (MDM2/CDK4).

**Para prosseguir, é necessário:**
- Dados dos estudos de sarcomas de partes moles analisados por subtipo histológico, para verificar se há resposta em lipossarcoma
- Estudos pré-clínicos de sorafenibe em modelos de lipossarcoma
- Dados detalhados do mecanismo de ação
- Advertências e contraindicações da bula aprovada pela ANVISA para a avaliação de segurança
- Detalhes dos registros (nome comercial e forma farmacêutica)

<!-- review:begin log -->

## Registro de verificação

Abaixo está o registro de verificação desta página: afirmações conferidas com os dados oficiais de registro (dados abertos de medicamentos da ANVISA). As correções se limitam a fatos básicos; as previsões do modelo, os níveis de evidência e as conclusões não foram reescritos. A frase que dizia não haver dados sobre o mecanismo de ação foi substituída por um trecho da bula oficial ou da base de dados citada (com tradução não oficial).

| Data da verificação | Item | Ação | Fonte |
|------|------|------|------|
| 2026-11-24 | “O medicamento consta como comercializado no Brasil, com 3 registros válidos e 1 cancelado, totalizando 4…” → “O medicamento consta como comercializado no Brasil, com registros válidos e cancelados (números atualizados…” | Corrigido (revisado em 2026-11-24; versão anterior guardada no registro) | [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-11-19 | Frase “não há dados sobre o mecanismo de ação” substituída por trecho da bula dos EUA | Frase sobre a falta de dados do mecanismo de ação substituída por um trecho com fonte | [DailyMed: Nexavar (sorafenib) prescribing information, Bayer HealthCare Pharmaceuticals Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b50667e4-5ebc-4968-a646-d605058dbef0) |
| 2026-12-25 | Resumo dos fatos dos registros da ANVISA no Brasil (contagem sobre 3 registros vigentes) | Seção com fontes acrescentada | [ANVISA — dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-12-25 | Ensaios registrados no Brasil: 12 (selecionados no ClinicalTrials.gov pelo país do centro de pesquisa) | Seção com fontes acrescentada | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Aviso de isenção de responsabilidade

Este conteúdo é apenas para fins de pesquisa e não constitui aconselhamento médico.
É necessária validação clínica antes de qualquer aplicação clínica.

---


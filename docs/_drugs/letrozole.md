---
layout: default
title: Letrozole
parent: Apenas Predição do Modelo (L5)
nav_order: 401
evidence_level: L5
indication_count: 4
monitor_inn: "Letrozole"
predicted_indications: ["nipple carcinoma", "Ehrlich tumor carcinoma", "breast fibrocystic disease", "benign mammary dysplasia"]
last_modified_at: 2026-11-20
description: "Letrozole: nova indicação prevista, carcinoma de mamilo (nipple carcinoma) (nível de evidência L5). Indicação original: ANTINEOPLASICO"
---

# Letrozole
{: .fs-9 }

Nível de evidência: **L5** | Indicações previstas: **4** 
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

## Letrozol: inibidor de aromatase → carcinoma de mamilo (nipple carcinoma)
{: .text-alpha }

## Resumo em Uma Frase

Letrozol é um fármaco antineoplásico registrado no Brasil em diversos produtos de uso oncológico.
O modelo TxGNN prevê que pode ser eficaz para **carcinoma de mamilo (nipple carcinoma)**,
atualmente sem ensaios clínicos registrados e com **8 publicações** (principalmente relatos de caso) relacionadas a esta direção.

## Visão Geral Rápida

| Item | Conteúdo |
|------|------|
| Indicação Original | ANTINEOPLASICO; AGENTES ANTINEOPLÁSICOS |
| Nova Indicação Prevista | carcinoma de mamilo (nipple carcinoma) |
| Pontuação de Previsão TxGNN | 0,9976 |
| Nível de Evidência | L5 |
| Situação no Mercado Brasileiro | Comercializado (registros ativos: 17 de 27) |
| Número de Registros | 27 (ativos: 17) |
| Decisão Recomendada | Hold |

## Por que Esta Previsão é Razoável?

Segundo a seção “Mechanism of Action” da bula aprovada pela FDA dos EUA (Prescribing Information) para Letrozole (tradução não oficial): “O crescimento de alguns cânceres de mama é estimulado ou mantido por estrogênios. O tratamento do câncer de mama considerado hormonalmente responsivo (ou seja, positivo para receptores de estrogênio e/ou progesterona ou com status de receptor desconhecido) tem incluído uma variedade de esforços para diminuir os níveis de estrogênio (ovariectomia, adrenalectomia, hipofisectomia) ou inibir os efeitos estrogênicos (antiestrogênios e agentes progestacionais). […] O letrozol é um inibidor competitivo não esteroide do sistema enzimático da aromatase; ele inibe a conversão de andrógenos em estrogênios.” Texto original em inglês: "The growth of some cancers of the breast is stimulated or maintained by estrogens. Treatment of breast cancer thought to be hormonally responsive (i.e., estrogen and/or progesterone receptor positive or receptor unknown) has included a variety of efforts to decrease estrogen levels (ovariectomy, adrenalectomy, hypophysectomy) or inhibit estrogen effects (antiestrogens and progestational agents). […] Letrozole is a nonsteroidal competitive inhibitor of the aromatase enzyme system; it inhibits the conversion of androgens to estrogens." ([DailyMed: Femara (letrozole) prescribing information, Novartis Pharmaceuticals Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=82b77d74-085f-45ac-a7dd-1f5c038bf406), versão de 2026-06-11; acessado em 2026-11-19). Segundo informações conhecidas, o letrozol pertence à classe dos inibidores de aromatase, que reduzem a produção de estrogênio. Essa ação é aplicável a tumores de mama dependentes de hormônio.

O carcinoma de mamilo é uma neoplasia de origem mamária. Se o tumor expressar receptores hormonais, a supressão de estrogênio é mecanisticamente plausível. Contudo, a similaridade com a indicação original ainda não foi analisada em detalhe.

Importante: nenhuma das publicações recuperadas estuda diretamente o letrozol nesta doença. Trata-se de relatos de caso sobre tumores mamários raros ou de localização próxima, sem avaliação do fármaco. Por isso, o nível de evidência é L5, apesar da pontuação elevada do modelo.

## Evidências da Literatura

| PMID | Ano | Tipo | Periódico | Principais Achados |
|------|-----|------|------|---------|
| [33120755](https://pubmed.ncbi.nlm.nih.gov/33120755/) | 2020 | Coorte/relato de caso | Medicine | Eficácia de terapia endócrina neoadjuvante em carcinoma neuroendócrino de mama pouco diferenciado, doença rara sem tratamento padrão |
| [41607681](https://pubmed.ncbi.nlm.nih.gov/41607681/) | 2026 | Relato de caso | Clinical Case Reports | Carcinoma papilar sólido in situ originado no mamilo em mulher de 73 anos; evidência limitada sobre diagnóstico e tratamento |
| [40395253](https://pubmed.ncbi.nlm.nih.gov/40395253/) | 2025 | Relato de caso | Cureus | Recidiva axilar em câncer de mama com secreção papilar sanguinolenta |
| [34495428](https://pubmed.ncbi.nlm.nih.gov/34495428/) | 2021 | Relato de caso | Surgical Case Reports | Câncer de mama acessório na região inframamária |
| [39682607](https://pubmed.ncbi.nlm.nih.gov/39682607/) | 2024 | Relato de caso | Diagnostics | Câncer de mama acessório inframamário metastático sincrônico com câncer de mama ipsilateral |
| [42040393](https://pubmed.ncbi.nlm.nih.gov/42040393/) | 2026 | Relato de caso | Clinical Case Reports | Carcinoma de células altas da mama com polaridade reversa e mutação IDH1 R132 |
| [42305961](https://pubmed.ncbi.nlm.nih.gov/42305961/) | 2026 | Relato de caso | Frontiers in Medicine | Tríade rara de neoplasias: câncer de mama acessório, carcinoma papilar de tireoide e papiloma nasal |
| [42416948](https://pubmed.ncbi.nlm.nih.gov/42416948/) | 2026 | Relato de caso | Cureus | Carcinoma lobular in situ florido com achados ultrassonográficos descritos |

<!-- review:begin br-lt-20261225-letrozole-1 -->

## Ensaios clínicos registrados no Brasil

Esta tabela lista os ensaios clínicos intervencionais registrados no ClinicalTrials.gov que indicam Letrozole como intervenção estudada e que têm pelo menos um centro de pesquisa no Brasil. Ela não é a mesma coisa que a seção “Evidências de Ensaios Clínicos” desta página: aquela seção trata dos ensaios das indicações previstas pelo modelo, sem filtro de país, enquanto esta tabela responde se o medicamento tem ensaios registrados no Brasil. Os títulos dos ensaios e os nomes dos centros são transcritos do registro e não foram traduzidos. O registro de um ensaio não é evidência de que o medicamento funcione para aquela indicação e não altera o nível de evidência nem a recomendação desta página.

| Número de registro | Título do ensaio | Fase | Situação | Participantes | Centro de pesquisa no Brasil | Período |
|------|------|------|------|------|------|------|
| [NCT05161195](https://clinicaltrials.gov/study/NCT05161195) | Roll-over Study to Allow Continued Access to Ribociclib | Phase 4 | Active Not Recruiting | 134 | Novartis Investigative Site | 2022-07-07 – 2030-08-14 |
| [NCT06354439](https://clinicaltrials.gov/study/NCT06354439) | Use of Letrozole for Ectopic Pregnancy | Phase 4 | Recruiting | 130 | Hospital de Clínicas de Porto Alegre | 2024-03-27 – 2026-12-31 |
| [NCT00237133](https://clinicaltrials.gov/study/NCT00237133) | Treatment of Locally Advanced Breast Cancer With Letrozole in Postmenopausal Women | Phase 4 | Completed | 112 | Novartis Investigative Site | 2003-03 – 2009-01-21 |
| [NCT05514054](https://clinicaltrials.gov/study/NCT05514054) | A Study of Imlunestrant Versus Standard Endocrine Therapy in Participants With Early Breast Cancer | Phase 3 | Active Not Recruiting | 8000 | Fundação Pio XII - Hospital de Câncer de Barretos · CTO - Centro de Tratamento Oncológico · Oncocentro de Minas Gerais e mais 33 | 2022-10-04 – 2032-03 |
| [NCT05952557](https://clinicaltrials.gov/study/NCT05952557) | An Adjuvant Endocrine-based Therapy Study of Camizestrant (AZD9833) in ER+/HER2- Early Breast Cancer (CAMBRIA-2) | Phase 3 | Active Not Recruiting | 5511 | Research Site | 2023-10-05 – 2037-05-06 |
| [NCT06492616](https://clinicaltrials.gov/study/NCT06492616) | A Study of Elacestrant Versus Standard Endocrine Therapy in Women and Men With ER+,HER2-, Early Breast Cancer With High Risk of Recurrence | Phase 3 | Active Not Recruiting | 4556 | Instituto D'Or de Pesquisa e Ensino (Oncocentro Servicos Medicos e Hospitalares LTDA) · Centro de Pesquisas Clínicas em Oncologia · CEDOES - Centro de Pesquisa Clinica e Diagnostico do Espirito Santo LTDA e mais 27 | 2024-09-27 – 2032-10 |
| [NCT05774951](https://clinicaltrials.gov/study/NCT05774951) | A Study of Camizestrant in ER+/HER2- Early Breast Cancer After at Least 2 Years of Standard Adjuvant Endocrine Therapy | Phase 3 | Recruiting | 4300 | Research Site | 2023-03-31 – 2036-05-29 |
| [NCT05827081](https://clinicaltrials.gov/study/NCT05827081) | Phase IIIb Study of Ribociclib + ET in Early Breast Cancer | Phase 3 | Active Not Recruiting | 1466 | Novartis Investigative Site | 2024-02-28 – 2030-09-20 |
| [NCT00073528](https://clinicaltrials.gov/study/NCT00073528) | Study Comparing Lapatinib (GW572016) And Letrozole Versus Letrozole In Subjects With Advanced Or Metastatic Breast Cancer | Phase 3 | Completed | 1286 | Novartis Investigative Site | 2003-12-09 – 2018-03-22 |
| [NCT07492641](https://clinicaltrials.gov/study/NCT07492641) | BGB-43395 Plus Letrozole Versus CDK4/6i Plus Letrozole for Patients With Advanced or Metastatic HR+/HER2- Breast Cancer Who Have Not Received Prior Tr… | Phase 3 | Recruiting | 1200 | Fundacao Pio Xii Hospital de Amor de Barretos · Hospital Brasilia · Fundacao Universidade de Caxias Do Sul e mais 12 | 2026-05-22 – 2035-01 |
| [NCT04478266](https://clinicaltrials.gov/study/NCT04478266) | Amcenestrant (SAR439859) Plus Palbociclib as First Line Therapy for Patients With ER (+) HER2(-) Advanced Breast Cancer | Phase 3 | Terminated | 1068 | Investigational Site Number :0760005 · Investigational Site Number :0760006 · Investigational Site Number :0760007 e mais 3 | 2020-10-14 – 2023-05-26 |
| [NCT00171340](https://clinicaltrials.gov/study/NCT00171340) | Zoledronic Acid in the Prevention of Cancer Treatment Related Bone Loss in Postmenopausal Women Receiving Letrozole for Breast Cancer. | Phase 3 | Completed | 1065 | Novartis Investigative Site | 2003-05 – 2010-02 |

Fonte: ClinicalTrials.gov (filtro AREA[LocationCountry]Brazil AND AREA[StudyType]INTERVENTIONAL); 37 registros encontrados, 12 exibidos, em ordem de fase e número de participantes. Consultado em 2026-12-25.

<!-- review:end br-lt-20261225-letrozole-1 -->

## Informações de Comercialização no Brasil

<!-- licenses:begin -->

| Registro | Produto | Empresa detentora | Situação |
|------|------|------|------|
| 100430953 | LETROZOL | EUROFARMA LABORATORIOS S.A. | Ativo |
| 100680100 | FEMARA | NOVARTIS BIOCIENCIAS S.A | Ativo |
| 102351282 | LEFÉMI | EMS S/A | Ativo |
| 105730739 | SABINE | ACHÉ LABORATÓRIOS FARMACÊUTICOS S.A | Ativo |
| 105830933 | LETROZOL | GERMED FARMACEUTICA LTDA | Ativo |
| 109740378 | LETROZOL | BIOLAB SANUS FARMACÊUTICA LTDA | Ativo |
| 116370172 | LETROZOL | BLAU FARMACÊUTICA S.A. | Ativo |
| 116370205 | LETHOZY | BLAU FARMACÊUTICA S.A. | Ativo |
| 123520238 | LETROZOL | RANBAXY FARMACÊUTICA LTDA | Ativo |
| 146820060 | LETROZOL | SUN FARMACÊUTICA DO BRASIL LTDA | Ativo |
| 155370074 | LETROZOL | ACCORD FARMACÊUTICA LTDA | Ativo |
| 156510055 | LETROZOL | ZYDUS NIKKHO FARMACÊUTICA LTDA | Ativo |
| 156510060 | LEMOL | ZYDUS NIKKHO FARMACÊUTICA LTDA | Ativo |
| 174200018 | MAHILA | EUGIA PHARMA INDUSTRIA FARMACEUTICA LTDA | Ativo |
| 178170888 | IVEVI | COSMED INDUSTRIA DE COSMETICOS E MEDICAMENTOS S.A. | Ativo |
| 182610001 | LETROZOL | NATCOFARMA DO BRASIL LTDA | Ativo |
| 182610005 | NOAZY | NATCOFARMA DO BRASIL LTDA | Ativo |
| 100470533 | LETROZOL | SANDOZ DO BRASIL INDÚSTRIA FARMACÊUTICA LTDA | Cancelado |
| 100470536 | LEZIEU | SANDOZ DO BRASIL INDÚSTRIA FARMACÊUTICA LTDA | Cancelado |
| 100470637 | LETROZOL | SANDOZ DO BRASIL INDÚSTRIA FARMACÊUTICA LTDA | Cancelado |
| 100470641 | LETNYZA | SANDOZ DO BRASIL INDÚSTRIA FARMACÊUTICA LTDA | Cancelado |
| 106460219 | BREELET | LABORATORIO QUIMICO FARMACEUTICO BERGAMO LTDA | Cancelado |
| 106460221 | LETROZOL | LABORATORIO QUIMICO FARMACEUTICO BERGAMO LTDA | Cancelado |
| 123520240 | SOLETRE | RANBAXY FARMACÊUTICA LTDA | Cancelado |
| 146820080 | LILIYA | SUN FARMACÊUTICA DO BRASIL LTDA | Cancelado |
| 149320016 | LETROZOL | KEMMI PHARMA LTDA | Cancelado |
| 151430036 | LETROZOL | DR. REDDYS FARMACÊUTICA DO BRASIL LTDA | Cancelado |

<!-- licenses:end -->

## Citotoxicidade

| Item | Conteúdo |
|------|------|
| Classificação de Citotoxicidade | Terapia hormonal (inibidor de aromatase), não citotóxico convencional |
| Risco de Mielossupressão | Baixo |
| Classificação de Emetogenicidade | Baixa |
| Itens de Monitoramento | Consulte as advertências e precauções na bula |
| Proteção no Manuseio | Consulte as advertências e precauções na bula |

<!-- review:begin br-lf-20261225-letrozole-1 -->

## Resumo dos fatos dos registros no Brasil

Esta tabela é gerada pelo programa a partir dos dados abertos de medicamentos da ANVISA usados neste relatório. Os dados de Letrozole têm 27 registros: 17 vigente(s) e 10 cancelado(s). Os números da tabela contam apenas os registros vigentes, e o texto da coluna de itens é transcrito da ANVISA, sem tradução.

| Categoria | Item (como consta na ANVISA) | Registros vigentes |
|------|------|------|
| Classe terapêutica | ANTINEOPLASICO | 14 |
| Classe terapêutica | AGENTES ANTINEOPLÁSICOS | 3 |
| Categoria regulatória | Genérico | 9 |
| Categoria regulatória | Similar | 7 |
| Categoria regulatória | Novo | 1 |
| Composição | Monofármaco | 17 |
| Empresa detentora | 58430828000160 - BLAU FARMACÊUTICA S.A. | 2 |
| Empresa detentora | 05254971000181 - ZYDUS NIKKHO FARMACÊUTICA LTDA | 2 |
| Empresa detentora | 08157293000127 - NATCOFARMA DO BRASIL LTDA | 2 |
| Empresa detentora | 61190096000192 - EUROFARMA LABORATORIOS S.A. | 1 |
| Empresa detentora | 56994502000130 - NOVARTIS BIOCIENCIAS S.A | 1 |
| Empresa detentora | mais 9 itens | 9 |

Fonte: dados abertos de medicamentos da ANVISA, conforme os dados usados neste relatório; contagem sobre 17 registros vigentes. O programa recalcula esta tabela sempre que os dados de registro mudam. Consultado em 2026-12-25.

<!-- review:end br-lf-20261225-letrozole-1 -->

## Considerações de Segurança

- **Interações Medicamentosas**: foram identificadas 100 possíveis interações nos dados compilados. A única classificada como moderada entre as listadas é com aprepitanto; as demais (por exemplo, calcitriol, glimepirida, lansoprazol, omeprazol, metformina, prednisona, sinvastatina) têm gravidade não classificada e requerem avaliação individual.
- **Condições que exigem cautela** (relações de segurança dos dados compilados, não texto de bula): insuficiência hepática, cirrose, osteoporose (inclusive pós-menopausa), hiperbilirrubinemia (inclusive hereditária), síndrome de Gilbert e doença cerebrovascular.

Consulte a bula para as demais informações de segurança.

## Conclusão e Próximos Passos

**Decisão: Hold**

**Justificativa:**
Nenhum ensaio clínico ou estudo publicado avalia o letrozol diretamente no carcinoma de mamilo; há apenas relatos de caso sobre tumores mamários raros. A previsão do modelo é elevada (0,9976), mas sem respaldo empírico direto.

**Para prosseguir, é necessário:**
- Dados do mecanismo de ação (MOA) e análise de similaridade com a indicação original
- Estudos ou séries de casos que avaliem o letrozol especificamente no carcinoma de mamilo, com status de receptores hormonais
- Advertências e contraindicações extraídas da bula da ANVISA para triagem de segurança
- Avaliação de vias de administração e formas farmacêuticas disponíveis

<!-- review:begin log -->

## Registro de verificação

Abaixo está o registro de verificação desta página: afirmações conferidas com os dados oficiais de registro (dados abertos de medicamentos da ANVISA). As correções se limitam a fatos básicos; as previsões do modelo, os níveis de evidência e as conclusões não foram reescritos. A frase que dizia não haver dados sobre o mecanismo de ação foi substituída por um trecho da bula oficial ou da base de dados citada (com tradução não oficial).

| Data da verificação | Item | Ação | Fonte |
|------|------|------|------|
| 2026-11-19 | Frase “não há dados sobre o mecanismo de ação” substituída por trecho da bula dos EUA | Frase sobre a falta de dados do mecanismo de ação substituída por um trecho com fonte | [DailyMed: Femara (letrozole) prescribing information, Novartis Pharmaceuticals Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=82b77d74-085f-45ac-a7dd-1f5c038bf406) |
| 2026-12-25 | Resumo dos fatos dos registros da ANVISA no Brasil (contagem sobre 17 registros vigentes) | Seção com fontes acrescentada | [ANVISA — dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-12-25 | Ensaios registrados no Brasil: 12 (selecionados no ClinicalTrials.gov pelo país do centro de pesquisa) | Seção com fontes acrescentada | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Aviso de isenção de responsabilidade

Este conteúdo é apenas para fins de pesquisa e não constitui aconselhamento médico.
É necessária validação clínica antes de qualquer aplicação clínica.

---


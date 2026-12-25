---
layout: default
title: Trastuzumab
parent: Apenas Predição do Modelo (L5)
nav_order: 651
evidence_level: L5
indication_count: 6
last_modified_at: 2026-11-24
monitor_inn: "Trastuzumab"
predicted_indications: ["malignant cutaneous granular cell skin tumor", "ectomesenchymoma", "human herpesvirus 8-related tumor", "middle ear neuroendocrine tumor", "kidney pelvis sarcomatoid transitional cell carcinoma", "prostatic urethra urothelial carcinoma"]
description: "Trastuzumab: nova indicação prevista, Malignant cutaneous granular cell skin tumor (nível de evidência L5). No Brasil, registros na ANVISA: 15 (ativos: 14)"
---

# Trastuzumab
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

## Trastuzumab: Malignant cutaneous granular cell skin tumor
{: .text-alpha }

## Resumo em Uma Frase

Trastuzumabe é um anticorpo monoclonal anti-HER2, originalmente usado no tratamento do carcinoma de mama HER2-positivo.
O modelo TxGNN prevê que pode ser eficaz para **câncer de mama com receptor de progesterona positivo (progesterone-receptor positive breast cancer)**,
atualmente com **13 ensaios clínicos** e **20 publicações** apoiando esta direção. Na prática, trata-se de um subgrupo da indicação original (tumores HR+/HER2+), e não de um reposicionamento propriamente dito.

## Visão Geral Rápida

| Item | Conteúdo |
|------|------|
| Indicação Original | Não consta nos dados locais |
| Nova Indicação Prevista | Malignant cutaneous granular cell skin tumor |
| Pontuação de Previsão TxGNN | 0.9948 |
| Nível de Evidência | L5 |
| Situação no Mercado Brasileiro | Comercializado (registros ativos: 14 de 15) |
| Número de Registros | 15 (ativos: 14) |
| Decisão Recomendada | Proceed with Guardrails |

## Por que Esta Previsão é Razoável?

Segundo a seção “Mechanism of Action” da bula aprovada pela FDA dos EUA (Prescribing Information) para Trastuzumab (tradução não oficial): “O proto-oncogene HER2 (ou c-erbB2) codifica uma proteína receptora transmembrana de 185 kDa, estruturalmente relacionada ao receptor do fator de crescimento epidérmico. Os produtos de trastuzumabe demonstraram, tanto em ensaios in vitro quanto em animais, inibir a proliferação de células tumorais humanas que superexpressam HER2.” Texto original em inglês: "The HER2 (or c-erbB2) proto-oncogene encodes a transmembrane receptor protein of 185 kDa, which is structurally related to the epidermal growth factor receptor. Trastuzumab products have been shown, in both in vitro assays and in animals, to inhibit the proliferation of human tumor cells that overexpress HER2." ([DailyMed: Ogivri (trastuzumab-dkst) prescribing information, Biocon Biologics Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b6465b44-a6dd-f99c-d009-6851cf05169c), versão de 2026-06-26; acessado em 2026-11-19). Segundo informações conhecidas, o trastuzumabe liga-se ao domínio extracelular do HER2, inibe a sinalização mediada por esse receptor e induz citotoxicidade celular dependente de anticorpo (ADCC).

Uma fração substancial dos cânceres de mama HER2-positivos também expressa receptor de progesterona (perfil HR+/HER2+, ou "triplo-positivo"). Assim, a nova indicação prevista é, na prática, um subgrupo da indicação original, e não uma indicação totalmente nova. A evidência para pacientes HER2-positivos é sólida. Já o benefício em doença PR-positiva HER2-negativa não é sustentado; as exceções são cenários HER2-low, que usam trastuzumabe deruxtecana, um produto diferente.

## Evidências de Ensaios Clínicos

| Número do Ensaio | Fase | Status | Participantes | Principais Achados |
|---------|------|------|------|---------|
| [NCT01275677](https://clinicaltrials.gov/study/NCT01275677) | Phase 3 | Concluído | 3270 | Ensaio adjuvante randomizado: quimioterapia isolada vs. quimioterapia + trastuzumabe em câncer de mama inicial; inclui pacientes HR+ |
| [NCT04629846](https://clinicaltrials.gov/study/NCT04629846) | Phase 3 | Concluído | 517 | Biossimilar de pertuzumabe (QL1209) + trastuzumabe + docetaxel em HER2+ e ER/PR-negativo; foco em equivalência, não em PR+ |
| [NCT00053339](https://clinicaltrials.gov/study/NCT00053339) | Phase 3 | Retirado | 0 | Trastuzumabe com ou sem tamoxifeno em doença estágio IV ER/PR+ e HER2+; diretamente pertinente, mas sem participantes, portanto sem evidência |
| [NCT01750073](https://clinicaltrials.gov/study/NCT01750073) | Phase 2 | Concluído | 92 | Quimioterapia neoadjuvante com e sem trastuzumabe |
| [NCT02260531](https://clinicaltrials.gov/study/NCT02260531) | Phase 2 | Concluído | 36 | Cabozantinibe isolado ou com trastuzumabe em metástases cerebrais; estudo pequeno e exploratório |
| [NCT00134680](https://clinicaltrials.gov/study/NCT00134680) | Phase 2 | Concluído | 33 | Letrozol + trastuzumabe em doença metastática ErbB2+ e ER e/ou PR+ |
| [NCT00194779](https://clinicaltrials.gov/study/NCT00194779) | Phase 2 | Concluído | 50 | Quimioterapia neoadjuvante seguida de trastuzumabe em HER2+; estudo pequeno |
| [NCT04886531](https://clinicaltrials.gov/study/NCT04886531) | Phase 2 | Recrutando | 30 | Neratinibe + terapia endócrina + trastuzumabe pré-operatório em ER+/HER2+ |
| [NCT04334330](https://clinicaltrials.gov/study/NCT04334330) | Phase 2 | Desconhecido | 34 | Palbociclibe, trastuzumabe, pirotinibe e fulvestranto em metástases cerebrais ER/PR+ e HER2+ |
| [NCT02152943](https://clinicaltrials.gov/study/NCT02152943) | Phase 1 | Concluído | 37 | Everolimo, letrozol e trastuzumabe em tumores HR+/HER2+; estudo de dose e segurança |

## Evidências da Literatura

| PMID | Ano | Tipo | Periódico | Principais Achados |
|------|-----|------|------|---------|
| [27179402](https://pubmed.ncbi.nlm.nih.gov/27179402/) | 2016 | RCT | Lancet Oncol | Análise de 5 anos do NeoSphere: pertuzumabe + trastuzumabe neoadjuvante em câncer de mama HER2+ (sobrevida livre de progressão e de doença, segurança) |
| [32353342](https://pubmed.ncbi.nlm.nih.gov/32353342/) | 2020 | RCT | Lancet Oncol | monarcHER: abemaciclibe + trastuzumabe ± fulvestranto vs. quimioterapia + trastuzumabe em HR+/HER2+ avançado |
| [28945833](https://pubmed.ncbi.nlm.nih.gov/28945833/) | 2017 | RCT | Ann Oncol | WSG-ADAPT HER2+/HR-: bloqueio duplo neoadjuvante com ou sem paclitaxel |
| [26874901](https://pubmed.ncbi.nlm.nih.gov/26874901/) | 2016 | RCT | Lancet Oncol | ExteNET: neratinibe após terapia adjuvante com trastuzumabe em HER2+ inicial |
| [41780642](https://pubmed.ncbi.nlm.nih.gov/41780642/) | 2026 | RCT | Ann Oncol | DESTINY-Breast06: trastuzumabe deruxtecana em HR+/HER2-low/ultralow (produto diferente) |
| [29117498](https://pubmed.ncbi.nlm.nih.gov/29117498/) | 2017 | Meta-análise | N Engl J Med | Risco de recorrência em 20 anos após suspender terapia endócrina aos 5 anos em câncer ER+ |
| [15894097](https://pubmed.ncbi.nlm.nih.gov/15894097/) | 2005 | Meta-análise | Lancet | Efeitos de quimioterapia e terapia hormonal na recorrência e sobrevida em 15 anos |
| [31410192](https://pubmed.ncbi.nlm.nih.gov/31410192/) | 2019 | Estudo molecular | Theranostics | Perfil molecular e resposta ao trastuzumabe em tumores ER+/PR+/HER2+ |
| [21151204](https://pubmed.ncbi.nlm.nih.gov/21151204/) | 2011 | Revisão | Nat Rev Clin Oncol | Bloqueio do alvo correto em câncer HER2+ e receptor hormonal positivo |
| [35640077](https://pubmed.ncbi.nlm.nih.gov/35640077/) | 2022 | Diretriz | J Clin Oncol | Atualização da diretriz ASCO sobre terapia sistêmica em câncer de mama HER2+ avançado |

<!-- review:begin br-lt-20261225-trastuzumab-1 -->

## Ensaios clínicos registrados no Brasil

Esta tabela lista os ensaios clínicos intervencionais registrados no ClinicalTrials.gov que indicam Trastuzumab como intervenção estudada e que têm pelo menos um centro de pesquisa no Brasil. Ela não é a mesma coisa que a seção “Evidências de Ensaios Clínicos” desta página: aquela seção trata dos ensaios das indicações previstas pelo modelo, sem filtro de país, enquanto esta tabela responde se o medicamento tem ensaios registrados no Brasil. Os títulos dos ensaios e os nomes dos centros são transcritos do registro e não foram traduzidos. O registro de um ensaio não é evidência de que o medicamento funcione para aquela indicação e não altera o nível de evidência nem a recomendação desta página.

| Número de registro | Título do ensaio | Fase | Situação | Participantes | Centro de pesquisa no Brasil | Período |
|------|------|------|------|------|------|------|
| [NCT00490139](https://clinicaltrials.gov/study/NCT00490139) | ALTTO (Adjuvant Lapatinib And/Or Trastuzumab Treatment Optimisation) Study; BIG 2-06/N063D | Phase 3 | Completed | 8381 | Novartis Investigative Site | 2007-05-16 – 2021-07-01 |
| [NCT00625898](https://clinicaltrials.gov/study/NCT00625898) | BETH Study: Treatment of HER2 Positive Breast Cancer With Chemotherapy Plus Trastuzumab vs Chemotherapy Plus Trastuzumab Plus Bevacizumab | Phase 3 | Terminated | 3509 | Centro Goiano de oncologia · Lifecenter Sistema de Saude S/A · Instituto Nacional de Cancer e mais 10 | 2008-04 – 2014-07 |
| [NCT01702571](https://clinicaltrials.gov/study/NCT01702571) | A Study of Trastuzumab Emtansine in Participants With Human Epidermal Growth Factor Receptor 2 (HER2)-Positive Breast Cancer Who Have Received Prior A… | Phase 3 | Completed | 2185 | *X*Instituto Nacional do Cancer - INCA · Hospital Sao Lucas - PUCRS · Centro de Pesquisas Oncologicas - CEPON e mais 2 | 2012-11-27 – 2020-07-31 |
| [NCT01966471](https://clinicaltrials.gov/study/NCT01966471) | A Study of Trastuzumab Emtansine (Kadcyla) Plus Pertuzumab (Perjeta) Following Anthracyclines in Comparison With Trastuzumab (Herceptin) Plus Pertuzum… | Phase 3 | Completed | 1846 | Hospital Araujo Jorge; Departamento de Ginecologia E Mama · Hospital Sao Lucas - PUCRS · Hospital Nossa Senhora da Conceicao e mais 5 | 2014-01-31 – 2021-06-04 |
| [NCT01772472](https://clinicaltrials.gov/study/NCT01772472) | A Study of Trastuzumab Emtansine Versus Trastuzumab as Adjuvant Therapy in Patients With HER2-Positive Breast Cancer Who Have Residual Tumor in the Br… | Phase 3 | Completed | 1486 | Iop Instituto de Oncologia Do Parana · UPCO - Unidade de Pesquisas Clínicas em Oncologia · Hospital Moinhos de Vento e mais 7 | 2013-04-03 – 2024-05-23 |
| [NCT01572038](https://clinicaltrials.gov/study/NCT01572038) | A Study of Pertuzumab in Combination With Trastuzumab (Herceptin) and a Taxane in First-Line Treatment in Participants With Human Epidermal Growth Fac… | Phase 3 | Completed | 1436 | Oncologistas Associados · Hospital Sao Lucas - PUCRS · Hospital Amaral Carvalho e mais 4 | 2012-06-01 – 2019-09-20 |
| [NCT04873362](https://clinicaltrials.gov/study/NCT04873362) | A Study Evaluating the Efficacy and Safety of Adjuvant Atezolizumab or Placebo and Trastuzumab Emtansine for Participants With HER2-Positive Breast Ca… | Phase 3 | Active Not Recruiting | 1188 | Crio - Centro Regional Integrado de Oncologia · Hospital Sao Rafael - HSR · Hospital Araujo Jorge e mais 7 | 2021-05-04 – 2034-10-02 |
| [NCT04784715](https://clinicaltrials.gov/study/NCT04784715) | Trastuzumab Deruxtecan (T-DXd) With or Without Pertuzumab Versus Taxane, Trastuzumab and Pertuzumab in HER2-positive Metastatic Breast Cancer (DESTINY… | Phase 3 | Active Not Recruiting | 1157 | Research Site | 2021-04-26 – 2029-12-31 |
| [NCT01120184](https://clinicaltrials.gov/study/NCT01120184) | A Study of Trastuzumab Emtansine (T-DM1) Plus Pertuzumab/Pertuzumab Placebo Versus Trastuzumab [Herceptin] Plus a Taxane in Participants With Metastat… | Phase 3 | Completed | 1095 | *X*Instituto Nacional do Cancer - INCA · Liga Norte Riograndense Contra O Câncer · Hospital Nossa Senhora da Conceicao e mais 5 | 2010-07-31 – 2016-09-16 |
| [NCT07060807](https://clinicaltrials.gov/study/NCT07060807) | A Clinical Study of Patritumab Deruxtecan to Treat Breast Cancer (MK-1022-016) | Phase 3 | Recruiting | 1000 | Hospital de Câncer de Recife ( Site 0302) · Liga Norte Riograndense Contra o Câncer ( Site 0301) · Hospital do Câncer Mãe de Deus ( Site 0300) e mais 3 | 2025-07-21 – 2033-07-14 |
| [NCT00829166](https://clinicaltrials.gov/study/NCT00829166) | A Study of Trastuzumab Emtansine Versus Capecitabine + Lapatinib in Participants With HER2-positive Locally Advanced or Metastatic Breast Cancer | Phase 3 | Completed | 991 | Belo Horizonte · Curitiba · Goiânia e mais 8 | 2009-02 – 2015-09 |
| [NCT05113251](https://clinicaltrials.gov/study/NCT05113251) | Trastuzumab Deruxtecan (T-DXd) Alone or in Sequence With THP, Versus Standard Treatment (ddAC-THP), in HER2-positive Early Breast Cancer | Phase 3 | Active Not Recruiting | 927 | Research Site | 2021-10-25 – 2027-04-30 |

Fonte: ClinicalTrials.gov (filtro AREA[LocationCountry]Brazil AND AREA[StudyType]INTERVENTIONAL); 76 registros encontrados, 12 exibidos, em ordem de fase e número de participantes. Consultado em 2026-12-25.

<!-- review:end br-lt-20261225-trastuzumab-1 -->

## Informações de Comercialização no Brasil

<!-- licenses:begin -->

| Registro | Produto | Empresa detentora | Situação |
|------|------|------|------|
| 100330199 | ZEDORA | LIBBS FARMACÊUTICA LTDA | Ativo |
| 100431494 | HERMAB | EUROFARMA LABORATORIOS S.A. | Ativo |
| 101000552 | HERCEPTIN | PRODUTOS ROCHE QUÍMICOS E FARMACÊUTICOS S.A. | Ativo |
| 101000659 | KADCYLA | PRODUTOS ROCHE QUÍMICOS E FARMACÊUTICOS S.A. | Ativo |
| 101000672 | PHESGO | PRODUTOS ROCHE QUÍMICOS E FARMACÊUTICOS S.A. | Ativo |
| 102440016 | KANJINTI | AMGEN BIOTECNOLOGIA DO BRASIL LTDA. | Ativo |
| 104540191 | ENHERTU | DAIICHI SANKYO BRASIL FARMACÊUTICA LTDA | Ativo |
| 105530398 | BISINTEX | ABBOTT LABORATÓRIOS DO BRASIL LTDA | Ativo |
| 109600002 | TECPAR TRASTUZUMABE | INSTITUTO DE TECNOLOGIA DO PARANA | Ativo |
| 110630154 | BIO-MANGUINHOS TRASTUZUMABE | FUNDAÇÃO OSWALDO CRUZ | Ativo |
| 121100473 | TRAZIMERA | PFIZER BRASIL LTDA | Ativo |
| 151430108 | TUZNUE | DR. REDDYS FARMACÊUTICA DO BRASIL LTDA | Ativo |
| 159210003 | ONTRUZANT | SAMSUNG BIOEPIS BR PHARMACEUTICAL LTDA. | Ativo |
| 192160002 | HERZUMA | CELLTRION HEALTHCARE DISTRIBUICAO DE PRODUTOS FARM | Ativo |
| 101000658 | PERJETA HER | PRODUTOS ROCHE QUÍMICOS E FARMACÊUTICOS S.A. | Cancelado |

<!-- licenses:end -->

<!-- review:begin br-lf-20261225-trastuzumab-1 -->

## Resumo dos fatos dos registros no Brasil

Esta tabela é gerada pelo programa a partir dos dados abertos de medicamentos da ANVISA usados neste relatório. Os dados de Trastuzumab têm 15 registros: 14 vigente(s) e 1 cancelado(s). Os números da tabela contam apenas os registros vigentes, e o texto da coluna de itens é transcrito da ANVISA, sem tradução.

| Categoria | Item (como consta na ANVISA) | Registros vigentes |
|------|------|------|
| Classe terapêutica | ANTINEOPLASICO | 12 |
| Classe terapêutica | AGENTES ANTINEOPLÁSICOS | 1 |
| Categoria regulatória | Biológico | 13 |
| Categoria regulatória | Novo | 1 |
| Composição | Monofármaco | 13 |
| Composição | Associação | 1 |
| Empresa detentora | 33009945000123 - PRODUTOS ROCHE QUÍMICOS E FARMACÊUTICOS S.A. | 3 |
| Empresa detentora | 61230314000175 - LIBBS FARMACÊUTICA LTDA | 1 |
| Empresa detentora | 61190096000192 - EUROFARMA LABORATORIOS S.A. | 1 |
| Empresa detentora | 18774815000193 - AMGEN BIOTECNOLOGIA DO BRASIL LTDA. | 1 |
| Empresa detentora | 60874187000184 - DAIICHI SANKYO BRASIL FARMACÊUTICA LTDA | 1 |
| Empresa detentora | mais 7 itens | 7 |

Fonte: dados abertos de medicamentos da ANVISA, conforme os dados usados neste relatório; contagem sobre 14 registros vigentes. O programa recalcula esta tabela sempre que os dados de registro mudam. Consultado em 2026-12-25.

<!-- review:end br-lf-20261225-trastuzumab-1 -->

## Considerações de Segurança

- **Interações Medicamentosas**: foram identificadas 94 interações. Entre as de gravidade **maior**: deferiprona, samário (153Sm) lexidronam, adalimumabe e baricitinibe. Entre as de gravidade **moderada**: paclitaxel, varfarina, dicumarol, zidovudina, cloranfenicol, alentuzumabe, azatioprina, anakinra, canaquinumabe, roflumilaste, palifermina, cloreto de estrôncio Sr-89 e algumas vacinas (toxoide tetânico, antraz).
- Para advertências e contraindicações, consulte a bula.

## Conclusão e Próximos Passos

**Decisão: Proceed with Guardrails**

**Justificativa:**
- Há um ensaio Phase 3 randomizado concluído (n=3270) e várias publicações de RCT apoiando o uso de trastuzumabe em câncer de mama HER2-positivo, que inclui o subgrupo PR-positivo. A indicação prevista sobrepõe-se à indicação original; por isso, o uso deve se restringir a tumores com HER2 confirmado.

**Para prosseguir, é necessário:**
- Confirmar o status de HER2 (superexpressão/amplificação) antes de qualquer uso; não há suporte para doença HER2-negativa.
- Obter as advertências e contraindicações da bula na ANVISA (dados ausentes), incluindo monitoramento cardíaco, dado o risco de cardiotoxicidade descrito na literatura.
- Obter dados detalhados do mecanismo de ação (MOA) na base DrugBank.
- Avaliar o plano de manejo das interações de gravidade maior.

<!-- review:begin br-lic-20261106-trastuzumab-1 -->

> **Correção de verificação (2026-11-06)**: Texto original: “Obter as advertências e contraindicações da bula na ANVISA (dados ausentes), incluindo monitoramento cardíaco, dado o risco de cardiotoxicidade descrito na literatura. / Esclarecer a situação regulatória no Brasil: os dados compilados indicam 0 registros, o que deve ser verificado.” Removido: o número ou a situação dos registros informado não correspondia aos dados de registro (dados abertos de medicamentos da ANVISA, em 2026-11-06). Os números atualizados de registros estão no resumo rápido e nas informações de comercialização. Fonte: [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv).

<!-- review:end br-lic-20261106-trastuzumab-1 -->

<!-- review:begin log -->

## Registro de verificação

Abaixo está o registro de verificação desta página: afirmações conferidas com os dados oficiais de registro (dados abertos de medicamentos da ANVISA). As correções se limitam a fatos básicos; as previsões do modelo, os níveis de evidência e as conclusões não foram reescritos. A frase que dizia não haver dados sobre o mecanismo de ação foi substituída por um trecho da bula oficial ou da base de dados citada (com tradução não oficial).

| Data da verificação | Item | Ação | Fonte |
|------|------|------|------|
| 2026-11-06 | Removido: “Esclarecer a situação regulatória no Brasil: os dados compilados indicam 0 registros, o que deve ser verificado” | Corrigido (revisado em 2026-11-24; versão anterior guardada no registro) | [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-11-19 | Frase “não há dados sobre o mecanismo de ação” substituída por trecho da bula dos EUA | Frase sobre a falta de dados do mecanismo de ação substituída por um trecho com fonte | [DailyMed: Ogivri (trastuzumab-dkst) prescribing information, Biocon Biologics Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b6465b44-a6dd-f99c-d009-6851cf05169c) |
| 2026-12-25 | Resumo dos fatos dos registros da ANVISA no Brasil (contagem sobre 14 registros vigentes) | Seção com fontes acrescentada | [ANVISA — dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-12-25 | Ensaios registrados no Brasil: 12 (selecionados no ClinicalTrials.gov pelo país do centro de pesquisa) | Seção com fontes acrescentada | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Aviso de isenção de responsabilidade

Este conteúdo é apenas para fins de pesquisa e não constitui aconselhamento médico.
É necessária validação clínica antes de qualquer aplicação clínica.

---


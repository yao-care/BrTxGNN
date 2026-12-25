---
layout: default
title: Estradiol Valerate
parent: Apenas Predição do Modelo (L5)
nav_order: 301
evidence_level: L5
indication_count: 10
last_modified_at: 2026-11-25
description: "Estradiol Valerate: nova indicação prevista, Forma sintomática da síndrome do X frágil em mulheres portadoras (sym… (nível de evidência L5). Indicação original: Estrogênios associados a outros fármac…"
monitor_inn: "ESTRADIOL VALERATE"
predicted_indications: ["symptomatic form of fragile X syndrome in female carrier", "blepharophimosis-epicanthus inversus-ptosis", "partial trisomy/tetrasomy of the short arm of chromosome 5", "partial trisomy/tetrasomy of the short arm of chromosome 12", "blepharophimosis-epicanthus inversus-ptosis due to 3q23 rearrangement syndrome", "partial trisomy/tetrasomy of the short arm of chromosome 18", "ovarian remnant syndrome", "anovulation", "luteoma of pregnancy", "ovarian dysfunction"]
---

# Estradiol Valerate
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

## Valerato de Estradiol: De estrogênios/anticoncepcionais para forma sintomática da síndrome do X frágil em mulheres portadoras
{: .text-alpha }

## Resumo em Uma Frase

O valerato de estradiol é um estrogênio, usado originalmente em terapia hormonal e em anticoncepcionais (geralmente em associação com outros fármacos).
O modelo TxGNN prevê que pode ser eficaz para a **forma sintomática da síndrome do X frágil em mulheres portadoras (symptomatic form of fragile X syndrome in female carrier)**, mas atualmente há **0 ensaios clínicos** e **0 publicações** apoiando esta direção específica. Trata-se apenas de uma previsão do modelo.

## Visão Geral Rápida

| Item | Conteúdo |
|------|------|
| Indicação Original | Estrogênios associados a outros fármacos, exclusive androgênios |
| Nova Indicação Prevista | Forma sintomática da síndrome do X frágil em mulheres portadoras (symptomatic form of fragile X syndrome in female carrier) |
| Pontuação de Previsão TxGNN | 0,9994 |
| Nível de Evidência | L5 |
| Situação no Mercado Brasileiro | Comercializado (registros ativos: 12 de 13) |
| Número de Registros | 13 (ativos: 12) |
| Decisão Recomendada | Hold |

## Por que Esta Previsão é Razoável?

Segundo a seção “Clinical Pharmacology” da bula aprovada pela FDA dos EUA (Prescribing Information) para Estradiol Valerate (tradução não oficial): “Embora os estrogênios circulantes existam em um equilíbrio dinâmico de interconversões metabólicas, o estradiol é o principal estrogênio intracelular humano e é substancialmente mais potente que seus metabólitos, estrona e estriol, no nível do receptor. A principal fonte de estrogênio em mulheres adultas com ciclos menstruais normais é o folículo ovariano, que secreta de 70 a 500 mcg de estradiol diariamente, dependendo da fase do ciclo menstrual.” Texto original em inglês: "Although circulating estrogens exist in a dynamic equilibrium of metabolic interconversions, estradiol is the principal intracellular human estrogen and is substantially more potent than its metabolites, estrone and estriol, at the receptor level. The primary source of estrogen in normally cycling adult women is the ovarian follicle, which secretes 70 to 500 mcg of estradiol daily, depending on the phase of the menstrual cycle." ([DailyMed: Delestrogen (estradiol valerate) prescribing information, Par Health USA, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=e8f94df9-0692-4462-a7f0-fe019a0a3f07), versão de 2026-05-13; acessado em 2026-11-19). Segundo informações conhecidas, o valerato de estradiol é um pró-fármaco do estradiol, o principal estrogênio natural, e foi registrado no Brasil como estrogênio associado a outros fármacos, anticoncepcional e hormônio sexual.

Mulheres portadoras da pré-mutação do gene FMR1 podem desenvolver insuficiência ovariana primária associada ao X frágil (FXPOI). Nesse cenário, a reposição de estrogênio é uma medida de suporte plausível para a deficiência hormonal. A relação, porém, é inferida: ela trataria o componente endócrino, não a síndrome em si.

Não foram encontrados ensaios ou literatura que sustentem essa ligação, e a pontuação elevada do modelo não substitui evidência clínica.

## Outras Previsões do Modelo

Os dados compilados incluem outras indicações previstas pelo modelo TxGNN (deep learning), todas com pontuação igual ou superior a 0.9991:

| Posição | Indicação Prevista | Pontuação | Nível | Observação |
|------|------|------|------|------|
| 2 | Blefarofimose-epicanto inverso-ptose (BPES) | 0,9992 | L5 | Reposição estrogênica poderia tratar apenas a insuficiência ovariana associada, não o fenótipo ocular/craniofacial |
| 3 | Trissomia/tetrassomia parcial do braço curto do cromossomo 5 | 0,9992 | L5 | Sem relação mecanística identificável |
| 4 | Trissomia/tetrassomia parcial do braço curto do cromossomo 12 | 0,9992 | L5 | Sem relação mecanística identificável |
| 5 | BPES por rearranjo 3q23 | 0,9992 | L5 | Mesma lógica do BPES, apenas componente endócrino |
| 6 | Trissomia/tetrassomia parcial do braço curto do cromossomo 18 | 0,9992 | L5 | Sem relação mecanística identificável |
| 7 | Anovulação | 0,9991 | L3 | Único caso com ensaio clínico registrado; evidência mista |
| 8 | Síndrome do remanescente ovariano | 0,9991 | L5 | Estrogênio exógeno não é tratamento estabelecido e pode ser contraproducente |
| 9 | Luteoma da gravidez | 0,9991 | L5 | Sem justificativa para uso de estradiol |
| 10 | Disfunção ovariana | 0,9991 | L4 | Apoio indireto, com formulação diferente |

A indicação mais bem sustentada por dados é a **anovulação** (detalhada abaixo), embora o relatório siga a previsão de maior pontuação.

## Evidências de Ensaios Clínicos

Atualmente não há ensaios clínicos relacionados registrados para a indicação principal (síndrome do X frágil sintomática em mulheres portadoras).

Para referência, o ensaio disponível para a segunda indicação mais bem sustentada (anovulação):

| Número do Ensaio | Fase | Status | Participantes | Principais Achados |
|---------|------|------|------|---------|
| [NCT02186782](https://clinicaltrials.gov/study/NCT02186782) | Phase 4 | Desconhecido | 600 | Estradiol associado a citrato de clomifeno versus citrato de clomifeno isolado na indução da ovulação em mulheres inférteis; sem resultados disponíveis e sem confirmação de que o estradiol seja o valerato |

## Evidências da Literatura

Atualmente não há literatura relacionada para a indicação principal.

Para referência, publicações selecionadas ligadas à anovulação e à disfunção ovariana (a maioria usa o valerato de estradiol como **indutor** de ovário policístico em modelos animais, ou seja, o fármaco causa o problema em vez de tratá-lo):

| PMID | Ano | Tipo | Periódico | Principais Achados |
|------|-----|------|------|---------|
| [36063826](https://pubmed.ncbi.nlm.nih.gov/36063826/) | 2022 | Estudo clínico randomizado | Gynecol Endocrinol | Efeito de diferentes doses de estrogênio (valerato de estradiol 4, 6 e 9 mg/dia) na expressão de receptores e na função ovariana em 88 pacientes com aborto recorrente inexplicado |
| [33749482](https://pubmed.ncbi.nlm.nih.gov/33749482/) | 2021 | Estudo clínico | Gynecol Endocrinol | Estradiol/acetato de nomegestrol no controle de sintomas e da progressão de endometriose ovariana e profunda (formulação diferente) |
| [9024224](https://pubmed.ncbi.nlm.nih.gov/9024224/) | 1997 | Estudo clínico | J Clin Endocrinol Metab | Efeitos da terapia hormonal com valerato de estradiol sobre os níveis de óxido nítrico em mulheres pós-menopausa |
| [1472813](https://pubmed.ncbi.nlm.nih.gov/1472813/) | 1992 | Série de casos | J Assist Reprod Genet | Valerato de estradiol oral (6 mg/dia) e progesterona em programa de doação de óvulos para mulheres com falência ovariana |
| [34171379](https://pubmed.ncbi.nlm.nih.gov/34171379/) | 2021 | Revisão | Life Sci | Modelos animais para compreender a etiopatogenia da síndrome dos ovários policísticos |
| [40774400](https://pubmed.ncbi.nlm.nih.gov/40774400/) | 2025 | Revisão | J Steroid Biochem Mol Biol | Análise dos agentes indutores de SOP em modelos animais |
| [12960066](https://pubmed.ncbi.nlm.nih.gov/12960066/) | 2003 | Estudo animal | Endocrinology | Valerato de estradiol administrado em ratas pré-púberes rompe a ciclicidade e causa morfologia ovariana cística na vida adulta |
| [36029055](https://pubmed.ncbi.nlm.nih.gov/36029055/) | 2022 | Estudo animal | Int J Fertil Steril | Eugenol como tratamento em ratas com ovários policísticos induzidos por valerato de estradiol |
| [16727693](https://pubmed.ncbi.nlm.nih.gov/16727693/) | 1995 | Estudo animal | Theriogenology | Disfunção ovariana induzida por valerato de estradiol em novilhas |
| [30193590](https://pubmed.ncbi.nlm.nih.gov/30193590/) | 2018 | Estudo animal | Reprod Biol Endocrinol | Desnervação simpática farmacológica previne a SOP em ratas injetadas com valerato de estradiol |

<!-- review:begin br-lt-20261225-estradiol_valerate-1 -->

## Ensaios clínicos registrados no Brasil

Esta tabela lista os ensaios clínicos intervencionais registrados no ClinicalTrials.gov que indicam Estradiol Valerate como intervenção estudada e que têm pelo menos um centro de pesquisa no Brasil. Ela não é a mesma coisa que a seção “Evidências de Ensaios Clínicos” desta página: aquela seção trata dos ensaios das indicações previstas pelo modelo, sem filtro de país, enquanto esta tabela responde se o medicamento tem ensaios registrados no Brasil. Os títulos dos ensaios e os nomes dos centros são transcritos do registro e não foram traduzidos. O registro de um ensaio não é evidência de que o medicamento funcione para aquela indicação e não altera o nível de evidência nem a recomendação desta página.

| Número de registro | Título do ensaio | Fase | Situação | Participantes | Centro de pesquisa no Brasil | Período |
|------|------|------|------|------|------|------|
| [NCT00307632](https://clinicaltrials.gov/study/NCT00307632) | An Open-label Study to Evaluate Contraceptive Efficacy and Safety of the Transdermal Contraceptive System of Norelgestromine and Ethinyl Estradiol | Phase 4 | Completed | 580 | Belo Horizonte · Botucatu · Brasília e mais 6 | 2003-02 – 2004-12 |
| [NCT01103518](https://clinicaltrials.gov/study/NCT01103518) | Ethinyl Estradiol and Cyproterone Acetate in Irregular Menstruation | Phase 4 | Unknown | 100 | Hospital das Clínicas de Teresópolis | 2009-12 – 2011-01 |
| [NCT07714616](https://clinicaltrials.gov/study/NCT07714616) | Evaluation of the Contraceptive Efficacy and Safety of a New Concentration of an Antiandrogenic Progestogen Combined With a Reduced-Dose Estrogen (LUN… | Phase 3 | Not Yet Recruiting | 1600 | Eurofarma Laboratórios S.A | 2027-05-31 – 2030-05-31 |
| [NCT03654274](https://clinicaltrials.gov/study/NCT03654274) | SPIRIT EXTENSION: Efficacy and Safety Extension Study of Relugolix in Women With Endometriosis-Associated Pain | Phase 3 | Completed | 802 | Passo Fundo · Porto Alegre · São Bernardo do Campo e mais 2 | 2018-05-22 – 2023-01-31 |
| [NCT03204331](https://clinicaltrials.gov/study/NCT03204331) | SPIRIT 2: Efficacy and Safety Study of Relugolix in Women With Endometriosis-Associated Pain | Phase 3 | Completed | 623 | Passo Fundo · Porto Alegre · São Bernardo do Campo e mais 1 | 2017-11-01 – 2021-05-31 |
| [NCT06905210](https://clinicaltrials.gov/study/NCT06905210) | Study of New Antiandrogenic Progestogen + Low-dose Estrogen for Moderate Acne Vulgaris | Phase 3 | Recruiting | 531 | Clinica Ibis Salvador · Instituto de Gestão Estratégica de Saúde do Distrito Federal-IGESDF · ICF Ciências Farmacêutica - Unidade Clínica e mais 15 | 2026-08-24 – 2027-03 |
| [NCT00195559](https://clinicaltrials.gov/study/NCT00195559) | Study Evaluating Combination of Levonorgestrel and Ethinyl Estradiol in Pre-Menstrual Dysphoric Disorder | Phase 3 | Completed | 526 | Curitiba · Goiânia · Porto Alegre e mais 3 | 2005-09 – 2007-12 |
| [NCT03412890](https://clinicaltrials.gov/study/NCT03412890) | LIBERTY EXTENSION: Efficacy and Safety Extension Study of Relugolix in Women With Heavy Menstrual Bleeding Associated With Uterine Fibroids | Phase 3 | Completed | 477 | Santo Andre · Santo André · São Bernardo Do Campo e mais 3 | 2017-10-19 – 2021-01-13 |
| [NCT03049735](https://clinicaltrials.gov/study/NCT03049735) | LIBERTY 1: Efficacy & Safety Study of Relugolix in Women With Heavy Menstrual Bleeding Associated With Uterine Fibroids | Phase 3 | Completed | 388 | Curitiba · Porto Alegre · Ribeirao Preto e mais 2 | 2017-04-26 – 2020-08-24 |
| [NCT03103087](https://clinicaltrials.gov/study/NCT03103087) | LIBERTY 2: Efficacy & Safety Study of Relugolix in Women With Heavy Menstrual Bleeding Associated With Uterine Fibroids | Phase 3 | Completed | 382 | Botucatu · Porto Alegre · São Paulo | 2017-06-14 – 2020-09-16 |
| [NCT03751124](https://clinicaltrials.gov/study/NCT03751124) | Study of Relugolix With Estradiol and Norethindrone Acetate in Women With Heavy Menstrual Bleeding Associated With Uterine Fibroids | Phase 3 | Completed | 229 | Porto Alegre · São Bernardo do Campo · Sao Paulo e mais 1 | 2018-10-16 – 2021-10-20 |
| [NCT00905723](https://clinicaltrials.gov/study/NCT00905723) | The Effects of Isoflavone and Estrogen in Sex Response in Climacteric Women | Phase 3 | Unknown | 60 | Ambulatório de Ginecologia Endócrina | 2009-05 |

Fonte: ClinicalTrials.gov (filtro AREA[LocationCountry]Brazil AND AREA[StudyType]INTERVENTIONAL); 22 registros encontrados, 12 exibidos, em ordem de fase e número de participantes. Consultado em 2026-12-25.

<!-- review:end br-lt-20261225-estradiol_valerate-1 -->

## Informações de Comercialização no Brasil

Dos 13 registros, 12 estão válidos. Principais registros:

<!-- licenses:begin -->

| Registro | Produto | Situação |
|------|------|------|
| 100430928 | ENANTATO DE NORETISTERONA + VALERATO DE ESTRADIOL | Ativo |
| 100431587 | VALERATO DE ESTRADIOL + DIENOGESTE | Ativo |
| 100431608 | IBYZA | Ativo |
| 104971494 | CLIMENE | Ativo |
| 104971569 | CICLOPRIMOGYNA | Ativo |
| 115600215 | ENANTATO DE NORETISTERONA + VALERATO DE ESTRADIOL | Ativo |
| 115600224 | NOREGYNA | Ativo |
| 115600234 | ENANTATO DE NORETISTERONA + VALERATO DE ESTRADIOL | Ativo |
| 115600240 | FINIFERT | Ativo |
| 170560043 | MESIGYNA | Ativo |
| 170560049 | QLAIRA | Ativo |
| 170560127 | TAMBELLA | Ativo |
| 170560054 | CICLOPRIMOGYNA | Cancelado |

<!-- licenses:end -->

<!-- review:begin br-lf-20261225-estradiol_valerate-1 -->

## Resumo dos fatos dos registros no Brasil

Esta tabela é gerada pelo programa a partir dos dados abertos de medicamentos da ANVISA usados neste relatório. Os dados de Estradiol Valerate têm 13 registros: 12 vigente(s) e 1 cancelado(s). Os números da tabela contam apenas os registros vigentes, e o texto da coluna de itens é transcrito da ANVISA, sem tradução.

| Categoria | Item (como consta na ANVISA) | Registros vigentes |
|------|------|------|
| Classe terapêutica | ANTICONCEPCIONAIS | 7 |
| Classe terapêutica | ESTROGENOS ASSOCS A OUTROS FARMACOS EXCLUSIVE ANDROGENOS | 4 |
| Classe terapêutica | HORMONIOS SEXUAIS EXCLUSIVE OCITOCICOS | 1 |

Fonte: dados abertos de medicamentos da ANVISA, conforme os dados usados neste relatório; contagem sobre 12 registros vigentes. O programa recalcula esta tabela sempre que os dados de registro mudam. Consultado em 2026-12-25.

<!-- review:end br-lf-20261225-estradiol_valerate-1 -->

## Considerações de Segurança

- **Contraindicações segundo o grafo de conhecimento (não extraídas da bula)**: o grafo de conhecimento do TxGNN associa o fármaco a contraindicação em, entre outras, hipertensão, epilepsia, doença hepática, doença da vesícula biliar, doença renal, insuficiência cardíaca congestiva, porfiria, lúpus eritematoso sistêmico, asma, diabetes mellitus, hipertrigliceridemia, hipotireoidismo, hipercalcemia, hiperplasia prostática benigna, ginecomastia e transtornos de ansiedade/distímicos. Esses itens devem ser confirmados na bula.
- **Interações medicamentosas**: nenhuma interação foi encontrada na consulta realizada.

Para advertências e contraindicações oficiais, consulte a bula.

## Conclusão e Próximos Passos

**Decisão: Hold**

**Justificativa:**
- A previsão principal tem apenas suporte do modelo (L5), sem ensaios nem literatura. A relação plausível (FXPOI) trataria apenas o componente ovariano.

<!-- review:begin br-lic-20261106-estradiol_valerate-1 -->

> **Correção de verificação (2026-11-06)**: Texto original: “A relação plausível (FXPOI) trataria apenas o componente ovariano. Além disso, não há registro válido no Brasil, o que dificulta qualquer avanço regulatório imediato.” Removido: a afirmação de que os registros estariam cancelados, vencidos ou inválidos não correspondia aos dados de registro (dados abertos de medicamentos da ANVISA, em 2026-11-06). Os números atualizados de registros estão no resumo rápido e nas informações de comercialização. Fonte: [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv).

<!-- review:end br-lic-20261106-estradiol_valerate-1 -->

**Para prosseguir, é necessário:**
- Revisão da literatura específica sobre reposição estrogênica em FXPOI/portadoras da pré-mutação FMR1
- Dados de mecanismo de ação (MOA), atualmente ausentes
- Bula e informações de advertências/contraindicações da ANVISA, ainda não obtidas
- Avaliação da viabilidade regulatória
- Se houver interesse em indicações com algum apoio (anovulação), aguardar resultados do NCT02186782 e confirmar a formulação de estradiol utilizada

<!-- review:begin br-lic-20261106-estradiol_valerate-2 -->

> **Correção de verificação (2026-11-06)**: Texto original: “Avaliação da viabilidade regulatória, pois não há registros válidos e as formas farmacêuticas não constam nos dados” Removido: a afirmação de que os registros estariam cancelados, vencidos ou inválidos não correspondia aos dados de registro (dados abertos de medicamentos da ANVISA, em 2026-11-06). Os números atualizados de registros estão no resumo rápido e nas informações de comercialização. Fonte: [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv).

<!-- review:end br-lic-20261106-estradiol_valerate-2 -->

<!-- review:begin log -->

## Registro de verificação

Abaixo está o registro de verificação desta página: afirmações conferidas com os dados oficiais de registro (dados abertos de medicamentos da ANVISA). As correções se limitam a fatos básicos; as previsões do modelo, os níveis de evidência e as conclusões não foram reescritos. A frase que dizia não haver dados sobre o mecanismo de ação foi substituída por um trecho da bula oficial ou da base de dados citada (com tradução não oficial).

| Data da verificação | Item | Ação | Fonte |
|------|------|------|------|
| 2026-11-06 | Removido: “Além disso, não há registro válido no Brasil, o que dificulta qualquer avanço regulatório imediato” | Corrigido (revisado em 2026-11-24; versão anterior guardada no registro) | [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-11-06 | Removido: “pois não há registros válidos e as formas farmacêuticas não constam nos dados” | Corrigido (revisado em 2026-11-24; versão anterior guardada no registro) | [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-11-19 | Frase “não há dados sobre o mecanismo de ação” substituída por trecho da bula dos EUA | Frase sobre a falta de dados do mecanismo de ação substituída por um trecho com fonte | [DailyMed: Delestrogen (estradiol valerate) prescribing information, Par Health USA, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=e8f94df9-0692-4462-a7f0-fe019a0a3f07) |
| 2026-12-25 | Resumo dos fatos dos registros da ANVISA no Brasil (contagem sobre 12 registros vigentes) | Seção com fontes acrescentada | [ANVISA — dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-12-25 | Ensaios registrados no Brasil: 12 (selecionados no ClinicalTrials.gov pelo país do centro de pesquisa) | Seção com fontes acrescentada | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Aviso de isenção de responsabilidade

Este conteúdo é apenas para fins de pesquisa e não constitui aconselhamento médico.
É necessária validação clínica antes de qualquer aplicação clínica.

---


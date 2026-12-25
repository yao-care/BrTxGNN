---
layout: default
title: Selumetinib
parent: Apenas Predição do Modelo (L5)
nav_order: 583
evidence_level: L5
indication_count: 10
last_modified_at: 2026-11-24
description: "Selumetinib: nova indicação prevista, Lentiginose generalizada familiar (familial generalized lentiginosis) (nível de evidência L5). Indicação original: Agentes antineoplásicos e imunomoduladores"
monitor_inn: "selumetinib"
predicted_indications: ["familial generalized lentiginosis", "gastrocutaneous syndrome", "rhabdoid tumor", "congenital multiple café-au-lait macules-increased sister chromatid exchange syndrome", "acromelanosis", "Moynahan syndrome", "leukonychia totalis-acanthosis-nigricans-like lesions-abnormal hair syndrome", "osteopathia striata-pigmentary dermopathy-white forelock syndrome", "peripheral nerve schwannoma", "trigeminal schwannoma"]
---

# Selumetinib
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

## Selumetinibe: De agente antineoplásico e imunomodulador a lentiginose generalizada familiar
{: .text-alpha }

## Resumo em Uma Frase

Selumetinibe (KOSELUGO) é um inibidor de MEK registrado na ANVISA na categoria "agentes antineoplásicos e imunomoduladores".
O modelo TxGNN prevê que pode ser eficaz para **lentiginose generalizada familiar (familial generalized lentiginosis)**, mas, para esta indicação, **não há ensaios clínicos nem publicações** nos dados compilados; a previsão é puramente computacional.

Observação: entre as 10 previsões, a que reúne mais evidências é **schwannoma de nervo periférico** (3 ensaios clínicos e 6 publicações). Ela é apresentada abaixo como referência complementar.

## Visão Geral Rápida

| Item | Conteúdo |
|------|------|
| Indicação Original | Agentes antineoplásicos e imunomoduladores |
| Nova Indicação Prevista | Lentiginose generalizada familiar (familial generalized lentiginosis) |
| Pontuação de Previsão TxGNN | 0,9996 |
| Nível de Evidência | L5 |
| Situação no Mercado Brasileiro | Comercializado (registros ativos: 1 de 1) |
| Número de Registros | 1 (ativos: 1) |
| Decisão Recomendada | Hold |

## Por que Esta Previsão é Razoável?

Segundo a seção “Mechanism of Action” da bula aprovada pela FDA dos EUA (Prescribing Information) para Selumetinib (tradução não oficial): “O selumetinibe é um inibidor das quinases 1 e 2 da proteína quinase ativada por mitógeno (MEK1/2). As proteínas MEK1/2 são reguladoras a montante da via da quinase relacionada a sinais extracelulares (ERK). Tanto a MEK quanto a ERK são componentes essenciais da via RAF-MEK-ERK regulada por RAS, que frequentemente está ativada em diferentes tipos de câncer.” Texto original em inglês: "Selumetinib is an inhibitor of mitogen-activated protein kinase kinases 1 and 2 (MEK1/2). MEK1/2 proteins are upstream regulators of the extracellular signal-related kinase (ERK) pathway. Both MEK and ERK are critical components of the RAS-regulated RAF-MEK-ERK pathway, which is often activated in different types of cancers." ([DailyMed: Koselugo (selumetinib) prescribing information, AstraZeneca Pharmaceuticals LP](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=7d042c61-f28f-4ab5-ab10-d7558c0d49ff), versão de 2026-05-26; acessado em 2026-11-19). Segundo informações conhecidas, selumetinibe é um inibidor de MEK1/2 da via RAS-RAF-MEK-ERK, usado em tumores ligados a essa via, e mecanisticamente pode ser aplicável a doenças com desregulação da via MAPK.

Síndromes de lentiginose pigmentar frequentemente envolvem desregulação da via RAS/MAPK (biologia semelhante às RASopatias), de modo que a inibição de MEK é plausível. Ainda assim, não foram recuperados ensaios nem literatura, e a pontuação elevada do TxGNN é apenas uma previsão computacional.

Outras previsões do ranking seguem o mesmo padrão: várias síndromes pigmentares ou raras (acromelanose, síndrome de Moynahan, entre outras) têm justificativa mecanística fraca ou inexistente. Já o **schwannoma de nervo periférico** tem justificativa mais sólida: schwannomas associados à NF2 e à NF1 envolvem perda de merlina/neurofibromina e ativação da via RAS-RAF-MEK-ERK.

## Evidências de Ensaios Clínicos

Para lentiginose generalizada familiar, atualmente não há ensaios clínicos relacionados registrados.

Para referência, ensaios das previsões com mais evidências:

| Número do Ensaio | Fase | Status | Participantes | Principais Achados |
|---------|------|------|------|---------|
| [NCT03095248](https://clinicaltrials.gov/study/NCT03095248) | Phase 2 | Encerrado (terminado) | 10 | Selumetinibe em tumores relacionados à NF2 (schwannoma). Encerrado precocemente, com poder limitado; sem conclusão de eficácia nos dados disponíveis |
| [NCT07707947](https://clinicaltrials.gov/study/NCT07707947) | Phase 2 | Ainda não recrutando | 20 | Estudo de braço único de inibidor de MEK1/2 (selumetinibe) em schwannomatose relacionada à NF2; sem resultados |
| [NCT07713745](https://clinicaltrials.gov/study/NCT07713745) | Phase 2 | Ainda não recrutando | 200 | Plataforma adaptativa PRIME-NF2 em schwannomatose NF2; papel do selumetinibe não especificado; sem resultados |
| [NCT03155620](https://clinicaltrials.gov/study/NCT03155620) | Phase 2 | Ativo, sem recrutamento | 1377 | Pediatric MATCH, triagem molecular em tumores pediátricos (inclui tumor rabdoide); selumetinibe é um dos braços, sem dados de eficácia específicos |

## Evidências da Literatura

Para lentiginose generalizada familiar, atualmente não há literatura relacionada.

Literatura das previsões relacionadas (schwannoma e tumor rabdoide):

| PMID | Ano | Tipo | Periódico | Principais Achados |
|------|-----|------|------|---------|
| [37906356](https://pubmed.ncbi.nlm.nih.gov/37906356/) | 2023 | Revisão | Current Oncology Reports | Manejo de tumores do sistema nervoso na neurofibromatose; inibidores de MEK mostraram benefício |
| [37046591](https://pubmed.ncbi.nlm.nih.gov/37046591/) | 2023 | Diretriz de especialistas | Cancers | Recomendações EURACAN para tumores de nervos periféricos e cranianos; evidência escassa pela raridade |
| [38058737](https://pubmed.ncbi.nlm.nih.gov/38058737/) | 2023 | Relato de caso | Mol Ther Methods Clin Dev | Resposta parcial ao selumetinibe em ependimoma associado à NF2 |
| [38216572](https://pubmed.ncbi.nlm.nih.gov/38216572/) | 2024 | Pré-clínico | Nature Communications | Interações entre supressores tumorais da NF1/NF2 na desdiferenciação de tumores de células de Schwann e resistência ao tratamento |
| [25638158](https://pubmed.ncbi.nlm.nih.gov/25638158/) | 2015 | Pré-clínico | Oncotarget | A via MAPK é alvo terapêutico em tumores teratoides/rabdoides atípicos após disrupção de LIN28 |

<!-- review:begin br-lt-20261225-selumetinib-1 -->

## Ensaios clínicos registrados no Brasil

Esta tabela lista os ensaios clínicos intervencionais registrados no ClinicalTrials.gov que indicam Selumetinib como intervenção estudada e que têm pelo menos um centro de pesquisa no Brasil. Ela não é a mesma coisa que a seção “Evidências de Ensaios Clínicos” desta página: aquela seção trata dos ensaios das indicações previstas pelo modelo, sem filtro de país, enquanto esta tabela responde se o medicamento tem ensaios registrados no Brasil. Os títulos dos ensaios e os nomes dos centros são transcritos do registro e não foram traduzidos. O registro de um ensaio não é evidência de que o medicamento funcione para aquela indicação e não altera o nível de evidência nem a recomendação desta página.

| Número de registro | Título do ensaio | Fase | Situação | Participantes | Centro de pesquisa no Brasil | Período |
|------|------|------|------|------|------|------|
| [NCT01933932](https://clinicaltrials.gov/study/NCT01933932) | Assess Efficacy & Safety of Selumetinib in Combination With Docetaxel in Patients Receiving 2nd Line Treatment for v-Ki-ras2 Kirsten Rat Sarcoma Viral… | Phase 3 | Active Not Recruiting | 510 | Research Site | 2013-09-25 – 2026-12-31 |
| [NCT01843062](https://clinicaltrials.gov/study/NCT01843062) | Comparing Complete Remission After Treatment With Selumetinib/Placebo in Patient With Differentiated Thyroid Cancer | Phase 3 | Terminated | 233 | Research Site | 2013-08-27 – 2019-03-06 |
| [NCT04924608](https://clinicaltrials.gov/study/NCT04924608) | Efficacy and Safety of Selumetinib in Adults With NF1 Who Have Symptomatic, Inoperable Plexiform Neurofibromas | Phase 3 | Active Not Recruiting | 145 | Research Site | 2021-11-19 – 2029-02-15 |
| [NCT00936221](https://clinicaltrials.gov/study/NCT00936221) | Comparison of AZD6244 in Combination With Dacarbazine Versus (vs) Dacarbazine Alone in BRAF Mutation Positive Melanoma Patients | Phase 2 | Completed | 385 | Research Site | 2009-07 – 2014-11 |
| [NCT01750281](https://clinicaltrials.gov/study/NCT01750281) | Assess Efficacy and Safety of AZD6244 in Combination With Docetaxel in Patients Receiving Second Line Non Small Cell Lung Cancer Treatment. | Phase 2 | Completed | 212 | Research Site | 2012-12-18 – 2022-10-31 |
| [NCT00890825](https://clinicaltrials.gov/study/NCT00890825) | AZD6244 in Combination With Docetaxel Versus Docetaxel Alone in KRAS Mutation Positive NSCLC Patients | Phase 2 | Completed | 88 | Research Site | 2009-04-20 – 2016-11-02 |

Fonte: ClinicalTrials.gov (filtro AREA[LocationCountry]Brazil AND AREA[StudyType]INTERVENTIONAL); 6 registros encontrados, 6 exibidos, em ordem de fase e número de participantes. Consultado em 2026-12-25.

<!-- review:end br-lt-20261225-selumetinib-1 -->

## Informações de Comercialização no Brasil

<!-- licenses:begin -->

| Registro | Produto | Empresa detentora | Situação |
|------|------|------|------|
| 116180285 | KOSELUGO | ASTRAZENECA DO BRASIL LTDA | Ativo |

<!-- licenses:end -->

## Citotoxicidade

| Item | Conteúdo |
|------|------|
| Classificação de Citotoxicidade | Terapia alvo (inibidor de MEK1/2) |
| Risco de Mielossupressão | Consulte as advertências e precauções na bula |
| Classificação de Emetogenicidade | Consulte as advertências e precauções na bula |
| Itens de Monitoramento | Consulte as advertências e precauções na bula |
| Proteção no Manuseio | Consulte as advertências e precauções na bula |

<!-- review:begin br-lf-20261225-selumetinib-1 -->

## Resumo dos fatos dos registros no Brasil

Esta tabela é gerada pelo programa a partir dos dados abertos de medicamentos da ANVISA usados neste relatório. Os dados de Selumetinib têm 1 registro: 1 vigente(s) e 0 cancelado(s). Os números da tabela contam apenas os registros vigentes, e o texto da coluna de itens é transcrito da ANVISA, sem tradução.

| Categoria | Item (como consta na ANVISA) | Registros vigentes |
|------|------|------|
| Classe terapêutica | AGENTES ANTINEOPLÁSICOS E IMUNOMODULADORES | 1 |
| Categoria regulatória | Novo | 1 |
| Composição | Monofármaco | 1 |
| Empresa detentora | 60318797000100 - ASTRAZENECA DO BRASIL LTDA | 1 |

Fonte: dados abertos de medicamentos da ANVISA, conforme os dados usados neste relatório; contagem sobre 1 registro vigente. O programa recalcula esta tabela sempre que os dados de registro mudam. Consultado em 2026-12-25.

<!-- review:end br-lf-20261225-selumetinib-1 -->

## Considerações de Segurança

- **Interações Medicamentosas**: foram identificadas 84 interações, com 20 listadas nos dados compilados.
  - **Maior gravidade (Major)**: aprepitanto, dexametasona, claritromicina e cobicistate.
  - **Gravidade moderada**: ácido acetilsalicílico, cimetidina, metreleptina, clotrimazol, fenilbutirato de glicerol, troglitazona, deferasirox, além de antitrombóticos/antiagregantes (abciximabe, antitrombina III, apixabana, dipiridamol, betrixabana, bivalirudina, cangrelor, caplacizumabe e cilostazol).
  - Atenção especial a inibidores/indutores de enzimas metabólicas e a combinações com antitrombóticos (risco aditivo de sangramento).

Para advertências e contraindicações, consulte a bula.

## Conclusão e Próximos Passos

**Decisão: Hold**

**Justificativa:**
- Para lentiginose generalizada familiar, a evidência é apenas a previsão do modelo (L5), sem ensaios nem literatura. Não há dados de bula.
- A indicação com evidência mais avançada, schwannoma de nervo periférico (L3), segue como questão de pesquisa: o único ensaio com selumetinibe nessa área foi encerrado com 10 participantes, sem resultados fornecidos.

<!-- review:begin br-lic-20261106-selumetinib-1 -->

> **Correção de verificação (2026-11-06)**: Texto original: “O registro brasileiro está cancelado, e não há dados de bula.” Removido: a afirmação de que os registros estariam cancelados, vencidos ou inválidos não correspondia aos dados de registro (dados abertos de medicamentos da ANVISA, em 2026-11-06). Os números atualizados de registros estão no resumo rápido e nas informações de comercialização. Fonte: [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv).

<!-- review:end br-lic-20261106-selumetinib-1 -->

**Para prosseguir, é necessário:**
- Complementar os dados do mecanismo de ação.
- Buscar evidências específicas para lentiginose generalizada familiar (relatos de caso, estudos pré-clínicos).
- Acompanhar os resultados dos estudos de fase 2 em NF2 e avaliar priorizar o schwannoma como indicação-alvo.
- Avaliar compatibilidade de via de administração e formas farmacêuticas disponíveis.

<!-- review:begin br-lic-20261106-selumetinib-2 -->

> **Correção de verificação (2026-11-06)**: Texto original: “**Para prosseguir, é necessário:** / Obter a bula da ANVISA (advertências e contraindicações) e esclarecer a situação do registro cancelado.” Removido: a afirmação de que os registros estariam cancelados, vencidos ou inválidos não correspondia aos dados de registro (dados abertos de medicamentos da ANVISA, em 2026-11-06). Os números atualizados de registros estão no resumo rápido e nas informações de comercialização. Fonte: [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv).

<!-- review:end br-lic-20261106-selumetinib-2 -->

<!-- review:begin log -->

## Registro de verificação

Abaixo está o registro de verificação desta página: afirmações conferidas com os dados oficiais de registro (dados abertos de medicamentos da ANVISA). As correções se limitam a fatos básicos; as previsões do modelo, os níveis de evidência e as conclusões não foram reescritos. A frase que dizia não haver dados sobre o mecanismo de ação foi substituída por um trecho da bula oficial ou da base de dados citada (com tradução não oficial).

| Data da verificação | Item | Ação | Fonte |
|------|------|------|------|
| 2026-11-06 | Removido: “O registro brasileiro está cancelado, e n” | Corrigido (revisado em 2026-11-24; versão anterior guardada no registro) | [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-11-06 | Removido: “Obter a bula da ANVISA (advertências e contraindicações) e esclarecer a situação do registro cancelado” | Corrigido (revisado em 2026-11-24; versão anterior guardada no registro) | [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-11-19 | Frase “não há dados sobre o mecanismo de ação” substituída por trecho da bula dos EUA | Frase sobre a falta de dados do mecanismo de ação substituída por um trecho com fonte | [DailyMed: Koselugo (selumetinib) prescribing information, AstraZeneca Pharmaceuticals LP](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=7d042c61-f28f-4ab5-ab10-d7558c0d49ff) |
| 2026-12-25 | Resumo dos fatos dos registros da ANVISA no Brasil (contagem sobre 1 registro vigente) | Seção com fontes acrescentada | [ANVISA — dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-12-25 | Ensaios registrados no Brasil: 6 (selecionados no ClinicalTrials.gov pelo país do centro de pesquisa) | Seção com fontes acrescentada | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Aviso de isenção de responsabilidade

Este conteúdo é apenas para fins de pesquisa e não constitui aconselhamento médico.
É necessária validação clínica antes de qualquer aplicação clínica.

---


---
layout: default
title: Nevirapina
parent: Apenas Predição do Modelo (L5)
nav_order: 655
evidence_level: L5
indication_count: 3
drugbank_id: DB00238
monitor_inn: "Nevirapine"
predicted_indications: ["feline acquired immunodeficiency syndrome", "simian immunodeficiency virus infection", "neurodevelopmental disorder with ataxic gait, absent speech, and decreased cortical white matter"]
last_modified_at: 2026-12-22
description: "Nevirapina: nova indicação prevista, síndrome da imunodeficiência adquirida felina (feline acquired immunodeficiency syndrome) (nível de evidência L5). No Brasil, registros na ANVISA: 12 (ativos: 2)"
---

# Nevirapina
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

## Nevirapina: síndrome da imunodeficiência adquirida felina (feline acquired immunodeficiency syndrome)
{: .text-alpha }

## Resumo em Uma Frase

Nevirapina é um antirretroviral da classe dos inibidores não nucleosídeos da transcriptase reversa (ITRNN), comercializado no Brasil.
O modelo TxGNN prevê que pode ser eficaz para **síndrome da imunodeficiência adquirida felina (feline acquired immunodeficiency syndrome)**,
atualmente com **nenhum ensaio clínico** e **1 publicação** (estudo in vitro bioquímico/estrutural) apoiando esta direção.

## Visão Geral Rápida

| Item | Conteúdo |
|------|------|
| Indicação Original | Não consta nos dados locais |
| Nova Indicação Prevista | síndrome da imunodeficiência adquirida felina (feline acquired immunodeficiency syndrome) |
| Pontuação de Previsão TxGNN | 0.9985 |
| Nível de Evidência | L5 |
| Situação no Mercado Brasileiro | Comercializado (registros ativos: 2 de 12) |
| Número de Registros | 12 (ativos: 2) |
| Decisão Recomendada | Hold |

## Por que Esta Previsão é Razoável?

Segundo as seções “Mechanism of Action” e “Microbiology” da bula aprovada pela FDA dos EUA (Prescribing Information) para Nevirapina (tradução não oficial): “A nevirapina é um medicamento antirretroviral. […] A nevirapina é um inibidor não nucleosídeo da transcriptase reversa (NNRTI) do HIV-1. A nevirapina liga-se diretamente à transcriptase reversa (RT) e bloqueia as atividades de DNA polimerase dependente de RNA e dependente de DNA ao causar uma perturbação do sítio catalítico da enzima.” Texto original em inglês: "Nevirapine is an antiretroviral drug. […] Nevirapine is a non-nucleoside reverse transcriptase inhibitor (NNRTI) of HIV-1. Nevirapine binds directly to reverse transcriptase (RT) and blocks the RNA-dependent and DNA-dependent DNA polymerase activities by causing a disruption of the enzyme's catalytic site." ([DailyMed: nevirapine prescribing information, Aurobindo Pharma Limited](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=5f6c3eed-2a5d-46ed-9a7c-59715f338a15), versão de 2026-10-08; acessado em 2026-12-21). Segundo informações conhecidas, a nevirapina é um inibidor não nucleosídeo da transcriptase reversa (ITRNN) que se liga a um bolsão alostérico da transcriptase reversa (TR) do HIV-1, bloqueando a replicação viral.

O vírus da imunodeficiência felina (FIV) é um lentivírus que também depende de uma transcriptase reversa para se replicar. Isso fornece uma justificativa mecanística plausível para a previsão do modelo, já que a doença felina é causada por um vírus da mesma família do HIV.

Há, porém, uma ressalva importante: sabe-se que os ITRNN têm atividade geralmente fraca contra a TR de lentivírus não humanos e do HIV-2, por diferenças na estrutura do bolsão de ligação. A única publicação disponível é um estudo bioquímico e estrutural *in vitro* que compara ITRNN (nevirapina, efavirenz e rilpivirina) frente às TR do FIV e do HIV. Não há evidência de eficácia in vivo ou clínica, e a pontuação elevada do TxGNN é apenas uma previsão computacional.

## Evidências de Ensaios Clínicos

Atualmente não há ensaios clínicos relacionados registrados.

## Evidências da Literatura

| PMID | Ano | Tipo | Periódico | Principais Achados |
|------|-----|------|------|---------|
| [38031646](https://pubmed.ncbi.nlm.nih.gov/38031646/) | 2023 | Estudo bioquímico/estrutural in vitro | Journal of Veterinary Science | Comparação de ITRNN (nevirapina, efavirenz e rilpivirina) frente às transcriptases reversas do FIV e do HIV, para avaliar o potencial desses fármacos no tratamento da infecção por FIV em gatos, para a qual não há tratamento eficaz estabelecido |

<!-- review:begin br-lt-20261225-nevirapina-1 -->

## Ensaios clínicos registrados no Brasil

Esta tabela lista os ensaios clínicos intervencionais registrados no ClinicalTrials.gov que indicam Nevirapina como intervenção estudada e que têm pelo menos um centro de pesquisa no Brasil. Ela não é a mesma coisa que a seção “Evidências de Ensaios Clínicos” desta página: aquela seção trata dos ensaios das indicações previstas pelo modelo, sem filtro de país, enquanto esta tabela responde se o medicamento tem ensaios registrados no Brasil. Os títulos dos ensaios e os nomes dos centros são transcritos do registro e não foram traduzidos. O registro de um ensaio não é evidência de que o medicamento funcione para aquela indicação e não altera o nível de evidência nem a recomendação desta página.

| Número de registro | Título do ensaio | Fase | Situação | Participantes | Centro de pesquisa no Brasil | Período |
|------|------|------|------|------|------|------|
| [NCT00523458](https://clinicaltrials.gov/study/NCT00523458) | A Study to Determine the Best Dose of Antivirals in Patients With Both TB and HIV | Phase 4 | Terminated | 5 | Hospital Universitario Prof. Edgard Santos/Universidade Federal da Bahia | 2007-07 – 2008-03 |
| [NCT00074581](https://clinicaltrials.gov/study/NCT00074581) | Preventing Sexual Transmission of HIV With Anti-HIV Drugs | Phase 3 | Completed | 3526 | Hospital Geral de Nova Iguaçu CRS (HGNI CRS) · Hospital Nossa Senhora da Conceicao CRS · HSE-Hospital dos Servidores do Estado CRS e mais 1 | 2005-02 – 2015-05 |
| [NCT00099359](https://clinicaltrials.gov/study/NCT00099359) | Trial of Three Neonatal Antiretroviral Regimens for Prevention of Intrapartum HIV Transmission | Phase 3 | Completed | 1735 | Federal University of Minas Gerais (UFMG) · Universidade de Sao Paulo (USP) , MD · Hospital Fêmina S.A. Unidade Perinatal de Transmissão Vertical e mais 5 | 2004-02 – 2011-02 |
| [NCT00017719](https://clinicaltrials.gov/study/NCT00017719) | Combination Treatment With and Without Protease Inhibitors for Women Who Begin Therapy for HIV Infection During Pregnancy | Phase 3 | Completed | 440 | SOM Federal University Minas Gerais Brazil NICHD CRS · Hosp. dos Servidores Rio de Janeiro NICHD CRS · Hosp. dos Servidores do Estado CRS | 2002-05 – 2006-03 |
| [NCT00004581](https://clinicaltrials.gov/study/NCT00004581) | A Study to Compare Two Anti-HIV Drug Combinations in HIV-Infected Patients Who Have Previously Received Anti-HIV Treatment | Phase 3 | Completed | 300 | Hosp Evandro Chagas Fioernz · Castelo · Fundacao Zerbini Casa Da Aids e mais 2 | – |
| [NCT02140255](https://clinicaltrials.gov/study/NCT02140255) | Very Early Intensive Treatment of Infants Living With HIV to Achieve HIV Remission | Phase 1/2 | Recruiting | 1120 | Hospital Nossa Senhora da Conceicao NICHD CRS · 5073, School of Medicine Federal University Minas Gerais Clinical Research Site · 5072, Hospital Federal dos Servidores do Estado Clinical Research Site e mais 3 | 2015-01-23 – 2031-12-31 |

Fonte: ClinicalTrials.gov (filtro AREA[LocationCountry]Brazil AND AREA[StudyType]INTERVENTIONAL); 6 registros encontrados, 6 exibidos, em ordem de fase e número de participantes. Consultado em 2026-12-25.

<!-- review:end br-lt-20261225-nevirapina-1 -->

## Informações de Comercialização no Brasil

<!-- licenses:begin -->

| Registro | Produto | Empresa detentora | Situação |
|------|------|------|------|
| 110630063 | FARMANGUINHOS - NEVIRAPINA | FUNDAÇÃO OSWALDO CRUZ | Ativo |
| 112090113 | NEVIRAX | FUNDAÇÃO EZEQUIEL DIAS - FUNED | Ativo |
| 100430027 | NEVIRAPINA (PORT Nº 344/98 - LISTA C4) | EUROFARMA LABORATORIOS S.A. | Cancelado |
| 100430720 | IMUNIN | EUROFARMA LABORATORIOS S.A. | Cancelado |
| 102980319 | NEVIRAL | CRISTÁLIA PRODUTOS QUÍMICOS FARMACÊUTICOS LTDA. | Cancelado |
| 103670106 | VIRAMUNE | BOEHRINGER INGELHEIM DO BRASIL QUÍMICA E FARMACÊUT | Cancelado |
| 108840367 | IQUEGO - NEVIRAPINA | INDÚSTRIA QUÍMICA DO ESTADO DE GOIÁS S/A - IQUEGO | Cancelado |
| 110500036 | LIFAL - NEVIRAPINA | LAB INDL FTCO ALAGOAS SA - LIFAL | Cancelado |
| 123520078 | NEVIRAPINA | RANBAXY FARMACÊUTICA LTDA | Cancelado |
| 131960006 | NEVIMUNE | MEDAPI FARMACÊUTICA E IMPORTADORA LTDA | Cancelado |
| 137640082 | IMUNOVIR | ASPEN PHARMA INDÚSTRIA FARMACÊUTICA LTDA | Cancelado |
| 151670001 | NEVIRAPINA (PORT. 344/98 L- C4) | AUROBINDO PHARMA INDÚSTRIA FARMACÊUTICA LIMITADA | Cancelado |

<!-- licenses:end -->

Dos 12 registros localizados, 2 estão válidos (medicamentos de ingrediente único); os demais estão cancelados.

<!-- review:begin br-lf-20261225-nevirapina-1 -->

## Resumo dos fatos dos registros no Brasil

Esta tabela é gerada pelo programa a partir dos dados abertos de medicamentos da ANVISA usados neste relatório. Os dados de Nevirapina têm 12 registros: 2 vigente(s) e 10 cancelado(s). Os números da tabela contam apenas os registros vigentes, e o texto da coluna de itens é transcrito da ANVISA, sem tradução.

| Categoria | Item (como consta na ANVISA) | Registros vigentes |
|------|------|------|
| Classe terapêutica | ANTIVIROTICOS | 1 |
| Classe terapêutica | ANTIVIROTICOS (INIBE REPLICACAO VIROTICA) | 1 |
| Categoria regulatória | Similar | 2 |
| Composição | Monofármaco | 2 |
| Empresa detentora | 33781055000135 - FUNDAÇÃO OSWALDO CRUZ | 1 |
| Empresa detentora | 17503475000101 - FUNDAÇÃO EZEQUIEL DIAS - FUNED | 1 |

Fonte: dados abertos de medicamentos da ANVISA, conforme os dados usados neste relatório; contagem sobre 2 registros vigentes. O programa recalcula esta tabela sempre que os dados de registro mudam. Consultado em 2026-12-25.

<!-- review:end br-lf-20261225-nevirapina-1 -->

## Considerações de Segurança

Consulte a bula para informações de segurança.

## Conclusão e Próximos Passos

**Decisão: Hold**

**Justificativa:**
A única evidência é um estudo in vitro sobre a enzima do FIV, sem ensaios clínicos nem dados in vivo, e há indícios de que os ITRNN têm atividade limitada contra TR de lentivírus não humanos. A pontuação elevada do TxGNN é uma previsão computacional que ainda não foi confirmada experimentalmente.

**Para prosseguir, é necessário:**
- Dados detalhados do mecanismo de ação (MOA)
- Resultados completos do estudo in vitro (potência frente à TR do FIV, comparada à da TR do HIV-1)
- Estudos de atividade antiviral em cultura celular e, depois, estudos em gatos infectados (eficácia, dose e segurança em medicina veterinária)
- Obtenção e análise da bula da ANVISA para advertências e contraindicações

<!-- review:begin log -->

## Registro de verificação

Abaixo está o registro de verificação desta página: afirmações conferidas com os dados oficiais de registro (dados abertos de medicamentos da ANVISA). As correções se limitam a fatos básicos; as previsões do modelo, os níveis de evidência e as conclusões não foram reescritos. A frase que dizia não haver dados sobre o mecanismo de ação foi substituída por um trecho da bula oficial ou da base de dados citada (com tradução não oficial).

| Data da verificação | Item | Ação | Fonte |
|------|------|------|------|
| 2026-12-21 | Frase “não há dados sobre o mecanismo de ação” substituída por trecho da bula dos EUA | Frase sobre a falta de dados do mecanismo de ação substituída por um trecho com fonte | [DailyMed: nevirapine prescribing information, Aurobindo Pharma Limited](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=5f6c3eed-2a5d-46ed-9a7c-59715f338a15) |
| 2026-12-25 | Resumo dos fatos dos registros da ANVISA no Brasil (contagem sobre 2 registros vigentes) | Seção com fontes acrescentada | [ANVISA — dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-12-25 | Ensaios registrados no Brasil: 6 (selecionados no ClinicalTrials.gov pelo país do centro de pesquisa) | Seção com fontes acrescentada | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Aviso de isenção de responsabilidade

Este conteúdo é apenas para fins de pesquisa e não constitui aconselhamento médico.
É necessária validação clínica antes de qualquer aplicação clínica.

---


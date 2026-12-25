---
layout: default
title: Lamivudina
parent: Apenas Predição do Modelo (L5)
nav_order: 535
evidence_level: L5
indication_count: 5
drugbank_id: DB00709
monitor_inn: "Lamivudine"
predicted_indications: ["feline acquired immunodeficiency syndrome", "simian immunodeficiency virus infection", "neurodevelopmental disorder with ataxic gait, absent speech, and decreased cortical white matter", "obsolete familial combined hyperlipidemia", "chronic hepatitis C virus infection"]
last_modified_at: 2026-12-22
description: "Lamivudina: nova indicação prevista, Síndrome da imunodeficiência adquirida felina (feline acquired immunodeficiency syndrome) (nível de evidência L5). No Brasil, registros na ANVISA: 48 (ativos: 19)"
---

# Lamivudina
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

## Lamivudina: Síndrome da imunodeficiência adquirida felina (feline acquired immunodeficiency syndrome)
{: .text-alpha }

## Resumo em Uma Frase

Lamivudina é um inibidor nucleosídico da transcriptase reversa (INTR), usado em medicamentos antivirais registrados no Brasil.
O modelo TxGNN prevê que pode ser eficaz para a **síndrome da imunodeficiência adquirida felina (feline acquired immunodeficiency syndrome)**, atualmente com **0 ensaios clínicos** e **3 publicações** (estudos veterinários e pré-clínicos) apoiando esta direção.

## Visão Geral Rápida

| Item | Conteúdo |
|------|------|
| Indicação Original | Não consta nos dados locais |
| Nova Indicação Prevista | Síndrome da imunodeficiência adquirida felina (feline acquired immunodeficiency syndrome) |
| Pontuação de Previsão TxGNN | 0.9993 |
| Nível de Evidência | L5 |
| Situação no Mercado Brasileiro | Comercializado (registros ativos: 19 de 48) |
| Número de Registros | 48 (ativos: 19) |
| Decisão Recomendada | Hold |

## Por que Esta Previsão é Razoável?

Segundo as seções “Mechanism of Action” e “Microbiology” da bula aprovada pela FDA dos EUA (Prescribing Information) para Lamivudina (tradução não oficial): “A lamivudina é um agente antirretroviral. […] A lamivudina é um análogo de nucleosídeo sintético. Intracelularmente, a lamivudina é fosforilada em seu metabólito ativo 5′-trifosfato, o trifosfato de lamivudina (3TC-TP). O principal modo de ação do 3TC-TP é a inibição da transcriptase reversa (RT) do HIV-1 por meio da terminação da cadeia de DNA após a incorporação do análogo de nucleotídeo.” Texto original em inglês: "Lamivudine is an antiretroviral agent. […] Lamivudine is a synthetic nucleoside analogue. Intracellularly, lamivudine is phosphorylated to its active 5′-triphosphate metabolite, lamivudine triphosphate (3TC-TP). The principal mode of action of 3TC-TP is inhibition of HIV-1 reverse transcriptase (RT) via DNA chain termination after incorporation of the nucleotide analogue." ([DailyMed: Epivir (lamivudine) prescribing information, ViiV Healthcare Company](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=89226149-47fa-4f7d-bb1f-1aa7034486b8), versão de 2024-08-15; acessado em 2026-12-21). Segundo informações conhecidas, a lamivudina é um análogo nucleosídico que, após ser fosforilado à forma trifosfato ativa, termina a elongação do DNA viral ao ser incorporado pela transcriptase reversa.

O vírus da imunodeficiência felina (FIV) é um lentivírus que se replica por transcriptase reversa, de modo semelhante ao HIV. Por isso, existe uma base mecanística plausível: diversos antirretrovirais ativos contra o HIV também atuam contra o FIV, e o gato é usado como modelo animal da infecção pelo HIV.

Ressalva importante: a evidência disponível vem de estudos veterinários de combinações de antirretrovirais, em geral incluindo outros INTR (zidovudina, abacavir). A contribuição isolada da lamivudina não foi separada. Além disso, um dos estudos (2002) é um trabalho *in vitro* sobre replicação do FIV, e não um ensaio clínico em gatos.

## Evidências de Ensaios Clínicos

Atualmente não há ensaios clínicos relacionados registrados.

## Evidências da Literatura

| PMID | Ano | Tipo | Periódico | Principais Achados |
|------|-----|------|------|---------|
| [22816032](https://pubmed.ncbi.nlm.nih.gov/22816032/) | 2012 | Coorte | Viruses | Comparou zidovudina isolada, zidovudina + interferon-α humano recombinante, zidovudina + lamivudina e zidovudina + ácido valproico em gatos naturalmente infectados pelo FIV na fase assintomática tardia, com acompanhamento de 1 ano (clínica, carga viral, relação CD4+/CD8+) |
| [25855689](https://pubmed.ncbi.nlm.nih.gov/25855689/) | 2016 | Coorte | Journal of Feline Medicine and Surgery | Acompanhamento de longo prazo (5 a 6 anos) de gatos infectados pelo FIV tratados com terapia antirretroviral iniciada com zidovudina |
| [11684314](https://pubmed.ncbi.nlm.nih.gov/11684314/) | 2002 | Estudo pré-clínico (combinação antirretroviral) | Antiviral Research | Efeito combinado de zidovudina, lamivudina e abacavir na supressão da replicação *in vitro* do FIV |

<!-- review:begin br-lt-20261225-lamivudina-1 -->

## Ensaios clínicos registrados no Brasil

Esta tabela lista os ensaios clínicos intervencionais registrados no ClinicalTrials.gov que indicam Lamivudina como intervenção estudada e que têm pelo menos um centro de pesquisa no Brasil. Ela não é a mesma coisa que a seção “Evidências de Ensaios Clínicos” desta página: aquela seção trata dos ensaios das indicações previstas pelo modelo, sem filtro de país, enquanto esta tabela responde se o medicamento tem ensaios registrados no Brasil. Os títulos dos ensaios e os nomes dos centros são transcritos do registro e não foram traduzidos. O registro de um ensaio não é evidência de que o medicamento funcione para aquela indicação e não altera o nível de evidência nem a recomendação desta página.

| Número de registro | Título do ensaio | Fase | Situação | Participantes | Centro de pesquisa no Brasil | Período |
|------|------|------|------|------|------|------|
| [NCT00084136](https://clinicaltrials.gov/study/NCT00084136) | Prospective Evaluation of Anti-retroviral Combinations for Treatment Naive, HIV Infected Persons in Resource-limited Settings | Phase 4 | Completed | 1571 | Instituto de Pesquisa Clinica Evandro Chagas (IPEC) CRS · Hospital Nossa Senhora da Conceicao | 2005-05 – 2010-05 |
| [NCT01618305](https://clinicaltrials.gov/study/NCT01618305) | Evaluating the Response to Two Antiretroviral Medication Regimens in HIV-Infected Pregnant Women, Who Begin Antiretroviral Therapy Between 20 and 36 W… | Phase 4 | Completed | 408 | SOM Federal University Minas Gerais Brazil NICHD CRS · Univ. Caxias do Sul Brazil NICHD CRS · Hospital Nossa Senhora da Conceicao NICHD CRS e mais 4 | 2013-09-05 – 2018-12-11 |
| [NCT04880395](https://clinicaltrials.gov/study/NCT04880395) | Dolutegravir-Lamivudine for naïve HIV-Infected Patients With ≤200 CD4/mm3 | Phase 4 | Completed | 265 | Fundação Bahiana de Infectologia · HUOC - Hospital Universitário Oswal do Cruz - Universidade de Pernambuco · Hospital Geral de Nova Iguaçu e mais 3 | 2021-05-17 – 2024-05-07 |
| [NCT07616739](https://clinicaltrials.gov/study/NCT07616739) | Dolutegravir/Lamivudine in Treatment-Naïve Pregnant Women | Phase 4 | Recruiting | 210 | Fundação Bahiana de Infectologia · Complexo do Hospital de Clínicas da UFPR/Ebserh · Hospital Geral de Nova Iguaçu e mais 2 | 2026-09-10 – 2028-10-15 |
| [NCT01338025](https://clinicaltrials.gov/study/NCT01338025) | Evaluation of 3TC or FTC Mono-therapy Compared to Continuing HAART as a Bridging Strategy | Phase 4 | Terminated | 33 | Hospital Geral De Nova Igaucu Brazil NICHD CRS (5097) · Insituto de Infectologia Emilio Ribas NICHD CRS (5075) · Univ of Sao Paulo Brazil NICHD CRS (5074) | 2011-03 – 2013-05 |
| [NCT00074581](https://clinicaltrials.gov/study/NCT00074581) | Preventing Sexual Transmission of HIV With Anti-HIV Drugs | Phase 3 | Completed | 3526 | Hospital Geral de Nova Iguaçu CRS (HGNI CRS) · Hospital Nossa Senhora da Conceicao CRS · HSE-Hospital dos Servidores do Estado CRS e mais 1 | 2005-02 – 2015-05 |
| [NCT00099359](https://clinicaltrials.gov/study/NCT00099359) | Trial of Three Neonatal Antiretroviral Regimens for Prevention of Intrapartum HIV Transmission | Phase 3 | Completed | 1735 | Federal University of Minas Gerais (UFMG) · Universidade de Sao Paulo (USP) , MD · Hospital Fêmina S.A. Unidade Perinatal de Transmissão Vertical e mais 5 | 2004-02 – 2011-02 |
| [NCT00098293](https://clinicaltrials.gov/study/NCT00098293) | Trial of Maraviroc (UK-427,857) in Combination With Zidovudine/Lamivudine Versus Efavirenz in Combination With Zidovudine/Lamivudine | Phase 3 | Completed | 916 | Pfizer Investigational Site | 2004-11 – 2012-12 |
| [NCT00116298](https://clinicaltrials.gov/study/NCT00116298) | Rollover Study for Zerit (Stavudine) ER Studies (-096, -099) | Phase 3 | Completed | 900 | Local Institution | 2001-01 – 2005-01 |
| [NCT00005918](https://clinicaltrials.gov/study/NCT00005918) | Effectiveness and Safety of Two Forms of Stavudine in HIV-Infected Patients | Phase 3 | Completed | 730 | Federal University of Minas, Dept. of Pediatrics · Universidade Estadual de Botucatu · Ricardo Leite Hayden e mais 2 | 2000-06 – 2002-04 |
| [NCT00004583](https://clinicaltrials.gov/study/NCT00004583) | A Phase III Study Comparing Two Different Anti-HIV Drug Combinations in HIV-Positive Patients Without Previous Anti-HIV Drug Therapy | Phase 3 | Completed | 660 | Hosp Evandro Chagas Fioernz · Castelo · Fundacao Zerbini Casa Da Aids e mais 2 | 1999-03 |
| [NCT00410202](https://clinicaltrials.gov/study/NCT00410202) | Entecavir Plus Adefovir Combination Therapy Versus Entecavir Monotherapy vs Therapy With Adefovir Plus Lamivudine for Chronic Hepatitis B Infected Sub… | Phase 3 | Completed | 629 | Local Institution | 2008-03 – 2012-07 |

Fonte: ClinicalTrials.gov (filtro AREA[LocationCountry]Brazil AND AREA[StudyType]INTERVENTIONAL); 22 registros encontrados, 12 exibidos, em ordem de fase e número de participantes. Consultado em 2026-12-25.

<!-- review:end br-lt-20261225-lamivudina-1 -->

## Informações de Comercialização no Brasil

Há registros válidos para lamivudina isolada (por exemplo, EPIVIR, LAMI, IQUEGO-LAMIVUDINA, FURP-LAMIVUDINA e FARMANGUINHOS-LAMIVUDINA) e para associações em doses fixas. Os registros de associações não descrevem a situação regulatória da lamivudina isolada. O texto de indicação aprovada não consta dos dados locais.

<!-- licenses:begin -->

| Registro | Produto | Empresa detentora | Situação |
|------|------|------|------|
| 101070236 | EPIVIR | GLAXOSMITHKLINE BRASIL LTDA | Ativo |
| 101070326 | TRIUMEQ | GLAXOSMITHKLINE BRASIL LTDA | Ativo |
| 101070353 | DOVATO | GLAXOSMITHKLINE BRASIL LTDA | Ativo |
| 101830155 | LAFEPE FUMARATO DE TENOFOVIR DESOPROXILA + LAMIVUDINA | LABORATORIO FARMACEUTICO DO ESTADO DE PERNAMBUCO G | Ativo |
| 101830157 | LAMIVUDINA + DOLUTEGRAVIR SÓDICO | LABORATORIO FARMACEUTICO DO ESTADO DE PERNAMBUCO G | Ativo |
| 102980245 | LAMI | CRISTÁLIA PRODUTOS QUÍMICOS FARMACÊUTICOS LTDA. | Ativo |
| 102980517 | DUPLA | CRISTÁLIA PRODUTOS QUÍMICOS FARMACÊUTICOS LTDA. | Ativo |
| 108840357 | IQUEGO-LAMIVUDINA | INDÚSTRIA QUÍMICA DO ESTADO DE GOIÁS S/A - IQUEGO | Ativo |
| 110390146 | FURP-LAMIVUDINA + ZIDOVUDINA | FUNDAÇÃO PARA O REMÉDIO POPULAR - FURP | Ativo |
| 110390147 | FURP-LAMIVUDINA | FUNDAÇÃO PARA O REMÉDIO POPULAR - FURP | Ativo |
| 110390233 | FUMARATO DE TENOFOVIR DESOPROXILA + LAMIVUDINA | FUNDAÇÃO PARA O REMÉDIO POPULAR - FURP | Ativo |
| 110630056 | FARMANGUINHOS -LAMIVUDINA | FUNDAÇÃO OSWALDO CRUZ | Ativo |
| 110630057 | FAR-MANGUINHOS-LAMIVUDINA+ZIDOVUDINA | FUNDAÇÃO OSWALDO CRUZ | Ativo |
| 110630135 | FUMARATO DE TENOFOVIR DESOPROXILA+LAMIVUDINA | FUNDAÇÃO OSWALDO CRUZ | Ativo |
| 110630161 | LAMIVUDINA + DOLUTEGRAVIR SÓDICO | FUNDAÇÃO OSWALDO CRUZ | Ativo |
| 115240002 | DUPLIVIR | BLANVER FARMOQUIMICA E FARMACEUTICA S.A. | Ativo |
| 115240025 | LAMIVUDINA + DOLUTEGRAVIR SÓDICO | BLANVER FARMOQUIMICA E FARMACEUTICA S.A. | Ativo |
| 115240026 | TRIPLIVIR | BLANVER FARMOQUIMICA E FARMACEUTICA S.A. | Ativo |
| 124610002 | LAFEPE -ZIDOVUDINA + LAMIVUDINA | LABORATORIO FARMACEUTICO DO ESTADO DE PERNAMBUCO G | Ativo |
| 100250090 | EPIVIR | GLAXO WELLCOME S/A | Cancelado |
| 100250092 | BIOVIR | GLAXO WELLCOME S/A | Cancelado |
| 100250104 | ZEFFIX | GLAXO WELLCOME S/A | Cancelado |
| 100250112 | TRIOVIR | GLAXO WELLCOME S/A | Cancelado |
| 100430025 | LAMIVUDINA (PORTARIA 344/98 LISTA C4) | EUROFARMA LABORATORIOS S.A. | Cancelado |
| 100430638 | LAMIDEN | EUROFARMA LABORATORIOS S.A. | Cancelado |
| 100430657 | ZIDOLAM | EUROFARMA LABORATORIOS S.A. | Cancelado |
| 101070177 | TRIOVIR | GLAXOSMITHKLINE BRASIL LTDA | Cancelado |
| 101070214 | BIOVIR | GLAXOSMITHKLINE BRASIL LTDA | Cancelado |
| 101070255 | ZEFFIX | GLAXOSMITHKLINE BRASIL LTDA | Cancelado |
| 101070261 | KIVEXA | GLAXOSMITHKLINE BRASIL LTDA | Cancelado |

A tabela mostra até 30 registros (os ativos primeiro), de 48 registros nos dados. A lista completa está na consulta de medicamentos da ANVISA (https://consultas.anvisa.gov.br/#/medicamentos/).

<!-- licenses:end -->

Foram listados apenas os registros válidos de lamivudina isolada.

<!-- review:begin br-lf-20261225-lamivudina-1 -->

## Resumo dos fatos dos registros no Brasil

Esta tabela é gerada pelo programa a partir dos dados abertos de medicamentos da ANVISA usados neste relatório. Os dados de Lamivudina têm 48 registros: 19 vigente(s) e 29 cancelado(s). Os números da tabela contam apenas os registros vigentes, e o texto da coluna de itens é transcrito da ANVISA, sem tradução.

| Categoria | Item (como consta na ANVISA) | Registros vigentes |
|------|------|------|
| Classe terapêutica | ANTIRETROVIRAL | 9 |
| Classe terapêutica | ANTIVIROTICOS (INIBE REPLICACAO VIROTICA) | 4 |
| Classe terapêutica | ANTIVIROTICOS | 4 |
| Classe terapêutica | ASSOCIAÇÕES DE ANTIVIRÓTICOS PARA O TRATAMENTO DE INFECÇÕES POR HIV | 1 |
| Categoria regulatória | Novo | 7 |
| Categoria regulatória | Similar | 7 |
| Categoria regulatória | Genérico | 5 |
| Composição | Associação | 14 |
| Composição | Monofármaco | 5 |
| Empresa detentora | 33781055000135 - FUNDAÇÃO OSWALDO CRUZ | 4 |
| Empresa detentora | 33247743000110 - GLAXOSMITHKLINE BRASIL LTDA | 3 |
| Empresa detentora | 10877926000113 - LABORATORIO FARMACEUTICO DO ESTADO DE PERNAMBUCO GOVERNADOR MIG | 3 |
| Empresa detentora | 43640754000119 - FUNDAÇÃO PARA O REMÉDIO POPULAR - FURP | 3 |
| Empresa detentora | 53359824000119 - BLANVER FARMOQUIMICA E FARMACEUTICA S.A. | 3 |
| Empresa detentora | mais 2 itens | 3 |

Fonte: dados abertos de medicamentos da ANVISA, conforme os dados usados neste relatório; contagem sobre 19 registros vigentes. O programa recalcula esta tabela sempre que os dados de registro mudam. Consultado em 2026-12-25.

<!-- review:end br-lf-20261225-lamivudina-1 -->

## Considerações de Segurança

Consulte a bula para informações de segurança.

## Conclusão e Próximos Passos

**Decisão: Hold**

**Justificativa:**
- A previsão tem pontuação alta (0,9993) e base mecanística plausível, mas as evidências se limitam a estudos veterinários e pré-clínicos em que a lamivudina aparece em combinação com outros antirretrovirais. Não há ensaios clínicos registrados. Trata-se de uma indicação veterinária, fora do escopo da regulação de medicamentos de uso humano da ANVISA.

**Para prosseguir, é necessário:**
- Estudos que isolem a contribuição da lamivudina no FIV, com desfechos clínicos e virológicos em gatos.
- Dados de segurança e farmacocinética em felinos.
- Dados de mecanismo de ação detalhados e as advertências e contraindicações da bula aprovada pela ANVISA.
- Avaliação do enquadramento regulatório para uso veterinário.

<!-- review:begin log -->

## Registro de verificação

Abaixo está o registro de verificação desta página: afirmações conferidas com os dados oficiais de registro (dados abertos de medicamentos da ANVISA). As correções se limitam a fatos básicos; as previsões do modelo, os níveis de evidência e as conclusões não foram reescritos. A frase que dizia não haver dados sobre o mecanismo de ação foi substituída por um trecho da bula oficial ou da base de dados citada (com tradução não oficial).

| Data da verificação | Item | Ação | Fonte |
|------|------|------|------|
| 2026-12-21 | Frase “não há dados sobre o mecanismo de ação” substituída por trecho da bula dos EUA | Frase sobre a falta de dados do mecanismo de ação substituída por um trecho com fonte | [DailyMed: Epivir (lamivudine) prescribing information, ViiV Healthcare Company](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=89226149-47fa-4f7d-bb1f-1aa7034486b8) |
| 2026-12-25 | Resumo dos fatos dos registros da ANVISA no Brasil (contagem sobre 19 registros vigentes) | Seção com fontes acrescentada | [ANVISA — dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-12-25 | Ensaios registrados no Brasil: 12 (selecionados no ClinicalTrials.gov pelo país do centro de pesquisa) | Seção com fontes acrescentada | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Aviso de isenção de responsabilidade

Este conteúdo é apenas para fins de pesquisa e não constitui aconselhamento médico.
É necessária validação clínica antes de qualquer aplicação clínica.

---


---
layout: default
title: Quetiapine
parent: Apenas Predição do Modelo (L5)
nav_order: 557
evidence_level: L5
indication_count: 10
last_modified_at: 2026-11-24
description: "Quetiapine: nova indicação prevista, Retinopatia distrófica com ou sem anomalias extraoculares (retinal dy… (nível de evidência L5). Indicação original: Antipsicóticos"
monitor_inn: "quetiapine"
predicted_indications: ["retinal dystrophy with or without extraocular anomalies", "congenital disorder of glycosylation with defective fucosylation", "hydranencephaly (disease)", "distal 17p13.3 microdeletion syndrome", "polymicrogyria, perisylvian, with cerebellar hypoplasia and arthrogryposis", "myopia X-linked", "Charcot-Marie-Tooth disease, demyelinating, type 1G", "trichotillomania", "syndromic myopia", "myopia 26, X-linked, female-limited"]
---

# Quetiapine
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

## Quetiapina: De antipsicótico a distrofia retiniana com ou sem anomalias extraoculares
{: .text-alpha }

## Resumo em Uma Frase

Quetiapina é um antipsicótico atípico, classificado na ANVISA como "Antipsicóticos".
O modelo TxGNN prevê que pode ser eficaz para **Retinopatia distrófica com ou sem anomalias extraoculares (retinal dystrophy with or without extraocular anomalies)**, a previsão de maior pontuação, mas **sem nenhum ensaio clínico e sem nenhuma publicação** que a apoie. A previsão com a melhor base na literatura é **tricotilomania**, com **6 publicações** (apenas relatos de caso e revisões).

## Visão Geral Rápida

| Item | Conteúdo |
|------|------|
| Indicação Original | Antipsicóticos |
| Nova Indicação Prevista (maior pontuação) | Retinopatia distrófica com ou sem anomalias extraoculares (retinal dystrophy with or without extraocular anomalies) |
| Pontuação de Previsão TxGNN | 0,9957 |
| Nível de Evidência | L5 |
| Situação no Mercado Brasileiro | Comercializado (registros ativos: 40 de 73) |
| Número de Registros | 73 (ativos: 40) |
| Decisão Recomendada | Hold |

> **Observação:** entre as 10 previsões analisadas, a única com literatura é a tricotilomania (pontuação TxGNN de 0,9938, nível L4, classificada como "questão de pesquisa"). Ela é detalhada nas seções abaixo como candidata mais promissora. As demais previsões (todas L5, sem ensaios nem publicações) são: defeito congênito de glicosilação com fucosilação defeituosa, hidranencefalia, síndrome de microdeleção distal 17p13.3, polimicrogiria perisylviana com hipoplasia cerebelar e artrogripose, miopia ligada ao X, doença de Charcot-Marie-Tooth desmielinizante tipo 1G, miopia sindrômica e miopia 26 ligada ao X limitada ao sexo feminino.

## Por que Esta Previsão é Razoável?

Segundo a seção “Mechanism of Action” da bula aprovada pela FDA dos EUA (Prescribing Information) para Quetiapine (tradução não oficial): “O mecanismo de ação da quetiapina nas indicações listadas não é claro. No entanto, a eficácia da quetiapina nessas indicações pode ser mediada por uma combinação de antagonismo dos receptores de dopamina tipo 2 (D 2 ) e de serotonina tipo 2A (5HT 2A ).” Texto original em inglês: "The mechanism of action of quetiapine in the listed indications is unclear. However, the efficacy of quetiapine in these indications could be mediated through a combination of dopamine type 2 (D 2 ) and serotonin type 2A (5HT 2A ) antagonism." ([DailyMed: Quetiapine Extended Release (quetiapine) prescribing information, REMEDYREPACK INC.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=6953175c-78ec-442c-b91d-97dfb57db933), versão de 2026-10-08; acessado em 2026-11-19). Segundo informações conhecidas, a quetiapina é antagonista de receptores de serotonina 5-HT2A e de dopamina D2, e sua eficácia como antipsicótico é estabelecida.

Para a previsão de maior pontuação (distrofia retiniana), **não há vínculo mecanístico plausível**: a pontuação alta reflete apenas semelhança na rede de conhecimento do modelo, sem relação conhecida entre a farmacologia da quetiapina e as causas genéticas da degeneração retiniana hereditária. O mesmo vale para as outras previsões de doenças genéticas ou malformações congênitas, nas quais um fármaco que atua em receptores não deveria modificar a causa da doença.

A tricotilomania é diferente: é um transtorno de comportamento repetitivo focado no corpo, do espectro obsessivo-compulsivo. O antagonismo D2/5-HT2A é a base do uso de antipsicóticos atípicos como potencialização em condições desse espectro. O vínculo é plausível, porém indireto, e baseia-se apenas em relatos de caso e revisões, sem estudos controlados.

## Evidências de Ensaios Clínicos

Atualmente não há ensaios clínicos relacionados registrados.

## Evidências da Literatura

Literatura referente à tricotilomania (única previsão com publicações):

| PMID | Ano | Tipo | Periódico | Principais Achados |
|------|-----|------|------|---------|
| [12405081](https://pubmed.ncbi.nlm.nih.gov/12405081/) | 2002 | Revisão / Relato de caso | Psychiatry | Visão geral da tricotilomania e relato de resposta favorável ao tratamento com quetiapina em uma veterana de 33 anos |
| [19142421](https://pubmed.ncbi.nlm.nih.gov/19142421/) | 2008 | Relato / Série de casos | Rev Bras Psiquiatr | Quetiapina para o tratamento da tricotilomania (sem resumo disponível) |
| [38797877](https://pubmed.ncbi.nlm.nih.gov/38797877/) | 2025 | Revisão | Int J Dermatol | Discussão sobre tratamentos farmacológicos da tricotilomania, ausência de diretrizes e de estratégia comum |
| [20833945](https://pubmed.ncbi.nlm.nih.gov/20833945/) | 2010 | Relato de caso / Revisão | Psychosomatics | Tratamento de síndrome de Rapunzel recorrente e tricotilomania |
| [11212595](https://pubmed.ncbi.nlm.nih.gov/11212595/) | 2001 | Relato de caso / Revisão | J Psychiatry Neurosci | Quetiapina **agravou** sintomas obsessivo-compulsivos em um paciente com TOC e tricotilomania; revisão de sintomas obsessivo-compulsivos induzidos por antipsicóticos atípicos |
| [27840761](https://pubmed.ncbi.nlm.nih.gov/27840761/) | 2016 | Relato de caso | Case Rep Psychiatry | Tricotilomania como manifestação de demência (relevância indireta para a quetiapina) |

Os resultados são heterogêneos: há relatos favoráveis, mas também um relato de piora de sintomas obsessivo-compulsivos com quetiapina.

<!-- review:begin br-lt-20261225-quetiapine-1 -->

## Ensaios clínicos registrados no Brasil

Esta tabela lista os ensaios clínicos intervencionais registrados no ClinicalTrials.gov que indicam Quetiapine como intervenção estudada e que têm pelo menos um centro de pesquisa no Brasil. Ela não é a mesma coisa que a seção “Evidências de Ensaios Clínicos” desta página: aquela seção trata dos ensaios das indicações previstas pelo modelo, sem filtro de país, enquanto esta tabela responde se o medicamento tem ensaios registrados no Brasil. Os títulos dos ensaios e os nomes dos centros são transcritos do registro e não foram traduzidos. O registro de um ensaio não é evidência de que o medicamento funcione para aquela indicação e não altera o nível de evidência nem a recomendação desta página.

| Número de registro | Título do ensaio | Fase | Situação | Participantes | Centro de pesquisa no Brasil | Período |
|------|------|------|------|------|------|------|
| [NCT00466609](https://clinicaltrials.gov/study/NCT00466609) | Using Drug Augmentation to Treat Obsessive Compulsive Disorder Patients Who Did Not Respond to Previous Treatment | Phase 4 | Completed | 54 | Institute of Psychiatry | 2007-05 – 2010-04 |
| [NCT02562287](https://clinicaltrials.gov/study/NCT02562287) | Clozapine Versus Other Atypical Antipsychotics for Bipolar Disorder | Phase 4 | Unknown | 54 | Hospital de Clínicas de Porto Alegre | 2015-10 – 2020-12 |
| [NCT00564564](https://clinicaltrials.gov/study/NCT00564564) | Quetiapine Augmentation Versus Clomipramine Augmentation of SSRI for Obsessive-compulsive Disorder Patients | Phase 4 | Completed | 21 | Institute of Psychiatry, Clinics Hospital, University of São Paulo Medical School | 2006-01 – 2007-12 |
| [NCT00600756](https://clinicaltrials.gov/study/NCT00600756) | Comparison of the Subjective Well-being and Tolerability of Quetiapine XR to Risperidone | Phase 3 | Completed | 798 | Research Site | 2008-01 – 2009-10 |
| [NCT04338321](https://clinicaltrials.gov/study/NCT04338321) | A Long-term Comparison of Esketamine Nasal Spray Versus Quetiapine Extended Release, Both in Combination With a Selective Serotonin Reuptake Inhibitor… | Phase 3 | Completed | 676 | CPN - Centro de Pesquisa em Neurociências Ltda · Trial Tech Tecnologia em Pesquisas com Medicamentos · Ruschel Medicina e Pesquisa Clínica Ltda e mais 2 | 2020-08-21 – 2022-07-15 |
| [NCT00883493](https://clinicaltrials.gov/study/NCT00883493) | Efficacy and Safety of Quetiapine Versus Quetiapine Plus Lithium in Bipolar Depression | Phase 3 | Completed | 421 | Research Site | 2009-04 – 2011-03 |
| [NCT02431702](https://clinicaltrials.gov/study/NCT02431702) | A Study to Compare Disease Progression and Modification Following Treatment With Paliperidone Palmitate Long-Acting Injection or Oral Antipsychotics i… | Phase 3 | Completed | 337 | Itapira · Rio de Janeiro · São José | 2015-07-08 – 2019-11-12 |
| [NCT00879307](https://clinicaltrials.gov/study/NCT00879307) | Brain Derived Neurotrophic Factor as a Predictor of Response to Treatment in Bipolar Depression and Mania: 16-weeks Follow-up With Quetiapine XR | Phase 3 | Unknown | 100 | Hospital de Clinicas de Porto Alegre | 2009-03 – 2011-09 |
| [NCT02087579](https://clinicaltrials.gov/study/NCT02087579) | Parallel Group, Multiple Dose Pharmacokinetics Study of Five Antipsychotic Medications in Psychiatric Participants | Phase 1 | Completed | 305 | Rio de Janeiro · Valinhos | 2014-02 – 2014-12 |

Fonte: ClinicalTrials.gov (filtro AREA[LocationCountry]Brazil AND AREA[StudyType]INTERVENTIONAL); 9 registros encontrados, 9 exibidos, em ordem de fase e número de participantes. Consultado em 2026-12-25.

<!-- review:end br-lt-20261225-quetiapine-1 -->

## Informações de Comercialização no Brasil

Principais registros:

<!-- review:begin br-lic-20261106-quetiapine-2 -->

> **Correção de verificação (2026-11-06)**: Texto original: “Há 20 registros válidos no mercado brasileiro. Principais registros:” Removido: o número ou a situação dos registros informado não correspondia aos dados de registro (dados abertos de medicamentos da ANVISA, em 2026-11-06). Os números atualizados de registros estão no resumo rápido e nas informações de comercialização. Fonte: [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv).

<!-- review:end br-lic-20261106-quetiapine-2 -->

<!-- licenses:begin -->

| Registro | Produto | Empresa detentora | Situação |
|------|------|------|------|
| 100431108 | HEMIFUMARATO DE QUETIAPINA | EUROFARMA LABORATORIOS S.A. | Ativo |
| 100431115 | QUET XR | EUROFARMA LABORATORIOS S.A. | Ativo |
| 100431191 | HEMIFUMARATO DE QUETIAPINA | EUROFARMA LABORATORIOS S.A. | Ativo |
| 100431195 | QUET | EUROFARMA LABORATORIOS S.A. | Ativo |
| 100431356 | QUEPSIA LP | EUROFARMA LABORATORIOS S.A. | Ativo |
| 100470492 | HEMIFUMARATO DE QUETIAPINA | SANDOZ DO BRASIL INDÚSTRIA FARMACÊUTICA LTDA | Ativo |
| 100470496 | NEOTIAPIM | SANDOZ DO BRASIL INDÚSTRIA FARMACÊUTICA LTDA | Ativo |
| 100630266 | HEMIFUMARATO DE QUETIAPINA | INSTITUTO BIOCHIMICO INDÚSTRIA FARMACÊUTICA LTDA | Ativo |
| 100681162 | HEMIFUMARATO DE QUETIAPINA | NOVARTIS BIOCIENCIAS S.A | Ativo |
| 101830149 | HEMIFUMARATO DE QUETIAPINA | LABORATORIO FARMACEUTICO DO ESTADO DE PERNAMBUCO G | Ativo |
| 102351017 | HEMIFUMARATO DE QUETIAPINA | EMS S/A | Ativo |
| 102980379 | HEMIFUMARATO DE QUETIAPINA | CRISTÁLIA PRODUTOS QUÍMICOS FARMACÊUTICOS LTDA. | Ativo |
| 102980380 | QUETIPIN | CRISTÁLIA PRODUTOS QUÍMICOS FARMACÊUTICOS LTDA. | Ativo |
| 102980465 | QUETIPIN LP | CRISTÁLIA PRODUTOS QUÍMICOS FARMACÊUTICOS LTDA. | Ativo |
| 102980596 | QUETIPIN SO | CRISTÁLIA PRODUTOS QUÍMICOS FARMACÊUTICOS LTDA. | Ativo |
| 103700596 | HEMIFUMARATO DE QUETIAPINA | LABORATÓRIO TEUTO BRASILEIRO S/A | Ativo |
| 103720246 | ATIP | SUPERA FARMA LABORATÓRIOS S.A | Ativo |
| 103720247 | ATIP XR | SUPERA FARMA LABORATÓRIOS S.A | Ativo |
| 103720320 | ATIP | SUPERA FARMA LABORATÓRIOS S.A | Ativo |
| 103900194 | TRACOX | FARMOQUÍMICA S/A | Ativo |
| 105730404 | QUETROS | ACHÉ LABORATÓRIOS FARMACÊUTICOS S.A | Ativo |
| 105730611 | HEMIFUMARATO DE QUETIAPINA | ACHÉ LABORATÓRIOS FARMACÊUTICOS S.A | Ativo |
| 105730795 | MENSYVA | ACHÉ LABORATÓRIOS FARMACÊUTICOS S.A | Ativo |
| 105830826 | HEMIFUMARATO DE QUETIAPINA | GERMED FARMACEUTICA LTDA | Ativo |
| 109740317 | HEMIFUMARATO DE QUETIAPINA | BIOLAB SANUS FARMACÊUTICA LTDA | Ativo |
| 109740325 | KITAPEN | BIOLAB SANUS FARMACÊUTICA LTDA | Ativo |
| 110390205 | HEMIFUMARATO DE QUETIAPINA | FUNDAÇÃO PARA O REMÉDIO POPULAR - FURP | Ativo |
| 118190458 | HEMIFUMARATO DE QUETIAPINA | MULTILAB INDUSTRIA E COMERCIO DE PRODUTOS FARMACEU | Ativo |
| 135690709 | QUEROPAX | EMS SIGMA PHARMA LTDA | Ativo |
| 141070664 | SEROQUEL | PHARLAB INDÚSTRIA FARMACÊUTICA S.A. | Ativo |

A tabela mostra até 30 registros (os ativos primeiro), de 73 registros nos dados. A lista completa está na consulta de medicamentos da ANVISA (https://consultas.anvisa.gov.br/#/medicamentos/).

<!-- licenses:end -->

<!-- review:begin br-lf-20261225-quetiapine-1 -->

## Resumo dos fatos dos registros no Brasil

Esta tabela é gerada pelo programa a partir dos dados abertos de medicamentos da ANVISA usados neste relatório. Os dados de Quetiapine têm 73 registros: 40 vigente(s) e 33 cancelado(s). Os números da tabela contam apenas os registros vigentes, e o texto da coluna de itens é transcrito da ANVISA, sem tradução.

| Categoria | Item (como consta na ANVISA) | Registros vigentes |
|------|------|------|
| Classe terapêutica | ANTIPSICOTICOS | 34 |
| Classe terapêutica | OUTROS PRODS NAO ENQUADRADOS EM CLASSE TERAPEUTICA ESPECIF | 6 |
| Categoria regulatória | Genérico | 23 |
| Categoria regulatória | Similar | 15 |
| Categoria regulatória | Novo | 2 |
| Composição | Monofármaco | 40 |
| Empresa detentora | 61190096000192 - EUROFARMA LABORATORIOS S.A. | 5 |
| Empresa detentora | 44734671000151 - CRISTÁLIA PRODUTOS QUÍMICOS FARMACÊUTICOS LTDA. | 4 |
| Empresa detentora | 43312503000105 - SUPERA FARMA LABORATÓRIOS S.A | 3 |
| Empresa detentora | 60659463002992 - ACHÉ LABORATÓRIOS FARMACÊUTICOS S.A | 3 |
| Empresa detentora | 05161069000110 - BRAINFARMA INDÚSTRIA QUÍMICA E FARMACÊUTICA S.A | 3 |
| Empresa detentora | mais 19 itens | 22 |

Fonte: dados abertos de medicamentos da ANVISA, conforme os dados usados neste relatório; contagem sobre 40 registros vigentes. O programa recalcula esta tabela sempre que os dados de registro mudam. Consultado em 2026-12-25.

<!-- review:end br-lf-20261225-quetiapine-1 -->

## Considerações de Segurança

- **Contraindicações segundo o grafo de conhecimento (não é texto de bula):** hipertensão, hipotensão ortostática, atrofia de múltiplos sistemas, síndrome do QT longo (inclusive familiar) e torsades de pointes, epilepsia, doenças dos gânglios da base, doença hepática, doença da vesícula biliar, hiperglicemia, diabetes mellitus e cetoacidose diabética, hipotireoidismo, neutropenia e agranulocitose, hipertrigliceridemia, hiperlipidemia, obesidade, carcinoma de mama feminino, deficiência de potássio e infarto do miocárdio.
- **Interações medicamentosas:** 356 interações registradas. Entre as principais, de gravidade **maior**: bupropiona e morfina. De gravidade **moderada**: antidiabéticos (acarbose, alogliptina, albiglutida, metformina, pioglitazona, canagliflozina, clorpropamida), anticolinérgicos (atropina, hiosciamina, glicopirrônio, clidínio), famotidina, epinefrina, loperamida, aprepitanto, dexametasona, lorcaserina e bisacodil.
- **Perfil geral de risco:** os riscos metabólicos e de sedação, somados à grande carga de interações, exigem cautela.

Não há texto de bula disponível para advertências e contraindicações formais; consulte a bula.

## Conclusão e Próximos Passos

**Decisão: Hold**

**Justificativa:**
- A previsão de maior pontuação (distrofia retiniana com ou sem anomalias extraoculares) e as demais previsões de doenças genéticas ou congênitas não têm ensaios, literatura nem vínculo mecanístico (nível L5). A tricotilomania tem apenas relatos de caso e revisões (L4), sem estudo controlado.

<!-- review:begin br-lic-20261106-quetiapine-3 -->

> **Correção de verificação (2026-11-06)**: Texto original: “A tricotilomania tem apenas relatos de caso e revisões (L4), sem estudo controlado, e o medicamento é comercializado no Brasil com 20 registros válidos.” Removido: o número ou a situação dos registros informado não correspondia aos dados de registro (dados abertos de medicamentos da ANVISA, em 2026-11-06). Os números atualizados de registros estão no resumo rápido e nas informações de comercialização. Fonte: [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv).

<!-- review:end br-lic-20261106-quetiapine-3 -->

**Para prosseguir, é necessário:**
- Obter e analisar a bula na ANVISA (advertências e contraindicações), pois a ausência desses dados impede a triagem de segurança.
- Complementar os dados de mecanismo de ação.
- Para tricotilomania: realizar revisão sistemática da literatura e, se houver interesse, planejar ensaio controlado randomizado, avaliando o risco de agravamento de sintomas obsessivo-compulsivos.
- Esclarecer a situação regulatória e a disponibilidade de formas farmacêuticas no Brasil.
- Elaborar plano de monitoramento metabólico, cardíaco (QT) e hematológico, além de revisão de interações medicamentosas.

<!-- review:begin br-lic-20261031-quetiapine-1 -->

> **Correção de verificação (2026-10-31)**: Texto original: “Esclarecer a situação regulatória (registros cancelados) e a disponibilidade de formas farmacêuticas no Brasil.” Removido: a afirmação de que os registros estariam cancelados, vencidos ou inválidos não correspondia aos dados de registro (dados abertos de medicamentos da ANVISA, em 2026-10-31). Os números atualizados de registros estão no resumo rápido e nas informações de comercialização. Fonte: [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv).

<!-- review:end br-lic-20261031-quetiapine-1 -->

<!-- review:begin log -->

## Registro de verificação

Abaixo está o registro de verificação desta página: afirmações conferidas com os dados oficiais de registro (dados abertos de medicamentos da ANVISA). As correções se limitam a fatos básicos; as previsões do modelo, os níveis de evidência e as conclusões não foram reescritos. A frase que dizia não haver dados sobre o mecanismo de ação foi substituída por um trecho da bula oficial ou da base de dados citada (com tradução não oficial).

| Data da verificação | Item | Ação | Fonte |
|------|------|------|------|
| 2026-10-31 | Removido: “(registros cancelados)” | Corrigido (revisado em 2026-11-24; versão anterior guardada no registro) | [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-11-06 | Removido: “Há 20 registros válidos no mercado brasileiro” | Corrigido (revisado em 2026-11-24; versão anterior guardada no registro) | [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-11-06 | Removido: “e o medicamento é comercializado no Brasil com 20 registros válidos” | Corrigido (revisado em 2026-11-24; versão anterior guardada no registro) | [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-11-19 | Frase “não há dados sobre o mecanismo de ação” substituída por trecho da bula dos EUA | Frase sobre a falta de dados do mecanismo de ação substituída por um trecho com fonte | [DailyMed: Quetiapine Extended Release (quetiapine) prescribing information, REMEDYREPACK INC.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=6953175c-78ec-442c-b91d-97dfb57db933) |
| 2026-12-25 | Resumo dos fatos dos registros da ANVISA no Brasil (contagem sobre 40 registros vigentes) | Seção com fontes acrescentada | [ANVISA — dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-12-25 | Ensaios registrados no Brasil: 9 (selecionados no ClinicalTrials.gov pelo país do centro de pesquisa) | Seção com fontes acrescentada | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Aviso de isenção de responsabilidade

Este conteúdo é apenas para fins de pesquisa e não constitui aconselhamento médico.
É necessária validação clínica antes de qualquer aplicação clínica.

---


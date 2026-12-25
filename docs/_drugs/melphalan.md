---
layout: default
title: Melphalan
parent: Apenas Predição do Modelo (L5)
nav_order: 441
evidence_level: L5
indication_count: 6
last_modified_at: 2026-11-24
monitor_inn: "melphalan"
predicted_indications: ["female breast carcinoma", "rectum mucinous adenocarcinoma", "colon mucinous adenocarcinoma", "gallbladder mucinous adenocarcinoma", "cervical mucinous adenocarcinoma", "endometrial mucinous adenocarcinoma"]
description: "Melphalan: nova indicação prevista, Female breast carcinoma (nível de evidência L5). Indicação original: ANTINEOPLASICOS CITOTOXICOS"
---

# Melphalan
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

## Melphalan: Female breast carcinoma
{: .text-alpha }

## Resumo em Uma Frase

Melfalano (ALKERAN) é um agente alquilante classificado como antineoplásico citotóxico, originalmente registrado na ANVISA nessa categoria.
O modelo TxGNN prevê que pode ser eficaz para **tumor de células germinativas gonadal (gonadal germ cell tumor)**,
atualmente com **7 ensaios clínicos** e **1 publicação** apoiando esta direção (a publicação é um estudo de 1964 de baixa relevância).

## Visão Geral Rápida

| Item | Conteúdo |
|------|------|
| Indicação Original | ANTINEOPLASICOS CITOTOXICOS |
| Nova Indicação Prevista | Female breast carcinoma |
| Pontuação de Previsão TxGNN | 0.9967 |
| Nível de Evidência | L5 |
| Situação no Mercado Brasileiro | Comercializado (registros ativos: 1 de 1) |
| Número de Registros | 1 (ativos: 1) |
| Decisão Recomendada | Hold |

## Por que Esta Previsão é Razoável?

Segundo a seção “Mechanism of Action” da bula aprovada pela FDA dos EUA (Prescribing Information) para Melphalan (tradução não oficial): “O melfalano é um agente alquilante do tipo bis-cloroetilamina. Como resultado, sua citotoxicidade parece estar relacionada à extensão de suas ligações cruzadas entre as fitas do DNA, provavelmente por meio da ligação na posição N 7 da guanina.” Texto original em inglês: "Melphalan is an alkylating agent of the bischloroethylamine type. As a result, its cytotoxicity appears to be related to the extent of its interstrand cross-linking with DNA, probably by binding at the N 7 position of guanine." ([DailyMed: Evomela (melphalan) prescribing information, Acrotech Biopharma Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=69f55869-dc11-408e-8fc7-47634269a52c), versão de 2026-09-15; acessado em 2026-11-19). Segundo informações conhecidas, o melfalano é um agente alquilante bifuncional (mostarda nitrogenada) que forma ligações cruzadas entre as fitas do DNA, impedindo a divisão das células tumorais.

Os tumores de células germinativas são conhecidos por sua alta quimiossensibilidade a agentes que lesam o DNA. Por isso, o melfalano em altas doses, com resgate por células-tronco autólogas, é uma estratégia plausível de resgate em doenças recidivadas ou de mau prognóstico. A pontuação muito alta do TxGNN é coerente com esse mecanismo.

Vale ressaltar que a indicação original registrada no Brasil é apenas uma categoria genérica (antineoplásicos citotóxicos), portanto a relação com a nova indicação se baseia no mecanismo e não em uma indicação específica aprovada.

## Evidências de Ensaios Clínicos

| Número do Ensaio | Fase | Status | Participantes | Principais Achados |
|---------|------|------|------|---------|
| [NCT00936936](https://clinicaltrials.gov/study/NCT00936936) | Phase 2 | Concluído | 64 | Dois ciclos de quimioterapia em altas doses (gencitabina, docetaxel, melfalano e carboplatina; depois ifosfamida, carboplatina e etoposídeo) em tumores germinativos recidivados de mau prognóstico. O papel isolado do melfalano não é confirmado |
| [NCT00003425](https://clinicaltrials.gov/study/NCT00003425) | Phase 1/2 | Concluído | 25 | Melfalano em doses escalonadas com suporte de células-tronco autólogas e amifostina como citoproteção; tumores germinativos entre as populações elegíveis |
| [NCT00060255](https://clinicaltrials.gov/study/NCT00060255) | Phase 2 | Concluído | 451 | Transplante autólogo com regimes de alta dose em neoplasias hematológicas e tumores sólidos selecionados; população mista e regime inespecífico |
| [NCT00638898](https://clinicaltrials.gov/study/NCT00638898) | Phase 1 | Concluído | 25 | Bussulfano, melfalano e topotecano em altas doses com resgate autólogo em tumores avançados ou recorrentes; efeito do melfalano não isolável |
| [NCT00536601](https://clinicaltrials.gov/study/NCT00536601) | Não aplicável | Concluído | 174 | Estudo piloto de regimes de alta dose com ou sem irradiação corporal total antes de transplante autólogo; dados específicos para tumores germinativos pouco claros |
| [NCT00002750](https://clinicaltrials.gov/study/NCT00002750) | Phase 1 | Concluído | 6 | Melfalano intratecal em meningite neoplásica recorrente; via e contexto diferentes, relevância apenas indireta |
| [NCT00003926](https://clinicaltrials.gov/study/NCT00003926) | Phase 1 | Encerrado | 13 | Avalia sobretudo a amifostina como quimioprotetor em transplante autólogo pediátrico; sinal de eficácia do melfalano fraco |

## Evidências da Literatura

| PMID | Ano | Tipo | Periódico | Principais Achados |
|------|-----|------|------|---------|
| [14151951](https://pubmed.ncbi.nlm.nih.gov/14151951/) | 1964 | Outro (estudo de função hipofisária) | Acta - Unio Internationalis Contra Cancrum | Influência de fármacos hormonais e alquilantes sobre a função de estímulo folicular da hipófise; sem resumo disponível e com relevância limitada para a nova indicação |

<!-- review:begin br-lt-20261225-melphalan-1 -->

## Ensaios clínicos registrados no Brasil

Esta tabela lista os ensaios clínicos intervencionais registrados no ClinicalTrials.gov que indicam Melphalan como intervenção estudada e que têm pelo menos um centro de pesquisa no Brasil. Ela não é a mesma coisa que a seção “Evidências de Ensaios Clínicos” desta página: aquela seção trata dos ensaios das indicações previstas pelo modelo, sem filtro de país, enquanto esta tabela responde se o medicamento tem ensaios registrados no Brasil. Os títulos dos ensaios e os nomes dos centros são transcritos do registro e não foram traduzidos. O registro de um ensaio não é evidência de que o medicamento funcione para aquela indicação e não altera o nível de evidência nem a recomendação desta página.

| Número de registro | Título do ensaio | Fase | Situação | Participantes | Centro de pesquisa no Brasil | Período |
|------|------|------|------|------|------|------|
| [NCT07735637](https://clinicaltrials.gov/study/NCT07735637) | A Phase III, Multicentre Study to Evaluate Consolidation Treatment With AZD0120 Compared With ASCT, in Participants With Newly Diagnosed Multiple Myel… | Phase 3 | Recruiting | 750 | Research Site | 2026-09-24 – 2039-11-17 |
| [NCT02195479](https://clinicaltrials.gov/study/NCT02195479) | A Study of Combination of Daratumumab and Velcade (Bortezomib) Melphalan-Prednisone (DVMP) Compared to Velcade Melphalan-Prednisone (VMP) in Participa… | Phase 3 | Completed | 706 | Barretos · Cuiaba - Mount · Fortaleza e mais 6 | 2014-12-09 – 2024-08-07 |
| [NCT01659658](https://clinicaltrials.gov/study/NCT01659658) | Study of Dexamethasone Plus IXAZOMIB (MLN9708) or Physicians Choice of Treatment in Relapsed or Refractory Systemic Light Chain (AL) Amyloidosis | Phase 3 | Terminated | 177 | Centro de Pesquisas Oncologicas · Hospital Universitario Clementino Fraga Filho (UFRJ) · Irmandade Da Santa Casa de Misericordia de Sao Paulo e mais 2 | 2012-12-26 – 2022-07-11 |
| [NCT01532856](https://clinicaltrials.gov/study/NCT01532856) | Iberoamerican Protocol With Thalidomide in Patients With Symptomatic Newly Diagnosed Multiple Myeloma Over 65 Years | Phase 3 | Unknown | 64 | Hospital Universitário Clementino Fraga Filho · Universidade Federal do Rio Grande do Sul · Santa Casa de Misericórdia de São Paulo | 2007-01 – 2012-06 |
| [NCT03412565](https://clinicaltrials.gov/study/NCT03412565) | A Study to Evaluate Subcutaneous Daratumumab in Combination With Standard Multiple Myeloma Treatment Regimens | Phase 2 | Completed | 265 | Liga Norte Riograndense Contra O Cancer · Associacao Hospitalar Beneficente Sao Vicente de Paulo - Hospital Sao Vicente de Paulo · Ministerio da Saude Instituto Nacional do Cancer e mais 3 | 2018-04-26 – 2024-04-18 |
| [NCT05893654](https://clinicaltrials.gov/study/NCT05893654) | Melphalan Chemoreduction for Ocular Melanoma | Phase 1/2 | Enrolling By Invitation | 10 | Hospital das Clinicas da Faculdade de Medicina de Ribeirao Preto - USP | 2021-05-01 – 2025-12 |

Fonte: ClinicalTrials.gov (filtro AREA[LocationCountry]Brazil AND AREA[StudyType]INTERVENTIONAL); 6 registros encontrados, 6 exibidos, em ordem de fase e número de participantes. Consultado em 2026-12-25.

<!-- review:end br-lt-20261225-melphalan-1 -->

## Informações de Comercialização no Brasil

<!-- licenses:begin -->

| Registro | Produto | Situação |
|------|------|------|
| 137640150 | ALKERAN | Ativo |

<!-- licenses:end -->

## Citotoxicidade

| Item | Conteúdo |
|------|------|
| Classificação de Citotoxicidade | Citotóxico convencional (agente alquilante, mostarda nitrogenada) |
| Risco de Mielossupressão | Alto (a base de conhecimento registra contraindicação em neutropenia, leucopenia, trombocitopenia e anemia, o que sugere supressão medular relevante) |
| Classificação de Emetogenicidade | Média a alta em altas doses; baixa a média em doses convencionais |
| Itens de Monitoramento | Hemograma completo com diferencial, função hepática e renal, função pulmonar |
| Proteção no Manuseio | Necessário seguir os regulamentos de manuseio de citotóxicos |

<!-- review:begin br-lf-20261225-melphalan-1 -->

## Resumo dos fatos dos registros no Brasil

Esta tabela é gerada pelo programa a partir dos dados abertos de medicamentos da ANVISA usados neste relatório. Os dados de Melphalan têm 1 registro: 1 vigente(s) e 0 cancelado(s). Os números da tabela contam apenas os registros vigentes, e o texto da coluna de itens é transcrito da ANVISA, sem tradução.

| Categoria | Item (como consta na ANVISA) | Registros vigentes |
|------|------|------|
| Classe terapêutica | ANTINEOPLASICOS CITOTOXICOS | 1 |

Fonte: dados abertos de medicamentos da ANVISA, conforme os dados usados neste relatório; contagem sobre 1 registro vigente. O programa recalcula esta tabela sempre que os dados de registro mudam. Consultado em 2026-12-25.

<!-- review:end br-lf-20261225-melphalan-1 -->

## Considerações de Segurança

- **Contraindicações segundo o grafo de conhecimento (não extraídas de bula)**: doença renal, trombocitopenia, anemia (incluindo macrocítica e hemolítica), doença pulmonar intersticial, fibrose pulmonar, lesão hepática induzida por fármacos, leucopenia, agranulocitose, neutropenia (incluindo formas congênitas e idiopática do adulto), vasculite e outras condições hematológicas raras.
- **Interações Medicamentosas**: foram identificadas 234 interações no total. As de gravidade moderada incluem a anfotericina B (e suas formulações lipídica, de sulfato de colesterila e lipossomal). As de gravidade leve incluem cimetidina, levofloxacino, sulfato de zinco e gluconato de zinco. Há ainda interações de gravidade não classificada, como lansoprazol, omeprazol, pantoprazol, famotidina, ácido acetilsalicílico, morfina, metformina, vancomicina, prednisona, sinvastatina, dolasetrona e granisetrona.

Consulte a bula para informações complementares de segurança.

## Conclusão e Próximos Passos

**Decisão: Hold**

**Justificativa:**
Há um ensaio de Phase 2 concluído em tumores germinativos recidivados, mas o melfalano é apenas um componente de um regime combinado, e a única publicação é antiga e pouco relevante.

<!-- review:begin br-lic-20261106-melphalan-2 -->

> **Correção de verificação (2026-11-06)**: Texto original: “Há um ensaio de Phase 2 concluído em tumores germinativos recidivados, mas o melfalano é apenas um componente de um regime combinado, e a única publicação é antiga e pouco relevante. Além disso, o único registro brasileiro está cancelado e as informações de bula não estão disponíveis, o que impede a triagem de segurança.” Removido: a afirmação de que os registros estariam cancelados, vencidos ou inválidos não correspondia aos dados de registro (dados abertos de medicamentos da ANVISA, em 2026-11-06). Os números atualizados de registros estão no resumo rápido e nas informações de comercialização. Fonte: [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv).

<!-- review:end br-lic-20261106-melphalan-2 -->

**Para prosseguir, é necessário:**
- Obter e analisar a bula na ANVISA (advertências e contraindicações), etapa que bloqueia a avaliação de segurança
- Obter dados detalhados do mecanismo de ação (MOA) no DrugBank
- Buscar literatura específica sobre melfalano em altas doses em tumores germinativos, para isolar o efeito do fármaco dentro dos regimes combinados
- Esclarecer a situação regulatória e a disponibilidade de formulações no Brasil
- Definir plano de monitoramento hematológico, renal, hepático e pulmonar para uso em altas doses com resgate de células-tronco

<!-- review:begin br-lic-20261031-melphalan-1 -->

> **Correção de verificação (2026-10-31)**: Texto original: “Esclarecer a situação regulatória (registro cancelado) e a disponibilidade de formulações no Brasil” Removido: a afirmação de que os registros estariam cancelados, vencidos ou inválidos não correspondia aos dados de registro (dados abertos de medicamentos da ANVISA, em 2026-10-31). Os números atualizados de registros estão no resumo rápido e nas informações de comercialização. Fonte: [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv).

<!-- review:end br-lic-20261031-melphalan-1 -->

<!-- review:begin log -->

## Registro de verificação

Abaixo está o registro de verificação desta página: afirmações conferidas com os dados oficiais de registro (dados abertos de medicamentos da ANVISA). As correções se limitam a fatos básicos; as previsões do modelo, os níveis de evidência e as conclusões não foram reescritos. A frase que dizia não haver dados sobre o mecanismo de ação foi substituída por um trecho da bula oficial ou da base de dados citada (com tradução não oficial).

| Data da verificação | Item | Ação | Fonte |
|------|------|------|------|
| 2026-10-31 | Removido: “(registro cancelado)” | Corrigido (revisado em 2026-11-24; versão anterior guardada no registro) | [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-11-06 | Removido: “Além disso, o único registro brasileiro está cancelado e as informações de bula não estão disponíveis, o que impede a triagem de segurança” | Corrigido (revisado em 2026-11-24; versão anterior guardada no registro) | [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-11-12 | Tabela: registro 137640150 (ALKERAN) está ativo, não cancelado | Substituído pela tabela de registros gerada por programa (antes: Corrigido) | [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-11-19 | Frase “não há dados sobre o mecanismo de ação” substituída por trecho da bula dos EUA | Frase sobre a falta de dados do mecanismo de ação substituída por um trecho com fonte | [DailyMed: Evomela (melphalan) prescribing information, Acrotech Biopharma Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=69f55869-dc11-408e-8fc7-47634269a52c) |
| 2026-12-25 | Resumo dos fatos dos registros da ANVISA no Brasil (contagem sobre 1 registro vigente) | Seção com fontes acrescentada | [ANVISA — dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-12-25 | Ensaios registrados no Brasil: 6 (selecionados no ClinicalTrials.gov pelo país do centro de pesquisa) | Seção com fontes acrescentada | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Aviso de isenção de responsabilidade

Este conteúdo é apenas para fins de pesquisa e não constitui aconselhamento médico.
É necessária validação clínica antes de qualquer aplicação clínica.

---


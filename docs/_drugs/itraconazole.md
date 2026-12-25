---
layout: default
title: Itraconazole
parent: Apenas Predição do Modelo (L5)
nav_order: 378
evidence_level: L5
indication_count: 1
last_modified_at: 2026-11-24
description: "Itraconazole: nova indicação prevista, Pneumocistose (Pneumocystosis) (nível de evidência L5). Indicação original: Antimicóticos sistêmicos"
monitor_inn: "ITRACONAZOLE"
predicted_indications: ["pneumocystosis"]
---

# Itraconazole
{: .fs-9 }

Nível de evidência: **L5** | Indicações previstas: **1** 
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

## Itraconazol: De antimicótico sistêmico a pneumocistose
{: .text-alpha }

## Resumo em Uma Frase

Itraconazol é um antifúngico azólico, originalmente registrado na ANVISA como antimicótico sistêmico.
O modelo TxGNN prevê que pode ser eficaz para **Pneumocistose (Pneumocystosis)**, mas atualmente há **0 ensaios clínicos** e **20 publicações** associadas a esta direção, a maioria revisões e relatos de casos, sem evidência direta de eficácia. Os dados compilados indicam ainda que a previsão tem baixa plausibilidade mecanística.

## Visão Geral Rápida

| Item | Conteúdo |
|------|------|
| Indicação Original | Antimicóticos sistêmicos |
| Nova Indicação Prevista | Pneumocistose (Pneumocystosis) |
| Pontuação de Previsão TxGNN | 0,9934 |
| Nível de Evidência | L5 |
| Situação no Mercado Brasileiro | Comercializado (registros ativos: 13 de 49) |
| Número de Registros | 49 (ativos: 13) |
| Decisão Recomendada | Hold |

## Por que Esta Previsão é Razoável?

Segundo a seção “Mechanism of Action” da bula aprovada pela FDA dos EUA (Prescribing Information) para Itraconazole (tradução não oficial): “Estudos in vitro demonstraram que o itraconazol inibe a síntese de ergosterol dependente do citocromo P450, que é um componente vital das membranas celulares fúngicas.” Texto original em inglês: "In vitro studies have demonstrated that itraconazole inhibits the cytochrome P450-dependent synthesis of ergosterol, which is a vital component of fungal cell membranes." ([DailyMed: Sporanox (itraconazole) prescribing information, Janssen Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=a4d555fa-787c-40fb-bb7d-b0d4f7318fd0), versão de 2026-07-13; acessado em 2026-11-19). Segundo o conhecimento geral da classe, o itraconazol é um antifúngico azólico que inibe a lanosterol 14-alfa-desmetilase (CYP51), bloqueando a síntese de ergosterol na membrana fúngica. Esta descrição é inferida do conhecimento da classe, e não dos dados fornecidos.

A relação entre a indicação original (infecções fúngicas sistêmicas) e a nova indicação (pneumocistose, infecção pulmonar oportunista em imunossuprimidos) é, em princípio, de proximidade clínica: ambas ocorrem em pacientes imunocomprometidos, como os com HIV, transplantados e neutropênicos. É provável que a pontuação elevada do TxGNN reflita essa proximidade na rede de conhecimento, e não um vínculo mecanístico real.

Há uma limitação importante: o *Pneumocystis jirovecii* não possui ergosterol na membrana, utilizando colesterol, de modo que o alvo clássico dos azólicos não é plausível neste organismo. Um estudo de caracterização da enzima Erg11 do *Pneumocystis carinii* (PMID 12606318) também aponta que esse organismo é intrinsecamente resistente aos antifúngicos azólicos. Portanto, a previsão deve ser interpretada com cautela.

## Evidências de Ensaios Clínicos

Atualmente não há ensaios clínicos relacionados registrados.

## Evidências da Literatura

Não há estudo que teste diretamente o itraconazol no tratamento da pneumocistose. A literatura listada é, em sua maioria, contextual (infecções oportunistas em imunossuprimidos). Seleção das publicações mais relevantes:

| PMID | Ano | Tipo | Periódico | Principais Achados |
|------|-----|------|------|---------|
| [11737382](https://pubmed.ncbi.nlm.nih.gov/11737382/) | 2001 | RCT (fase III, duplo-cego, controlado por placebo) | HIV Medicine | Itraconazol em cápsulas como profilaxia de infecções fúngicas profundas em pacientes com HIV imunodeficientes; o resumo disponível não informa resultados nem trata da pneumocistose |
| [12606318](https://pubmed.ncbi.nlm.nih.gov/12606318/) | 2003 | Estudo de mecanismo | Am J Respir Cell Mol Biol | Clonagem da Erg11 de *P. carinii*; o organismo é intrinsecamente resistente aos azólicos |
| [2121456](https://pubmed.ncbi.nlm.nih.gov/2121456/) | 1990 | Revisão | Drugs | Terapia e profilaxia de infecções protozoárias sistêmicas, incluindo *P. carinii* |
| [21973267](https://pubmed.ncbi.nlm.nih.gov/21973267/) | 2011 | Revisão | Clin Pharmacokinet | Penetração de anti-infecciosos, incluindo antifúngicos, no fluido de revestimento epitelial pulmonar |
| [21418688](https://pubmed.ncbi.nlm.nih.gov/21418688/) | 2010 | Revisão | BMJ Clin Evid | Profilaxia primária e secundária de infecções oportunistas em HIV |
| [15250025](https://pubmed.ncbi.nlm.nih.gov/15250025/) | 2004 | Revisão | Clin Infect Dis | Profilaxia antimicrobiana na neutropenia febril; o sulfametoxazol-trimetoprima é altamente eficaz contra pneumonia por *P. carinii* |
| [8016481](https://pubmed.ncbi.nlm.nih.gov/8016481/) | 1993 | Revisão | Semin Respir Infect | Infecções após transplante de pulmão |
| [8397916](https://pubmed.ncbi.nlm.nih.gov/8397916/) | 1993 | Revisão | Curr Clin Top Infect Dis | Profilaxia e tratamento de infecções em receptores de transplante de medula óssea |
| [26036497](https://pubmed.ncbi.nlm.nih.gov/26036497/) | 2015 | Coorte | Transplant Proc | Infecções fúngicas invasivas após transplante renal |
| [2233233](https://pubmed.ncbi.nlm.nih.gov/2233233/) | 1990 | Série de casos | Medicine | Histoplasmose disseminada na AIDS: achados clínicos, diagnóstico e tratamento |

<!-- review:begin br-lt-20261225-itraconazole-1 -->

## Ensaios clínicos registrados no Brasil

Esta tabela lista os ensaios clínicos intervencionais registrados no ClinicalTrials.gov que indicam Itraconazole como intervenção estudada e que têm pelo menos um centro de pesquisa no Brasil. Ela não é a mesma coisa que a seção “Evidências de Ensaios Clínicos” desta página: aquela seção trata dos ensaios das indicações previstas pelo modelo, sem filtro de país, enquanto esta tabela responde se o medicamento tem ensaios registrados no Brasil. Os títulos dos ensaios e os nomes dos centros são transcritos do registro e não foram traduzidos. O registro de um ensaio não é evidência de que o medicamento funcione para aquela indicação e não altera o nível de evidência nem a recomendação desta página.

| Número de registro | Título do ensaio | Fase | Situação | Participantes | Centro de pesquisa no Brasil | Período |
|------|------|------|------|------|------|------|
| [NCT07261150](https://clinicaltrials.gov/study/NCT07261150) | Histoplasmosis Induction and Consolidation Therapy Factorial Randomized Clinical Trial (Histo-FACT) | Phase 3 | Not Yet Recruiting | 664 | Universidade Federal de Ciências da Saúde de Porto Alegre | 2027-01-01 – 2030-12-31 |
| [NCT03972748](https://clinicaltrials.gov/study/NCT03972748) | Use Of Oral Itraconazole In Patients With Locally Limited Basocellular Carcinoma Of Skin. | N/A | Unknown | 28 | Hospital de Clínicas de Porto Alegre | 2018-01-05 – 2021-06-01 |

Fonte: ClinicalTrials.gov (filtro AREA[LocationCountry]Brazil AND AREA[StudyType]INTERVENTIONAL); 2 registros encontrados, 2 exibidos, em ordem de fase e número de participantes. Consultado em 2026-12-25.

<!-- review:end br-lt-20261225-itraconazole-1 -->

## Informações de Comercialização no Brasil

Os registros estão na tabela abaixo (os ativos primeiro); os números atualizados estão no resumo rápido.

<!-- review:begin br-lic-20261124b-itraconazole-1 -->

> **Correção de verificação (2026-11-24)**: Texto original: “Todos os 13 registros encontram-se válidos. Os cinco principais:” Corrigido conforme os dados abertos de medicamentos da ANVISA: o número ou a situação dos registros informado não correspondia aos dados; o texto não traz mais números fixos, e os números atualizados estão no resumo rápido e na tabela de registros desta página. Fonte: [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv).

<!-- review:end br-lic-20261124b-itraconazole-1 -->

<!-- licenses:begin -->

| Registro | Produto | Empresa detentora | Situação |
|------|------|------|------|
| 100431188 | ITRACONAZOL | EUROFARMA LABORATORIOS S.A. | Ativo |
| 102350382 | ITRALEX | EMS S/A | Ativo |
| 102351205 | ITRACONAZOL | EMS S/A | Ativo |
| 105830937 | ITRACONAZOL | GERMED FARMACEUTICA LTDA | Ativo |
| 110390215 | ITRACONAZOL | FUNDAÇÃO PARA O REMÉDIO POPULAR - FURP | Ativo |
| 112360028 | SPORANOX | JANSSEN-CILAG FARMACÊUTICA LTDA | Ativo |
| 118190377 | ITRACONAZOL | MULTILAB INDUSTRIA E COMERCIO DE PRODUTOS FARMACEU | Ativo |
| 118190470 | FUNOK | MULTILAB INDUSTRIA E COMERCIO DE PRODUTOS FARMACEU | Ativo |
| 125680170 | ITRACONAZOL | PRATI DONADUZZI & CIA LTDA | Ativo |
| 135690703 | ITRASPOR | EMS SIGMA PHARMA LTDA | Ativo |
| 154230009 | TRAXONOL | GEOLAB INDÚSTRIA FARMACÊUTICA S/A | Ativo |
| 154230260 | ITRACONAZOL | GEOLAB INDÚSTRIA FARMACÊUTICA S/A | Ativo |
| 167730588 | ITRACONAZOL | LEGRAND PHARMA INDÚSTRIA FARMACÊUTICA LTDA | Ativo |
| 100380078 | ICONAZOL | BRASTERAPICA PHARMACEUTICA LTDA. | Cancelado |
| 100430631 | EUTRAMIX | EUROFARMA LABORATORIOS S.A. | Cancelado |
| 100470286 | ITRAHEXAL | SANDOZ DO BRASIL INDÚSTRIA FARMACÊUTICA LTDA | Cancelado |
| 100890213 | VOLFAX | MERCK S/A | Cancelado |
| 102700106 | TRACOZON | ARISTON INDS QUIMS FTCAS LTDA | Cancelado |
| 103700450 | FUNGONAX | LABORATÓRIO TEUTO BRASILEIRO S/A | Cancelado |
| 103920095 | TRACOZOL | VITAMEDIC INDUSTRIA FARMACEUTICA LTDA | Cancelado |
| 103940443 | TRANAZOL | LABORATÓRIO AMERICANO DE FARMACOTERAPIA S/A | Cancelado |
| 104041933 | TRACONAX | LUPER INDÚSTRIA FARMACÊUTICA LTDA | Cancelado |
| 104080072 | ITRACOTAN | ROYTON QUÍMICA FARMACÊUTICA LTDA | Cancelado |
| 104300031 | MICONAL | DIFFUCAP - CHEMOBRÁS QUÍMICA E FARMACÊUTICA LTDA | Cancelado |
| 104400097 | SPOZOL | CELLERA FARMACEUTICA S.A. | Cancelado |
| 104650212 | NEO ITRAX | LABORATÓRIO NEO QUÍMICA COMÉRCIO E INDÚSTRIA LTDA | Cancelado |
| 105350130 | GLOBO ITRACONAZOL | LABORATÓRIO GLOBO SA | Cancelado |
| 105730215 | TRACONAL | ACHÉ LABORATÓRIOS FARMACÊUTICOS S.A | Cancelado |
| 105830155 | MONITRAX | GERMED FARMACEUTICA LTDA | Cancelado |
| 105830175 | ITRASPOR | GERMED FARMACEUTICA LTDA | Cancelado |

A tabela mostra até 30 registros (os ativos primeiro), de 49 registros nos dados. A lista completa está na consulta de medicamentos da ANVISA (https://consultas.anvisa.gov.br/#/medicamentos/).

<!-- licenses:end -->

<!-- review:begin br-lf-20261225-itraconazole-1 -->

## Resumo dos fatos dos registros no Brasil

Esta tabela é gerada pelo programa a partir dos dados abertos de medicamentos da ANVISA usados neste relatório. Os dados de Itraconazole têm 49 registros: 13 vigente(s) e 36 cancelado(s). Os números da tabela contam apenas os registros vigentes, e o texto da coluna de itens é transcrito da ANVISA, sem tradução.

| Categoria | Item (como consta na ANVISA) | Registros vigentes |
|------|------|------|
| Classe terapêutica | ANTIMICOTICO | 8 |
| Classe terapêutica | ANTIMICOTICOS SISTEMICOS | 5 |
| Categoria regulatória | Genérico | 8 |
| Categoria regulatória | Similar | 4 |
| Categoria regulatória | Novo | 1 |
| Composição | Monofármaco | 13 |
| Empresa detentora | 57507378000365 - EMS S/A | 2 |
| Empresa detentora | 92265552000905 - MULTILAB INDUSTRIA E COMERCIO DE PRODUTOS FARMACEUTICOS LTDA | 2 |
| Empresa detentora | 03485572000104 - GEOLAB INDÚSTRIA FARMACÊUTICA S/A | 2 |
| Empresa detentora | 61190096000192 - EUROFARMA LABORATORIOS S.A. | 1 |
| Empresa detentora | 45992062000165 - GERMED FARMACEUTICA LTDA | 1 |
| Empresa detentora | mais 5 itens | 5 |

Fonte: dados abertos de medicamentos da ANVISA, conforme os dados usados neste relatório; contagem sobre 13 registros vigentes. O programa recalcula esta tabela sempre que os dados de registro mudam. Consultado em 2026-12-25.

<!-- review:end br-lf-20261225-itraconazole-1 -->

## Considerações de Segurança

- **Contraindicações (inferidas do grafo de conhecimento TxGNN/PrimeKG, não do texto da bula)**: síndrome do QT longo (inclusive familiar), torsades de pointes, insuficiência cardíaca congestiva, miocardiopatias, doença arterial coronariana e isquemia miocárdica, doença hepática e lesão hepática induzida por fármacos, doença renal e insuficiência renal, doença pulmonar obstrutiva crônica, neuropatia periférica, deficiência de potássio, acloridria, perda auditiva e distúrbios visuais.
- **Interações Medicamentosas** (100 interações registradas; exemplos entre as principais):
  - **Graves (Major)**: loperamida, triancinolona, budesonida.
  - **Moderadas**: famotidina, ranitidina, cimetidina, omeprazol, rabeprazol (redução da acidez gástrica pode diminuir a absorção), hidrocortisona, dexametasona, betametasona, alosetrona, aprepitanto.
  - **Leves**: metformina, pioglitazona, clorpropamida, anfotericina B.

As advertências e contraindicações oficiais da bula da ANVISA não estavam disponíveis nos dados compilados; consulte a bula.

## Conclusão e Próximos Passos

**Decisão: Hold**

**Justificativa:**
- A previsão se apoia apenas no modelo (L5): não há ensaios clínicos, e a literatura é contextual. Além disso, o *Pneumocystis* não possui ergosterol e é intrinsecamente resistente aos azólicos, o que enfraquece o racional mecanístico. Há também alternativas estabelecidas (por exemplo, sulfametoxazol-trimetoprima), e o medicamento é comercializado no Brasil, com 13 registros válidos de 49.

**Para prosseguir, é necessário:**
- Dados do mecanismo de ação (MOA) obtidos do DrugBank.
- Bula da ANVISA com advertências e contraindicações, para a triagem de segurança.
- Evidência pré-clínica ou clínica direta de atividade do itraconazol contra *Pneumocystis*, que justifique reconsiderar a decisão.
- Avaliação do perfil de segurança (QT, hepático, cardíaco e interações) em pacientes imunossuprimidos, população-alvo típica.
- Esclarecimento da situação regulatória.

<!-- review:begin br-lic-20261106-itraconazole-1 -->

> **Correção de verificação (2026-11-06)**: Texto original: “Esclarecimento da situação regulatória, já que não há registro vigente no Brasil.” Removido: a afirmação de que os registros estariam cancelados, vencidos ou inválidos não correspondia aos dados de registro (dados abertos de medicamentos da ANVISA, em 2026-11-06). Os números atualizados de registros estão no resumo rápido e nas informações de comercialização. Fonte: [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv).

<!-- review:end br-lic-20261106-itraconazole-1 -->

<!-- review:begin log -->

## Registro de verificação

Abaixo está o registro de verificação desta página: afirmações conferidas com os dados oficiais de registro (dados abertos de medicamentos da ANVISA). As correções se limitam a fatos básicos; as previsões do modelo, os níveis de evidência e as conclusões não foram reescritos. A frase que dizia não haver dados sobre o mecanismo de ação foi substituída por um trecho da bula oficial ou da base de dados citada (com tradução não oficial).

| Data da verificação | Item | Ação | Fonte |
|------|------|------|------|
| 2026-11-06 | Removido: “já que não há registro vigente no Brasil” | Corrigido (revisado em 2026-11-24; versão anterior guardada no registro) | [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-11-19 | Frase “não há dados sobre o mecanismo de ação” substituída por trecho da bula dos EUA | Frase sobre a falta de dados do mecanismo de ação substituída por um trecho com fonte | [DailyMed: Sporanox (itraconazole) prescribing information, Janssen Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=a4d555fa-787c-40fb-bb7d-b0d4f7318fd0) |
| 2026-11-24 | “Todos os 13 registros encontram-se válidos. Os cinco principais:” → “Os registros estão na tabela abaixo (os ativos primeiro); os números atualizados estão no resumo rápido.” | Corrigido | [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-12-25 | Resumo dos fatos dos registros da ANVISA no Brasil (contagem sobre 13 registros vigentes) | Seção com fontes acrescentada | [ANVISA — dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-12-25 | Ensaios registrados no Brasil: 2 (selecionados no ClinicalTrials.gov pelo país do centro de pesquisa) | Seção com fontes acrescentada | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Aviso de isenção de responsabilidade

Este conteúdo é apenas para fins de pesquisa e não constitui aconselhamento médico.
É necessária validação clínica antes de qualquer aplicação clínica.

---


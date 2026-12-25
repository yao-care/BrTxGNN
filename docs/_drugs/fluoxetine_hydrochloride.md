---
layout: default
title: Fluoxetine Hydrochloride
parent: Apenas Predição do Modelo (L5)
nav_order: 412
evidence_level: L5
indication_count: 8
drugbank_id: DB00472
monitor_inn: "Fluoxetine"
predicted_indications: ["paranoid personality disorder", "histrionic personality disorder (disease)", "schizotypal personality disorder", "schizoid personality disorder", "benign paroxysmal torticollis of infancy", "manic bipolar affective disorder", "phobic disorder", "Ohdo syndrome and variants"]
last_modified_at: 2026-12-22
description: "Fluoxetine Hydrochloride: nova indicação prevista, Transtorno de personalidade paranoide (paranoid personality disorder) (nível de evidência L5). Indicação original: ANTIDEPRESSIVOS"
---

# Fluoxetine Hydrochloride
{: .fs-9 }

Nível de evidência: **L5** | Indicações previstas: **8** 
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

## Fluoxetine Hydrochloride: Transtorno de personalidade paranoide (paranoid personality disorder)
{: .text-alpha }

## Resumo em Uma Frase

A fluoxetina é um antidepressivo da classe dos inibidores seletivos da recaptação de serotonina (ISRS).
O modelo TxGNN prevê que pode ser eficaz para **transtorno de personalidade paranoide (paranoid personality disorder)**,
mas, para essa direção, há **0 ensaios clínicos** e nenhuma publicação que estude o fármaco diretamente nessa doença; as sete publicações listadas são, em geral, indiretas (personalidade, depressão e transtornos do cluster A).

## Visão Geral Rápida

| Item | Conteúdo |
|------|------|
| Indicação Original | ANTIDEPRESSIVOS |
| Nova Indicação Prevista | Transtorno de personalidade paranoide (paranoid personality disorder) |
| Pontuação de Previsão TxGNN | 0.9992 |
| Nível de Evidência | L5 |
| Situação no Mercado Brasileiro | Comercializado (registros ativos: pelo menos 19) |
| Número de Registros | pelo menos 20 |
| Decisão Recomendada | Hold |

## Por que Esta Previsão é Razoável?

Segundo a seção “Mechanism of Action” da bula aprovada pela FDA dos EUA (Prescribing Information) para Fluoxetine Hydrochloride (tradução não oficial): “Embora o mecanismo exato da fluoxetina seja desconhecido, presume-se que esteja ligado à sua inibição da captação neuronal de serotonina no SNC.” Texto original em inglês: "Although the exact mechanism of fluoxetine is unknown, it is presumed to be linked to its inhibition of CNS neuronal uptake of serotonin." ([DailyMed: fluoxetine prescribing information, Unit Dose Solutions, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=6239d247-c1f6-0a6f-e063-6394a90a4b91), versão de 2026-12-09; acessado em 2026-12-21). Segundo informações conhecidas, a fluoxetina é um ISRS: aumenta a disponibilidade de serotonina na sinapse, o que pode modular humor, ansiedade e impulsividade.

Mecanisticamente, a modulação serotoninérgica poderia, no máximo, atuar sobre sintomas associados, como depressão, ansiedade ou impulsividade em pessoas com transtornos de personalidade. Não há dados que sustentem efeito sobre as características centrais da personalidade paranoide (desconfiança e suspeita persistentes).

É importante ter cautela com a pontuação. O valor alto (0,9992) é idêntico ao de outros transtornos de personalidade do cluster A (esquizotípico, esquizoide) e do histriônico. Isso sugere um efeito de classe do modelo, e não um sinal específico para esta doença. A pontuação é apenas uma previsão computacional.

## Evidências de Ensaios Clínicos

Atualmente não há ensaios clínicos relacionados registrados.

## Evidências da Literatura

Nenhuma das publicações avalia a fluoxetina especificamente no transtorno de personalidade paranoide. Os achados abaixo são indiretos.

| PMID | Ano | Tipo | Periódico | Principais Achados |
|------|-----|------|------|---------|
| [29955451](https://pubmed.ncbi.nlm.nih.gov/29955451/) | 2016 | Revisão | The Mental Health Clinician | Revisão do tratamento farmacológico nos transtornos de personalidade do cluster A (paranoide, esquizoide e esquizotípico); descreve o impacto funcional e a qualidade de vida reduzida |
| [36853245](https://pubmed.ncbi.nlm.nih.gov/36853245/) | 2023 | Revisão | JAMA | Revisão sobre transtorno de personalidade borderline (prevalência de 0,7% a 2,7% dos adultos nos EUA); doença diferente da prevista |
| [12524634](https://pubmed.ncbi.nlm.nih.gov/12524634/) | 2003 | Coorte | Comprehensive Psychiatry | Em 183 pacientes deprimidos de um ensaio randomizado de fluoxetina e nortriptilina, compara-se quem tinha transtorno borderline, outros transtornos de personalidade ou nenhum |
| [12214786](https://pubmed.ncbi.nlm.nih.gov/12214786/) | 2002 | Revisão | Psychological Medicine | Avalia a estabilidade dos diagnósticos de transtorno de personalidade em pacientes deprimidos antes e depois do tratamento com fluoxetina |
| [17637578](https://pubmed.ncbi.nlm.nih.gov/17637578/) | 2000 | Coorte | CNS Spectrums | Ansiedade social e transtornos de personalidade pré-mórbidos em esquizofrenia paranoide tratada com clozapina; não envolve fluoxetina |
| [21371699](https://pubmed.ncbi.nlm.nih.gov/21371699/) | 2011 | Coorte | Comprehensive Psychiatry | Características de depressão iniciada na infância, adolescência ou idade adulta; indireto |
| [26703328](https://pubmed.ncbi.nlm.nih.gov/26703328/) | 2016 | Revisão | J Dev Behav Pediatr | Caso clínico sobre diagnósticos psiquiátricos e síndrome dos ovários policísticos; indireto |

<!-- review:begin br-lt-20261225-fluoxetine_hydrochloride-1 -->

## Ensaios clínicos registrados no Brasil

Esta tabela lista os ensaios clínicos intervencionais registrados no ClinicalTrials.gov que indicam Fluoxetine Hydrochloride como intervenção estudada e que têm pelo menos um centro de pesquisa no Brasil. Ela não é a mesma coisa que a seção “Evidências de Ensaios Clínicos” desta página: aquela seção trata dos ensaios das indicações previstas pelo modelo, sem filtro de país, enquanto esta tabela responde se o medicamento tem ensaios registrados no Brasil. Os títulos dos ensaios e os nomes dos centros são transcritos do registro e não foram traduzidos. O registro de um ensaio não é evidência de que o medicamento funcione para aquela indicação e não altera o nível de evidência nem a recomendação desta página.

| Número de registro | Título do ensaio | Fase | Situação | Participantes | Centro de pesquisa no Brasil | Período |
|------|------|------|------|------|------|------|
| [NCT00680602](https://clinicaltrials.gov/study/NCT00680602) | Group Cognitive Behavioral Therapy Versus Fluoxetine for Obsessive-Compulsive Disorder: a Practical Trial | Phase 4 | Completed | 158 | Institute of Psychiatry, Clinics Hospital, University of São Paulo Medical School | 2006-01 – 2008-09 |
| [NCT00466609](https://clinicaltrials.gov/study/NCT00466609) | Using Drug Augmentation to Treat Obsessive Compulsive Disorder Patients Who Did Not Respond to Previous Treatment | Phase 4 | Completed | 54 | Institute of Psychiatry | 2007-05 – 2010-04 |
| [NCT04727424](https://clinicaltrials.gov/study/NCT04727424) | Repurposed Approved and Under Development Therapies for Patients With Early-Onset COVID-19 and Mild Symptoms | Phase 3 | Unknown | 7819 | CARDRESEARCH - Cardiologia Assistencial e de Pesquisa · City of Betim · City of Brumadinho e mais 9 | 2021-01-19 – 2024-07-01 |
| [NCT05041907](https://clinicaltrials.gov/study/NCT05041907) | Finding Treatments for COVID-19: A Trial of Antiviral Pharmacodynamics in Early Symptomatic COVID-19 (PLATCOV) | Phase 2 | Recruiting | 3800 | Universidade Federal de Minas Gerais | 2021-09-30 – 2027-01 |
| [NCT06898606](https://clinicaltrials.gov/study/NCT06898606) | Psilocybe Cubensis Mushrooms With or Without Fluoxetine for Refractory Depression | Phase 1/2 | Recruiting | 24 | Federal University of Latin American Integration | 2024-09-05 – 2026-11-20 |
| [NCT03072264](https://clinicaltrials.gov/study/NCT03072264) | Randomized Clinical Trial of a Mindfulness Based Intervention in Generalized Anxiety Disorder | N/A | Completed | 200 | Hospital de Clínicas de Porto Alegre | 2016-10 – 2018-12 |
| [NCT01148316](https://clinicaltrials.gov/study/NCT01148316) | Developing Adaptive Treatment Strategies for Children and Adolescents With Obsessive-compulsive Disorder. | N/A | Completed | 144 | Institue of Psychiatry - Hospital of Clinics - University of São Paulo | 2010-08 – 2013-12 |
| [NCT01896349](https://clinicaltrials.gov/study/NCT01896349) | Interpersonal Psychotherapy for Treatment Resistant Depression | N/A | Unknown | 74 | Federal University of Rio Grande do Sul / Hospital de Clínicas de Porto Alegre (HCPA) | 2013-04 – 2014-11 |

Fonte: ClinicalTrials.gov (filtro AREA[LocationCountry]Brazil AND AREA[StudyType]INTERVENTIONAL); 8 registros encontrados, 8 exibidos, em ordem de fase e número de participantes. Consultado em 2026-12-25.

<!-- review:end br-lt-20261225-fluoxetine_hydrochloride-1 -->

## Informações de Comercialização no Brasil

<!-- licenses:begin -->

| Registro | Produto | Situação |
|------|------|------|
| 100431159 | CLORIDRATO DE FLUOXETINA | Ativo |
| 100681152 | CLORIDRATO DE FLUOXETINA | Ativo |
| 102350818 | CLORIDRATO DE FLUOXETINA | Ativo |
| 102980197 | FLUOXETIN | Ativo |
| 103700177 | PROZEN | Ativo |
| 103920189 | CLORIDRATO DE FLUOXETINA | Ativo |
| 104971428 | CLORIDRATO DE FLUOXETINA | Ativo |
| 105730600 | CLORIDRATO DE FLUOXETINA | Ativo |
| 105830376 | CLORIDRATO DE FLUOXETINA | Ativo |
| 105830380 | CLORIDRATO DE FLUOXETINA | Ativo |
| 105830518 | CLORIDRATO DE FLUOXETINA | Ativo |
| 109170103 | CLORIDRATO DE FLUOXETINA | Ativo |
| 117170077 | CLORIDRATO DE FLUOXETINA | Ativo |
| 135690598 | DAFORIN | Ativo |
| 151670043 | CLORIDRATO DE FLUOXETINA | Ativo |
| 154230340 | CLORIDRATO DE FLUOXETINA | Ativo |
| 155370065 | CLORIDRATO DE FLUOXETINA | Ativo |
| 156510014 | ZYFLOXIN | Ativo |
| 167730280 | CLORIDRATO DE FLUOXETINA | Ativo |
| 170420027 | CLORIDRATO DE FLUOXETINA | Cancelado |

Os dados contêm apenas parte dos registros; a lista pode estar incompleta.

<!-- licenses:end -->

A lista de registros pode estar incompleta: há pelo menos 20 registros, e os dados compilados mostram 19 válidos e 1 cancelado.

<!-- review:begin br-lf-20261225-fluoxetine_hydrochloride-1 -->

## Resumo dos fatos dos registros no Brasil

Esta tabela é gerada pelo programa a partir dos dados abertos de medicamentos da ANVISA usados neste relatório. Os dados de Fluoxetine Hydrochloride têm 20 registros: 19 vigente(s) e 1 cancelado(s). Os números da tabela contam apenas os registros vigentes, e o texto da coluna de itens é transcrito da ANVISA, sem tradução.

| Categoria | Item (como consta na ANVISA) | Registros vigentes |
|------|------|------|
| Classe terapêutica | ANTIDEPRESSIVOS | 19 |

Fonte: dados abertos de medicamentos da ANVISA, conforme os dados usados neste relatório; contagem sobre 19 registros vigentes. O programa recalcula esta tabela sempre que os dados de registro mudam. Consultado em 2026-12-25.

<!-- review:end br-lf-20261225-fluoxetine_hydrochloride-1 -->

## Considerações de Segurança

Consulte a bula para informações de segurança.

## Conclusão e Próximos Passos

**Decisão: Hold**

**Justificativa:**
Não há ensaios clínicos nem estudos que avaliem a fluoxetina diretamente no transtorno de personalidade paranoide, e a pontuação alta é compartilhada por doenças semelhantes, o que indica um artefato de classe do modelo. O nível de evidência é L5.

**Para prosseguir, é necessário:**
- Estudos clínicos ou observacionais que avaliem a fluoxetina especificamente no transtorno de personalidade paranoide
- Dados de mecanismo de ação consultados em fontes confiáveis (por exemplo, DrugBank)
- Advertências e contraindicações da bula brasileira, atualmente ausentes (bloqueante para a triagem de segurança)
- Avaliação do risco em pacientes com características psicóticas ou paranoides, antes de qualquer estudo exploratório

<!-- review:begin log -->

## Registro de verificação

Abaixo está o registro de verificação desta página: afirmações conferidas com os dados oficiais de registro (dados abertos de medicamentos da ANVISA). As correções se limitam a fatos básicos; as previsões do modelo, os níveis de evidência e as conclusões não foram reescritos. A frase que dizia não haver dados sobre o mecanismo de ação foi substituída por um trecho da bula oficial ou da base de dados citada (com tradução não oficial).

| Data da verificação | Item | Ação | Fonte |
|------|------|------|------|
| 2026-12-21 | Frase “não há dados sobre o mecanismo de ação” substituída por trecho da bula dos EUA | Frase sobre a falta de dados do mecanismo de ação substituída por um trecho com fonte | [DailyMed: fluoxetine prescribing information, Unit Dose Solutions, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=6239d247-c1f6-0a6f-e063-6394a90a4b91) |
| 2026-12-25 | Resumo dos fatos dos registros da ANVISA no Brasil (contagem sobre 19 registros vigentes) | Seção com fontes acrescentada | [ANVISA — dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-12-25 | Ensaios registrados no Brasil: 8 (selecionados no ClinicalTrials.gov pelo país do centro de pesquisa) | Seção com fontes acrescentada | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Aviso de isenção de responsabilidade

Este conteúdo é apenas para fins de pesquisa e não constitui aconselhamento médico.
É necessária validação clínica antes de qualquer aplicação clínica.

---


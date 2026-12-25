---
layout: default
title: Nepafenaco
parent: Apenas Predição do Modelo (L5)
nav_order: 653
evidence_level: L5
indication_count: 10
drugbank_id: DB06802
monitor_inn: "Nepafenac"
predicted_indications: ["eye disease", "optic papillitis", "hypotrichosis simplex of the scalp", "seborrheic keratosis", "von Hippel anomaly", "congenital hypotrichosis milia", "mcpherson robertson cammarano syndrome", "lagophthalmos", "vulvar inverted follicular keratosis", "vitreous detachment"]
last_modified_at: 2026-12-22
description: "Nepafenaco: nova indicação prevista, doença ocular (eye disease) (nível de evidência L5). No Brasil, registros na ANVISA: 2 (ativos: 1)"
---

# Nepafenaco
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

## Nepafenaco: doença ocular (eye disease)
{: .text-alpha }

## Resumo em Uma Frase

Nepafenaco é um anti-inflamatório não esteroide de uso oftálmico (pró-fármaco convertido em anfenaco, inibidor de COX-1 e COX-2), comercializado no Brasil sob o nome NEVANAC.
O modelo TxGNN prevê que pode ser eficaz para **doença ocular (eye disease)**, uma categoria ampla, com **39 ensaios clínicos** e **20 publicações** compilados nos dados desta direção.

## Visão Geral Rápida

| Item | Conteúdo |
|------|------|
| Indicação Original | Não consta nos dados locais |
| Nova Indicação Prevista | doença ocular (eye disease) |
| Pontuação de Previsão TxGNN | 0.9985 |
| Nível de Evidência | L5 |
| Situação no Mercado Brasileiro | Comercializado (registros ativos: 1 de 2) |
| Número de Registros | 2 (ativos: 1) |
| Decisão Recomendada | Hold |

## Por que Esta Previsão é Razoável?

Segundo a seção “Mechanism of Action” da bula aprovada pela FDA dos EUA (Prescribing Information) para Nepafenaco (tradução não oficial): “Após a administração ocular tópica, o nepafenaco penetra na córnea e é convertido pelas hidrolases do tecido ocular em anfenaco, um AINE. Acredita-se que o nepafenaco e o anfenaco inibam a ação da prostaglandina H sintase (ciclo-oxigenase), uma enzima necessária para a produção de prostaglandinas.” Texto original em inglês: "After topical ocular dosing, nepafenac penetrates the cornea and is converted by ocular tissue hydrolases to amfenac, a NSAID. Nepafenac and amfenac are thought to inhibit the action of prostaglandin H synthase (cyclooxygenase), an enzyme required for prostaglandin production." ([DailyMed: Ilevro (nepafenac) prescribing information, Harrow Eye, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=10f411d3-a81e-074a-e063-6294a90ab547), versão de 2026-04-01; acessado em 2026-12-21). Segundo a literatura incluída, o nepafenaco é um pró-fármaco que penetra a córnea e é metabolizado em anfenaco, potente inibidor de ciclo-oxigenase (COX-1 e COX-2), bloqueando a síntese de prostaglandinas. Esse mecanismo é coerente com um efeito sobre inflamação e dor oculares.

A previsão "doença ocular" é muito genérica: abrange condições inflamatórias, pós-cirúrgicas e retinianas, nas quais há bastante uso e estudo do fármaco. Essa amplitude é justamente o problema: não se trata de uma doença específica e bem definida, o que impede associar os estudos a um desfecho único.

Os ensaios e publicações reunidos tratam principalmente de condições oculares específicas (inflamação e dor pós-cirurgia de catarata, edema macular cistoide, edema macular diabético). Nenhum estudo avalia "doença ocular" como entidade em si. Por isso, o nível de evidência foi limitado a L5, embora haja bastante atividade clínica na área.

## Evidências de Ensaios Clínicos

Foram compilados 39 ensaios; abaixo estão os 10 mais relevantes (priorizando Fase 3 concluídos).

| Número do Ensaio | Fase | Status | Participantes | Principais Achados |
|---------|------|------|------|---------|
| [NCT01109173](https://clinicaltrials.gov/study/NCT01109173) | Phase 3 | Concluído | 2120 | Segurança e eficácia de nepafenaco 0,3% na prevenção e tratamento de inflamação e dor após cirurgia de catarata |
| [NCT01872611](https://clinicaltrials.gov/study/NCT01872611) | Phase 3 | Concluído | 819 | Nepafenaco 0,3% vs veículo em diabéticos após cirurgia de catarata |
| [NCT01853072](https://clinicaltrials.gov/study/NCT01853072) | Phase 3 | Concluído | 881 | Mesmo desenho em diabéticos após catarata (estudo gêmeo) |
| [NCT03499873](https://clinicaltrials.gov/study/NCT03499873) | Phase 3 | Concluído | 448 | Bioequivalência clínica de nepafenaco 0,3% genérico vs Ilevro em dor e inflamação pós-catarata |
| [NCT00333255](https://clinicaltrials.gov/study/NCT00333255) | Phase 3 | Concluído | 267 | Nevanac 0,1% vs Acular LS em inflamação ocular associada à catarata |
| [NCT01426854](https://clinicaltrials.gov/study/NCT01426854) | Phase 3 | Concluído | 260 | Nepafenaco 0,1% vs placebo em chineses após catarata |
| [NCT00405730](https://clinicaltrials.gov/study/NCT00405730) | Phase 3 | Concluído | 227 | Nepafenaco 0,1% vs cetorolaco e placebo em inflamação e dor pós-catarata (Europa) |
| [NCT00332774](https://clinicaltrials.gov/study/NCT00332774) | Phase 3 | Concluído | 149 | Segurança de Nevanac 0,1% vs Acular LS 0,4% e veículo por 3 meses |
| [NCT00939276](https://clinicaltrials.gov/study/NCT00939276) | Phase 3 | Terminado | 175 | Nevanac em edema macular após catarata em retinopatia diabética |
| [NCT01318499](https://clinicaltrials.gov/study/NCT01318499) | Phase 2 | Concluído | 1342 | Nepafenaco 0,3% vs 0,1% e veículo em inflamação e dor pós-catarata |

## Evidências da Literatura

| PMID | Ano | Tipo | Periódico | Principais Achados |
|------|-----|------|------|---------|
| [28268098](https://pubmed.ncbi.nlm.nih.gov/28268098/) | 2017 | RCT (2 estudos Fase 3) | Ophthalmology | Eficácia e segurança de nepafenaco 0,3% uma vez ao dia vs veículo após catarata em diabéticos |
| [25686158](https://pubmed.ncbi.nlm.nih.gov/25686158/) | 2015 | Revisão sistemática | Cochrane Database Syst Rev | AINEs tópicos no edema macular cistoide diabético |
| [32199867](https://pubmed.ncbi.nlm.nih.gov/32199867/) | 2020 | Meta-análise | Ophthalmol Retina | AINEs tópicos para dor após injeções intravítreas |
| [34210237](https://pubmed.ncbi.nlm.nih.gov/34210237/) | 2022 | Revisão | Clin Exp Optom | Nepafenaco na cirurgia de catarata: alta penetração ocular, redução de inflamação, dor e edema macular, baixo perfil de efeitos adversos |
| [25725037](https://pubmed.ncbi.nlm.nih.gov/25725037/) | 2015 | Revisão | Ann Pharmacother | Comparação da eficácia de AINEs oftálmicos nas indicações comuns |
| [26502088](https://pubmed.ncbi.nlm.nih.gov/26502088/) | 2016 | Revisão | Dev Ophthalmol | Uso clínico de AINEs em doenças da retina |
| [34120417](https://pubmed.ncbi.nlm.nih.gov/34120417/) | 2021 | Estudo comparativo | Korean J Ophthalmol | Nepafenaco 0,1% vs prednisolona 1% no pós-operatório de catarata microincisional |
| [12506103](https://pubmed.ncbi.nlm.nih.gov/12506103/) | 2003 | Pré-clínico | Invest Ophthalmol Vis Sci | Nepafenaco tópico inibiu neovascularização ocular em três modelos murinos |
| [17964407](https://pubmed.ncbi.nlm.nih.gov/17964407/) | 2007 | Relato de caso | J Cataract Refract Surg | Perfuração/derretimento corneano associado ao nepafenaco em paciente com doença do enxerto contra hospedeiro |
| [29988879](https://pubmed.ncbi.nlm.nih.gov/29988879/) | 2018 | Relato de caso | Turk J Ophthalmol | Urticária alérgica após uso de nepafenaco oftálmico |

<!-- review:begin br-lt-20261225-nepafenaco-1 -->

## Ensaios clínicos registrados no Brasil

Esta tabela lista os ensaios clínicos intervencionais registrados no ClinicalTrials.gov que indicam Nepafenaco como intervenção estudada e que têm pelo menos um centro de pesquisa no Brasil. Ela não é a mesma coisa que a seção “Evidências de Ensaios Clínicos” desta página: aquela seção trata dos ensaios das indicações previstas pelo modelo, sem filtro de país, enquanto esta tabela responde se o medicamento tem ensaios registrados no Brasil. Os títulos dos ensaios e os nomes dos centros são transcritos do registro e não foram traduzidos. O registro de um ensaio não é evidência de que o medicamento funcione para aquela indicação e não altera o nível de evidência nem a recomendação desta página.

| Número de registro | Título do ensaio | Fase | Situação | Participantes | Centro de pesquisa no Brasil | Período |
|------|------|------|------|------|------|------|
| [NCT02084576](https://clinicaltrials.gov/study/NCT02084576) | Anti-inflammatory Efficacy for Prophylaxis of Cystoid Macular Edema (CME) After Phacoemulsification | Phase 4 | Completed | 40 | Hospital Oftalmologico de Brasília | 2013-08 – 2014-02 |
| [NCT00865540](https://clinicaltrials.gov/study/NCT00865540) | Effect of Anti-inflammatory Topical Prednisolone, Nepafenac and Ketorolac in Intra-operative Mydriasis in Facetectomies | Phase 4 | Unknown | 30 | Clínica Oftalmológica Zona Sul | 2009-03 – 2011-08 |
| [NCT00780780](https://clinicaltrials.gov/study/NCT00780780) | Efficacy Study of Triamcinolone Associated With Nepafenac for Treatment of Diabetic Macular Edema | Phase 3 | Completed | 40 | Federal University of Sao Paulo - Dept. of Ophthalmology / Vision Institute | 2007-07 – 2012-10 |

Fonte: ClinicalTrials.gov (filtro AREA[LocationCountry]Brazil AND AREA[StudyType]INTERVENTIONAL); 3 registros encontrados, 3 exibidos, em ordem de fase e número de participantes. Consultado em 2026-12-25.

<!-- review:end br-lt-20261225-nepafenaco-1 -->

## Informações de Comercialização no Brasil

<!-- licenses:begin -->

| Registro | Produto | Empresa detentora | Situação |
|------|------|------|------|
| 100681105 | NEVANAC | NOVARTIS BIOCIENCIAS S.A | Ativo |
| 100230267 | NEVANAC | ALCON LABORATÓRIOS DO BRASIL LTDA. | Cancelado |

<!-- licenses:end -->

<!-- review:begin br-lf-20261225-nepafenaco-1 -->

## Resumo dos fatos dos registros no Brasil

Esta tabela é gerada pelo programa a partir dos dados abertos de medicamentos da ANVISA usados neste relatório. Os dados de Nepafenaco têm 2 registros: 1 vigente(s) e 1 cancelado(s). Os números da tabela contam apenas os registros vigentes, e o texto da coluna de itens é transcrito da ANVISA, sem tradução.

| Categoria | Item (como consta na ANVISA) | Registros vigentes |
|------|------|------|
| Classe terapêutica | ANTINFLAMATORIOS | 1 |
| Categoria regulatória | Novo | 1 |
| Composição | Monofármaco | 1 |
| Empresa detentora | 56994502000130 - NOVARTIS BIOCIENCIAS S.A | 1 |

Fonte: dados abertos de medicamentos da ANVISA, conforme os dados usados neste relatório; contagem sobre 1 registro vigente. O programa recalcula esta tabela sempre que os dados de registro mudam. Consultado em 2026-12-25.

<!-- review:end br-lf-20261225-nepafenaco-1 -->

## Considerações de Segurança

Os dados compilados não trazem advertências, contraindicações nem interações medicamentosas registradas. Consulte a bula para informações de segurança.

Na literatura compilada, há relatos de caso de perfuração/derretimento corneano (em paciente com doença do enxerto contra hospedeiro) e de urticária alérgica associados ao nepafenaco.

## Conclusão e Próximos Passos

**Decisão: Hold**

**Justificativa:**
- "Doença ocular" é uma previsão ampla demais, e nenhum estudo avalia essa categoria como entidade em si, por isso o nível de evidência é L5. O volume de ensaios do nepafenaco em condições oculares específicas é grande, mas esses estudos descrevem usos específicos e não sustentam, por si, uma nova indicação definida.

**Para prosseguir, é necessário:**
- Definir uma doença ocular específica e bem delimitada como alvo de reposicionamento (por exemplo, edema macular), em vez da categoria genérica.
- Obter o texto de indicação aprovada nas bulas da ANVISA e os dados de advertências e contraindicações.
- Completar os dados de mecanismo de ação (MOA) a partir do DrugBank.
- Revisar os ensaios compilados com classificação de relevância formal para identificar estudos que atendam diretamente à indicação escolhida.

<!-- review:begin log -->

## Registro de verificação

Abaixo está o registro de verificação desta página: afirmações conferidas com os dados oficiais de registro (dados abertos de medicamentos da ANVISA). As correções se limitam a fatos básicos; as previsões do modelo, os níveis de evidência e as conclusões não foram reescritos. A frase que dizia não haver dados sobre o mecanismo de ação foi substituída por um trecho da bula oficial ou da base de dados citada (com tradução não oficial).

| Data da verificação | Item | Ação | Fonte |
|------|------|------|------|
| 2026-12-21 | Frase “não há dados sobre o mecanismo de ação” substituída por trecho da bula dos EUA | Frase sobre a falta de dados do mecanismo de ação substituída por um trecho com fonte | [DailyMed: Ilevro (nepafenac) prescribing information, Harrow Eye, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=10f411d3-a81e-074a-e063-6294a90ab547) |
| 2026-12-25 | Resumo dos fatos dos registros da ANVISA no Brasil (contagem sobre 1 registro vigente) | Seção com fontes acrescentada | [ANVISA — dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-12-25 | Ensaios registrados no Brasil: 3 (selecionados no ClinicalTrials.gov pelo país do centro de pesquisa) | Seção com fontes acrescentada | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Aviso de isenção de responsabilidade

Este conteúdo é apenas para fins de pesquisa e não constitui aconselhamento médico.
É necessária validação clínica antes de qualquer aplicação clínica.

---


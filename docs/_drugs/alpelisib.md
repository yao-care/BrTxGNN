---
layout: default
title: Alpelisib
parent: Apenas Predição do Modelo (L5)
nav_order: 42
evidence_level: L5
indication_count: 1
last_modified_at: 2026-11-24
description: "Alpelisib: nova indicação prevista, Hipertensão Pulmonar (Pulmonary Hypertension) (nível de evidência L5). Indicação original: Agentes antineoplásicos"
monitor_inn: "alpelisib"
predicted_indications: ["pulmonary hypertension"]
---

# Alpelisib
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

## Alpelisibe: De agente antineoplásico a hipertensão pulmonar
{: .text-alpha }

## Resumo em Uma Frase

Alpelisibe (marca PIQRAY nos dados da ANVISA) foi originalmente registrado na ANVISA como agente antineoplásico.
O modelo TxGNN prevê que pode ser eficaz para **Hipertensão Pulmonar (Pulmonary Hypertension)**, mas atualmente há **0 ensaios clínicos** e apenas **1 publicação**, que é um relato de caso de evento adverso pulmonar (e não de benefício), associada a esta previsão.

<!-- review:begin br-lic-20261201s-alpelisib-1 -->

> **Correção de verificação (2026-12-01)**: Texto original: “(comercializado como PIQRAY)” Removidos números ou situação fixos dos registros (revisão de 2026-12-01): mudam com os dados semanais da ANVISA; os números e a situação atualizados estão no resumo rápido e na tabela de registros da seção de comercialização. Fonte: [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv).

<!-- review:end br-lic-20261201s-alpelisib-1 -->

## Visão Geral Rápida

| Item | Conteúdo |
|------|------|
| Indicação Original | Agentes antineoplásicos |
| Nova Indicação Prevista | Hipertensão Pulmonar (Pulmonary Hypertension) |
| Pontuação de Previsão TxGNN | 0,9903 |
| Nível de Evidência | L5 |
| Situação no Mercado Brasileiro | Comercializado (registros ativos: 1 de 1) |
| Número de Registros | 1 (ativos: 1) |
| Decisão Recomendada | Hold |

## Por que Esta Previsão é Razoável?

Segundo a seção “Mechanism of Action” da bula aprovada pela FDA dos EUA (Prescribing Information) para Alpelisib (tradução não oficial): “O alpelisibe é um inibidor da fosfatidilinositol-3-quinase (PI3K) com atividade inibitória predominantemente contra a PI3Kα. Mutações de ganho de função no gene que codifica a subunidade α catalítica da PI3K (PIK3CA) levam à ativação da PI3Kα e da sinalização de Akt, à transformação celular e à geração de tumores em modelos in vitro e in vivo.” Texto original em inglês: "Alpelisib is an inhibitor of phosphatidylinositol-3-kinase (PI3K) with inhibitory activity predominantly against PI3Kα. Gain-of-function mutations in the gene encoding the catalytic α-subunit of PI3K (PIK3CA) lead to activation of PI3Kα and Akt-signaling, cellular transformation and the generation of tumors in in vitro and in vivo models." ([DailyMed: Piqray (alpelisib) prescribing information, Novartis Pharmaceuticals Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b20b4e18-7a4b-4500-a08f-06c6dab0ee5b), versão de 2026-10-28; acessado em 2026-11-19). Sabe-se que o alpelisibe é um inibidor da PI3K alfa usado em oncologia, e sua indicação original é a de agente antineoplásico. A relação com a hipertensão pulmonar é, no momento, apenas uma previsão computacional.

Em teoria, a via PI3K/Akt/mTOR está implicada no remodelamento vascular pulmonar, em particular na proliferação das células musculares lisas das artérias pulmonares. Por isso, inibir a PI3K alfa poderia, em princípio, ser relevante para a doença. Trata-se, porém, de uma hipótese biológica, não de um mecanismo estabelecido pelos dados disponíveis.

É importante ter cautela: a única publicação encontrada descreve **doença pulmonar intersticial induzida por alpelisibe** em uma paciente com câncer de mama avançado. Isso é um sinal de dano pulmonar, não de eficácia em hipertensão pulmonar. A pontuação alta do TxGNN (0,9903) não deve ser interpretada como suporte ao reposicionamento sem validação pré-clínica e clínica independente.

## Evidências da Literatura

| PMID | Ano | Tipo | Periódico | Principais Achados |
|------|-----|------|------|---------|
| [35730191](https://pubmed.ncbi.nlm.nih.gov/35730191/) | 2023 | Relato de caso | J Oncol Pharm Pract | Doença pulmonar intersticial induzida por alpelisibe em paciente com câncer de mama avançado (evento adverso, não evidência de eficácia) |

<!-- review:begin br-lt-20261225-alpelisib-1 -->

## Ensaios clínicos registrados no Brasil

Esta tabela lista os ensaios clínicos intervencionais registrados no ClinicalTrials.gov que indicam Alpelisib como intervenção estudada e que têm pelo menos um centro de pesquisa no Brasil. Ela não é a mesma coisa que a seção “Evidências de Ensaios Clínicos” desta página: aquela seção trata dos ensaios das indicações previstas pelo modelo, sem filtro de país, enquanto esta tabela responde se o medicamento tem ensaios registrados no Brasil. Os títulos dos ensaios e os nomes dos centros são transcritos do registro e não foram traduzidos. O registro de um ensaio não é evidência de que o medicamento funcione para aquela indicação e não altera o nível de evidência nem a recomendação desta página.

| Número de registro | Título do ensaio | Fase | Situação | Participantes | Centro de pesquisa no Brasil | Período |
|------|------|------|------|------|------|------|
| [NCT05501886](https://clinicaltrials.gov/study/NCT05501886) | Gedatolisib Plus Fulvestrant With or Without Palbociclib vs Standard-of-Care for the Treatment of Patients With Advanced or Metastatic HR+/HER2- Breas… | Phase 3 | Active Not Recruiting | 701 | Oncology Treatment Center · Catarina Clinical Research · Pronutrir e mais 6 | 2022-12-08 – 2026-12-31 |
| [NCT02437318](https://clinicaltrials.gov/study/NCT02437318) | Study Assessing the Efficacy and Safety of Alpelisib Plus Fulvestrant in Men and Postmenopausal Women With Advanced Breast Cancer Which Progressed on… | Phase 3 | Completed | 572 | Novartis Investigative Site | 2015-07-23 – 2023-06-09 |
| [NCT05646862](https://clinicaltrials.gov/study/NCT05646862) | A Study Evaluating the Efficacy and Safety of Inavolisib Plus Fulvestrant Compared With Alpelisib Plus Fulvestrant in Participants With HR-Positive, H… | Phase 3 | Recruiting | 420 | Hospital da Bahia · Instituto D?Or de Pesquisa e Ensino ? Hospital DF STAR · NUPEC e mais 9 | 2023-06-07 – 2029-03-30 |
| [NCT04729387](https://clinicaltrials.gov/study/NCT04729387) | Alpelisib Plus Olaparib in Platinum-resistant/Refractory, High-grade Serous Ovarian Cancer, With no Germline BRCA Mutation Detected | Phase 3 | Terminated | 358 | Novartis Investigative Site | 2021-07-22 – 2026-01-19 |
| [NCT04251533](https://clinicaltrials.gov/study/NCT04251533) | Study Assessing the Efficacy and Safety of Alpelisib + Nab-paclitaxel in Subjects With Advanced TNBC Who Carry Either a PIK3CA Mutation or Have PTEN L… | Phase 3 | Terminated | 137 | Novartis Investigative Site | 2020-06-08 – 2026-02-05 |
| [NCT05563220](https://clinicaltrials.gov/study/NCT05563220) | Open-Label Umbrella Study To Evaluate Safety And Efficacy Of Elacestrant In Various Combination In Participants With Metastatic Breast Cancer | Phase 1/2 | Recruiting | 370 | ACCG - Hospital Araujo Jorge · Clinica Neoplasias Litoral · Hospital Sao Lucas da PUCRS e mais 2 | 2023-01-24 – 2028-12-28 |
| [NCT01923168](https://clinicaltrials.gov/study/NCT01923168) | Study of Letrozole With or Without BYL719 or Buparlisib, for the Neoadjuvant Treatment of Postmenopausal Women | Phase 2 | Completed | 340 | Novartis Investigative Site | 2014-03-11 – 2017-07-08 |

Fonte: ClinicalTrials.gov (filtro AREA[LocationCountry]Brazil AND AREA[StudyType]INTERVENTIONAL); 7 registros encontrados, 7 exibidos, em ordem de fase e número de participantes. Consultado em 2026-12-25.

<!-- review:end br-lt-20261225-alpelisib-1 -->

## Informações de Comercialização no Brasil

<!-- licenses:begin -->

| Registro | Produto | Empresa detentora | Situação |
|------|------|------|------|
| 100681165 | PIQRAY | NOVARTIS BIOCIENCIAS S.A | Ativo |

<!-- licenses:end -->

## Citotoxicidade

| Item | Conteúdo |
|------|------|
| Classificação de Citotoxicidade | Terapia alvo (inibidor da PI3K alfa) |
| Risco de Mielossupressão | Consulte as advertências e precauções na bula |
| Classificação de Emetogenicidade | Consulte as advertências e precauções na bula |
| Itens de Monitoramento | Consulte as advertências e precauções na bula |
| Proteção no Manuseio | Consulte as advertências e precauções na bula |

<!-- review:begin br-lf-20261225-alpelisib-1 -->

## Resumo dos fatos dos registros no Brasil

Esta tabela é gerada pelo programa a partir dos dados abertos de medicamentos da ANVISA usados neste relatório. Os dados de Alpelisib têm 1 registro: 1 vigente(s) e 0 cancelado(s). Os números da tabela contam apenas os registros vigentes, e o texto da coluna de itens é transcrito da ANVISA, sem tradução.

| Categoria | Item (como consta na ANVISA) | Registros vigentes |
|------|------|------|
| Classe terapêutica | AGENTES ANTINEOPLÁSICOS | 1 |
| Categoria regulatória | Novo | 1 |
| Composição | Monofármaco | 1 |
| Empresa detentora | 56994502000130 - NOVARTIS BIOCIENCIAS S.A | 1 |

Fonte: dados abertos de medicamentos da ANVISA, conforme os dados usados neste relatório; contagem sobre 1 registro vigente. O programa recalcula esta tabela sempre que os dados de registro mudam. Consultado em 2026-12-25.

<!-- review:end br-lf-20261225-alpelisib-1 -->

## Considerações de Segurança

- **Evento pulmonar relevante**: a literatura recuperada descreve doença pulmonar intersticial associada ao alpelisibe, o que é particularmente preocupante para uma indicação pulmonar.
- **Interações Medicamentosas**: foram identificadas 284 interações no total. As listadas, todas de gravidade moderada, incluem antidiabéticos (acarbose, metformina, pioglitazona, glimepirida, glipizida, alogliptina, canagliflozina, dapagliflozina, empagliflozina, ertugliflozina, albiglutida, dulaglutida, exenatida, acetohexamida, clorpropamida), além de alosetrona, bupropiona, dexametasona, dronabinol e fidaxomicina. Esse padrão é compatível com possível interferência no controle glicêmico.

Para advertências e contraindicações formais, consulte a bula.

## Conclusão e Próximos Passos

**Decisão: Hold**

**Justificativa:**
A previsão baseia-se apenas no modelo (nível L5), sem ensaios clínicos, e a única publicação relatada aponta para toxicidade pulmonar, não para benefício.

<!-- review:begin br-lic-20261106-alpelisib-1 -->

> **Correção de verificação (2026-11-06)**: Texto original: “A previsão baseia-se apenas no modelo (nível L5), sem ensaios clínicos, e a única publicação relatada aponta para toxicidade pulmonar, não para benefício. Além disso, o único registro no Brasil está cancelado.” Removido: a afirmação de que os registros estariam cancelados, vencidos ou inválidos não correspondia aos dados de registro (dados abertos de medicamentos da ANVISA, em 2026-11-06). Os números atualizados de registros estão no resumo rápido e nas informações de comercialização. Fonte: [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv).

<!-- review:end br-lic-20261106-alpelisib-1 -->

**Para prosseguir, é necessário:**
- Obter e analisar a bula da ANVISA (advertências e contraindicações), pois a ausência desses dados impede a triagem de segurança
- Complementar os dados do mecanismo de ação (por exemplo, via DrugBank)
- Realizar estudos pré-clínicos em modelos de hipertensão pulmonar, avaliando o balanço entre efeito antiproliferativo vascular e toxicidade pulmonar (doença intersticial)
- Revisar a literatura de forma sistemática em busca de evidências de eficácia, não apenas de eventos adversos
- Esclarecer a situação regulatória atual do alpelisibe no Brasil

<!-- review:begin log -->

## Registro de verificação

Abaixo está o registro de verificação desta página: afirmações conferidas com os dados oficiais de registro (dados abertos de medicamentos da ANVISA). As correções se limitam a fatos básicos; as previsões do modelo, os níveis de evidência e as conclusões não foram reescritos. A frase que dizia não haver dados sobre o mecanismo de ação foi substituída por um trecho da bula oficial ou da base de dados citada (com tradução não oficial).

| Data da verificação | Item | Ação | Fonte |
|------|------|------|------|
| 2026-11-06 | Removido: “Além disso, o único registro no Brasil está cancelado” | Corrigido (revisado em 2026-11-24; versão anterior guardada no registro) | [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-11-19 | Frase “não há dados sobre o mecanismo de ação” substituída por trecho da bula dos EUA | Frase sobre a falta de dados do mecanismo de ação substituída por um trecho com fonte | [DailyMed: Piqray (alpelisib) prescribing information, Novartis Pharmaceuticals Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b20b4e18-7a4b-4500-a08f-06c6dab0ee5b) |
| 2026-12-01 | „(comercializado como PIQRAY)“ → „(marca PIQRAY nos dados da ANVISA)“ | Corrigido | [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-12-25 | Resumo dos fatos dos registros da ANVISA no Brasil (contagem sobre 1 registro vigente) | Seção com fontes acrescentada | [ANVISA — dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-12-25 | Ensaios registrados no Brasil: 7 (selecionados no ClinicalTrials.gov pelo país do centro de pesquisa) | Seção com fontes acrescentada | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Aviso de isenção de responsabilidade

Este conteúdo é apenas para fins de pesquisa e não constitui aconselhamento médico.
É necessária validação clínica antes de qualquer aplicação clínica.

---


---
layout: default
title: Mycophenolate Sodium
parent: Apenas Predição do Modelo (L5)
nav_order: 646
evidence_level: L5
indication_count: 10
drugbank_id: DB01024
monitor_inn: "Mycophenolic acid"
predicted_indications: ["hemoglobinopathy", "migraine disorder", "migraine with brainstem aura", "partial deletion of the short arm of chromosome 16", "beta-thalassemia with other manifestations", "pyropoikilocytosis, hereditary", "hemolytic anemia due to glucophosphate isomerase deficiency", "pyruvate kinase deficiency of red cells", "rheumatoid arthritis", "antithrombin deficiency type 2"]
last_modified_at: 2026-12-22
description: "Mycophenolate Sodium: nova indicação prevista, hemoglobinopatia (hemoglobinopathy) (nível de evidência L5). Indicação original: AGENTE IMUNOSUPRESSOR"
---

# Mycophenolate Sodium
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

## Mycophenolate Sodium: hemoglobinopatia (hemoglobinopathy)
{: .text-alpha }

## Resumo em Uma Frase

O micofenolato de sódio é um imunossupressor com registro válido no Brasil. O modelo TxGNN prevê que ele pode ser útil para **hemoglobinopatia (hemoglobinopathy)**, mas as evidências são indiretas: há **1 ensaio clínico** (de outro medicamento, o basiliximabe) e **1 publicação** sobre o uso fora da bula de um fármaco relacionado (micofenolato de mofetila) em crianças com talassemia submetidas a transplante.

## Visão Geral Rápida

| Item | Conteúdo |
|------|------|
| Indicação Original | AGENTE IMUNOSUPRESSOR |
| Nova Indicação Prevista | hemoglobinopatia (hemoglobinopathy) |
| Pontuação de Previsão TxGNN | 0.9960 |
| Nível de Evidência | L5 |
| Situação no Mercado Brasileiro | Comercializado (registros ativos: 6 de 6) |
| Número de Registros | 6 (ativos: 6) |
| Decisão Recomendada | Hold |

## Por que Esta Previsão é Razoável?

Segundo a seção “Mechanism of Action” da bula aprovada pela FDA dos EUA (Prescribing Information) para Mycophenolate Sodium (tradução não oficial): “O ácido micofenólico (MPA), um imunossupressor, é um inibidor não competitivo (uncompetitive) e reversível da inosina monofosfato desidrogenase (IMPDH) e, portanto, inibe a via de novo da síntese de nucleotídeos de guanosina sem incorporação ao DNA. Os linfócitos T e B são criticamente dependentes, para sua proliferação, da síntese de novo de purinas, enquanto outros tipos celulares podem utilizar vias de salvamento.” Texto original em inglês: "Mycophenolic acid (MPA), an immunosuppressant, is an uncompetitive and reversible inhibitor of inosine monophosphate dehydrogenase (IMPDH), and therefore inhibits the de novo pathway of guanosine nucleotide synthesis without incorporation to DNA. T- and B-lymphocytes are critically dependent for their proliferation on de novo synthesis of purines, whereas other cell types can utilize salvage pathways." ([DailyMed: Myfortic (mycophenolic acid) prescribing information, Novartis Pharmaceuticals Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=eed26501-890d-4ff6-88e7-6dbea4726e53), versão de 2026-07-29; acessado em 2026-12-21). Pelo que se conhece da literatura compilada, o micofenolato (ácido micofenólico) inibe a enzima inosina monofosfato desidrogenase (IMPDH). Isso reduz os nucleotídeos de guanina e freia a multiplicação de linfócitos T e B.

A relação com as hemoglobinopatias é indireta. O fármaco não corrige o defeito da hemoglobina. Seu papel possível está no contexto do transplante de células-tronco hematopoéticas (por exemplo, em talassemia ou doença falciforme), em que a imunossupressão previne a doença do enxerto contra o hospedeiro (GVHD). A literatura compilada descreve ainda o uso fora da bula da forma mofetila em crianças com talassemia.

Assim, a previsão tem plausibilidade como terapia de suporte no transplante, e não como tratamento modificador da doença. Nenhum estudo citado avalia o micofenolato de sódio diretamente para hemoglobinopatia, e por isso o nível de evidência é L5, o máximo permitido nesta situação.

## Evidências de Ensaios Clínicos

| Número do Ensaio | Fase | Status | Participantes | Principais Achados |
|---------|------|------|------|---------|
| [NCT02342145](https://clinicaltrials.gov/study/NCT02342145) | Phase 4 | Concluído | 205 | Avalia o basiliximabe (não o micofenolato) na prevenção da GVHD aguda em transplante alogênico de células-tronco de doadores não aparentados em talassemia maior. Serve apenas de contexto do cenário de profilaxia. |

## Evidências da Literatura

| PMID | Ano | Tipo | Periódico | Principais Achados |
|------|-----|------|------|---------|
| [39891881](https://pubmed.ncbi.nlm.nih.gov/39891881/) | 2025 | Revisão | European Journal of Drug Metabolism and Pharmacokinetics | Modelo farmacocinético populacional e simulação de doses de micofenolato de mofetila fora da bula em crianças com talassemia submetidas a transplante, para prevenção da GVHD. Trata de dosagem, não de eficácia clínica. |

<!-- review:begin br-lt-20261225-mycophenolate_sodium-1 -->

## Ensaios clínicos registrados no Brasil

Esta tabela lista os ensaios clínicos intervencionais registrados no ClinicalTrials.gov que indicam Mycophenolate Sodium como intervenção estudada e que têm pelo menos um centro de pesquisa no Brasil. Ela não é a mesma coisa que a seção “Evidências de Ensaios Clínicos” desta página: aquela seção trata dos ensaios das indicações previstas pelo modelo, sem filtro de país, enquanto esta tabela responde se o medicamento tem ensaios registrados no Brasil. Os títulos dos ensaios e os nomes dos centros são transcritos do registro e não foram traduzidos. O registro de um ensaio não é evidência de que o medicamento funcione para aquela indicação e não altera o nível de evidência nem a recomendação desta página.

| Número de registro | Título do ensaio | Fase | Situação | Participantes | Centro de pesquisa no Brasil | Período |
|------|------|------|------|------|------|------|
| [NCT03468478](https://clinicaltrials.gov/study/NCT03468478) | Comparison of the Efficacy and Safety of Sirolimus Versus Everolimus Versus Mycophenolate in Kidney Transplantation | Phase 4 | Completed | 1209 | Hospital do Rim | 2017-06-18 – 2021-08-23 |
| [NCT01822483](https://clinicaltrials.gov/study/NCT01822483) | A Prospective Study to Investigate Mycophenolic Acid (MPA) Exposure Through Area Under the Curve (AUC) in Renal Transplants Recipients Treated With My… | Phase 4 | Completed | 100 | Irmandade Da Santa Casa de Misericórdia de Porto Alegre | 2013-04 – 2015-03 |
| [NCT01064791](https://clinicaltrials.gov/study/NCT01064791) | Efficacy, Safety, Tolerability, and Pharmacokinetics of Sotrastaurin Combined With Tacrolimus vs. a Mycophenolic Acid-tacrolimus Regimen in Renal Tran… | Phase 2 | Completed | 298 | Novartis Investigative Site | 2009-12 – 2012-08 |
| [NCT02550652](https://clinicaltrials.gov/study/NCT02550652) | A Study to Evaluate the Safety and Efficacy of Obinutuzumab Compared With Placebo in Participants With Lupus Nephritis (LN) | Phase 2 | Completed | 126 | Ser Servicos Especializados Em Reumatologia · Hospital das Clinicas - UFMG · Centro Mineiro de Pesquisa - CMIP e mais 3 | 2015-11-13 – 2023-08-02 |

Fonte: ClinicalTrials.gov (filtro AREA[LocationCountry]Brazil AND AREA[StudyType]INTERVENTIONAL); 4 registros encontrados, 4 exibidos, em ordem de fase e número de participantes. Consultado em 2026-12-25.

<!-- review:end br-lt-20261225-mycophenolate_sodium-1 -->

## Informações de Comercialização no Brasil

<!-- licenses:begin -->

| Registro | Produto | Situação |
|------|------|------|
| 100680897 | MYFORTIC | Ativo |
| 102351131 | MICOFENOLATO DE SÓDIO | Ativo |
| 102980544 | MICOFENOLATO DE SÓDIO | Ativo |
| 112080082 | MICOFENOLATO DE SODIO | Ativo |
| 155370043 | MICOFENOLATO DE SÓDIO | Ativo |
| 198830006 | MICOFENOLATO DE SÓDIO | Ativo |

<!-- licenses:end -->

<!-- review:begin br-lf-20261225-mycophenolate_sodium-1 -->

## Resumo dos fatos dos registros no Brasil

Esta tabela é gerada pelo programa a partir dos dados abertos de medicamentos da ANVISA usados neste relatório. Os dados de Mycophenolate Sodium têm 6 registros: 6 vigente(s) e 0 cancelado(s). Os números da tabela contam apenas os registros vigentes, e o texto da coluna de itens é transcrito da ANVISA, sem tradução.

| Categoria | Item (como consta na ANVISA) | Registros vigentes |
|------|------|------|
| Classe terapêutica | AGENTE IMUNOSUPRESSOR | 6 |

Fonte: dados abertos de medicamentos da ANVISA, conforme os dados usados neste relatório; contagem sobre 6 registros vigentes. O programa recalcula esta tabela sempre que os dados de registro mudam. Consultado em 2026-12-25.

<!-- review:end br-lf-20261225-mycophenolate_sodium-1 -->

## Considerações de Segurança

Consulte a bula para informações de segurança. Os dados compilados não trazem advertências, contraindicações nem interações medicamentosas registradas.

## Conclusão e Próximos Passos

**Decisão: Hold**

**Justificativa:**
A previsão tem pontuação alta, mas nenhum estudo avalia o micofenolato de sódio diretamente em hemoglobinopatia. O único ensaio estuda outro fármaco, e a única publicação trata da dosagem de um fármaco relacionado em crianças com talassemia. Faltam também dados de segurança da bula.

**Para prosseguir, é necessário:**
- Obter e analisar a bula na ANVISA (advertências e contraindicações).
- Completar os dados de mecanismo de ação.
- Buscar estudos que avaliem diretamente o micofenolato na profilaxia da GVHD em transplante por hemoglobinopatias.
- Definir se o objetivo é uso como suporte ao transplante, e não como terapia da doença de base.

<!-- review:begin log -->

## Registro de verificação

Abaixo está o registro de verificação desta página: afirmações conferidas com os dados oficiais de registro (dados abertos de medicamentos da ANVISA). As correções se limitam a fatos básicos; as previsões do modelo, os níveis de evidência e as conclusões não foram reescritos. A frase que dizia não haver dados sobre o mecanismo de ação foi substituída por um trecho da bula oficial ou da base de dados citada (com tradução não oficial).

| Data da verificação | Item | Ação | Fonte |
|------|------|------|------|
| 2026-12-21 | Frase “não há dados sobre o mecanismo de ação” substituída por trecho da bula dos EUA | Frase sobre a falta de dados do mecanismo de ação substituída por um trecho com fonte | [DailyMed: Myfortic (mycophenolic acid) prescribing information, Novartis Pharmaceuticals Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=eed26501-890d-4ff6-88e7-6dbea4726e53) |
| 2026-12-25 | Resumo dos fatos dos registros da ANVISA no Brasil (contagem sobre 6 registros vigentes) | Seção com fontes acrescentada | [ANVISA — dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-12-25 | Ensaios registrados no Brasil: 4 (selecionados no ClinicalTrials.gov pelo país do centro de pesquisa) | Seção com fontes acrescentada | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Aviso de isenção de responsabilidade

Este conteúdo é apenas para fins de pesquisa e não constitui aconselhamento médico.
É necessária validação clínica antes de qualquer aplicação clínica.

---


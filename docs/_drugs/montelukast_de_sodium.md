---
layout: default
title: Montelukast De Sodium
parent: Evidência Alta (L1-L2)
nav_order: 640
evidence_level: L2
indication_count: 2
drugbank_id: DB00471
monitor_inn: "Montelukast"
predicted_indications: ["bronchitis", "atopic eczema"]
last_modified_at: 2026-12-22
description: "Montelukast De Sodium: nova indicação prevista, Bronquite (bronchitis) (nível de evidência L2). Indicação original: ANTIASMATICOS"
---

# Montelukast De Sodium
{: .fs-9 }

Nível de evidência: **L2** | Indicações previstas: **2** 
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

## Montelukast De Sodium: Bronquite (bronchitis)
{: .text-alpha }

## Resumo em Uma Frase

Montelucaste de sódio é um antiasmático. O modelo TxGNN prevê que pode ser eficaz para **Bronquite (bronchitis)**, com **16 ensaios clínicos** e **22 publicações** recuperados para esta direção. Parte desse material trata de condições relacionadas (bronquiolite, bronquiolite obliterante), e não da bronquite propriamente dita.

## Visão Geral Rápida

| Item | Conteúdo |
|------|------|
| Indicação Original | ANTIASMATICOS |
| Nova Indicação Prevista | Bronquite (bronchitis) |
| Pontuação de Previsão TxGNN | 0.9995 |
| Nível de Evidência | L2 |
| Situação no Mercado Brasileiro | Comercializado (registros ativos: pelo menos 18) |
| Número de Registros | pelo menos 20 |
| Decisão Recomendada | Proceed with Guardrails |

## Por que Esta Previsão é Razoável?

Segundo a seção “Mechanism of Action” da bula aprovada pela FDA dos EUA (Prescribing Information) para Montelukast De Sodium (tradução não oficial): “Os cisteinil leucotrienos (LTC 4, LTD 4, LTE 4 ) são produtos do metabolismo do ácido araquidônico e são liberados de várias células, incluindo mastócitos e eosinófilos. Esses eicosanoides ligam-se aos receptores de cisteinil leucotrienos (CysLT). […] O montelucaste é um composto ativo por via oral que se liga com alta afinidade e seletividade ao receptor CysLT 1 (em preferência a outros receptores das vias aéreas farmacologicamente importantes, como o receptor prostanoide, colinérgico ou β-adrenérgico).” Texto original em inglês: "The cysteinyl leukotrienes (LTC 4, LTD 4, LTE 4 ) are products of arachidonic acid metabolism and are released from various cells, including mast cells and eosinophils. These eicosanoids bind to cysteinyl leukotriene (CysLT) receptors. […] Montelukast is an orally active compound that binds with high affinity and selectivity to the CysLT 1 receptor (in preference to other pharmacologically important airway receptors, such as the prostanoid, cholinergic, or β-adrenergic receptor)." ([DailyMed: Singulair (montelukast sodium) prescribing information, Organon LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=482dcc92-b47f-4ea6-854a-f5ac2aea7842), versão de 2026-10-19; acessado em 2026-12-21). Pela farmacologia conhecida, o montelucaste é um antagonista do receptor CysLT1. Os cisteinil-leucotrienos participam da inflamação das vias aéreas, da broncoconstrição, da secreção de muco e do recrutamento de eosinófilos.

Esses processos também ocorrem na bronquiolite viral, na sibilância pós-bronquiolite e na bronquite obstrutiva recorrente. Bloquear o CysLT1 é, portanto, um caminho plausível para reduzir a inflamação e a sibilância. A pontuação elevada do TxGNN é coerente com essa lógica, mas continua sendo apenas uma previsão. O mecanismo aqui é inferido da farmacologia conhecida, não de dados fornecidos.

## Evidências de Ensaios Clínicos

Os ensaios abaixo são os mais relevantes entre os recuperados. Vários estudam condições próximas (bronquiolite, bronquiolite obliterante), não bronquite em sentido estrito.

| Número do Ensaio | Fase | Status | Participantes | Principais Achados |
|---------|------|------|------|---------|
| [NCT04613180](https://clinicaltrials.gov/study/NCT04613180) | Phase 4 | Desconhecido | 100 | Montelucaste no tratamento e na prevenção da bronquite obstrutiva recorrente em crianças de 1 a 7 anos; resultados não confirmados |
| [NCT01121016](https://clinicaltrials.gov/study/NCT01121016) | Phase 4 | Desconhecido | 63 | Montelucaste adicional à budesonida inalatória na bronquite eosinofílica não asmática, com desfecho de gravidade da tosse |
| [NCT00076973](https://clinicaltrials.gov/study/NCT00076973) | Phase 3 | Concluído | 1125 | Estudo randomizado, duplo-cego, com 2 doses vs placebo, para sintomas respiratórios da bronquiolite por VSR em crianças de 3 a 24 meses |
| [NCT01370187](https://clinicaltrials.gov/study/NCT01370187) | N/A | Concluído | 146 | Montelucaste na bronquiolite aguda e na sibilância pós-bronquiolite em lactentes de 3 a 12 meses |
| [NCT00863317](https://clinicaltrials.gov/study/NCT00863317) | N/A | Concluído | 141 | Montelucaste diário vs placebo na duração da doença aguda em lactentes com primeira bronquiolite viral |
| [NCT00524693](https://clinicaltrials.gov/study/NCT00524693) | N/A | Concluído | 51 | Montelucaste vs placebo na bronquiolite aguda por VSR, com avaliação clínica e de citocinas |
| [NCT01307462](https://clinicaltrials.gov/study/NCT01307462) | Phase 2 | Concluído | 36 | Fluticasona, azitromicina e montelucaste combinados na bronquiolite obliterante pós-transplante; não isola o efeito do montelucaste |
| [NCT01211509](https://clinicaltrials.gov/study/NCT01211509) | Phase 4 | Concluído | 30 | Montelucaste vs placebo na síndrome de bronquiolite obliterante após transplante de pulmão |
| [NCT00656058](https://clinicaltrials.gov/study/NCT00656058) | Phase 2 | Concluído | 25 | Montelucaste na bronquiolite obliterante após transplante de células-tronco |
| [NCT02479074](https://clinicaltrials.gov/study/NCT02479074) | Phase 4 | Concluído | 49 | Resposta de tosse crônica a montelucaste ou prednisolona conforme FeNO; relevância indireta |

## Evidências da Literatura

| PMID | Ano | Tipo | Periódico | Principais Achados |
|------|-----|------|------|---------|
| [25773054](https://pubmed.ncbi.nlm.nih.gov/25773054/) | 2015 | Revisão sistemática (Cochrane) | Cochrane Database Syst Rev | Inibidores de leucotrienos na bronquiolite em lactentes e crianças pequenas |
| [24118637](https://pubmed.ncbi.nlm.nih.gov/24118637/) | 2014 | Revisão sistemática | Pediatr Allergy Immunol | Eficácia do montelucaste na prevenção de sibilância pós-bronquiolite |
| [29704475](https://pubmed.ncbi.nlm.nih.gov/29704475/) | 2018 | Diretriz/painel de especialistas | Chest | Tosse crônica após bronquiolite viral aguda em crianças |
| [29624575](https://pubmed.ncbi.nlm.nih.gov/29624575/) | 2018 | RCT | PLoS One | Montelucaste na síndrome de bronquiolite obliterante após transplante de pulmão |
| [38485149](https://pubmed.ncbi.nlm.nih.gov/38485149/) | 2024 | Diretriz | Eur Respir J | Tratamento da doença do enxerto contra o hospedeiro pulmonar crônica em adultos |
| [38504551](https://pubmed.ncbi.nlm.nih.gov/38504551/) | 2024 | Revisão | Ther Adv Respir Dis | Potencial terapêutico do montelucaste na bronquiolite obliterante após transplante de pulmão e de células-tronco |
| [26483224](https://pubmed.ncbi.nlm.nih.gov/26483224/) | 2015 | Estudo clínico | Zhongguo Dang Dai Er Ke Za Zhi | Efeito do montelucaste nos níveis de leucotrieno B4 sérico e leucotrieno E4 urinário em lactentes com bronquiolite |
| [14766663](https://pubmed.ncbi.nlm.nih.gov/14766663/) | 2004 | Estudo clínico | Am J Respir Crit Care Med | Montelucaste na bronquiolite por VSR |
| [29308548](https://pubmed.ncbi.nlm.nih.gov/29308548/) | 2018 | Revisão | Indian J Pediatr | Manejo da sibilância pré-escolar recorrente, incluindo bronquiolite/bronquite |
| [40260446](https://pubmed.ncbi.nlm.nih.gov/40260446/) | 2025 | Relato de caso | Clin Case Rep | Bronquite plástica tipo 1 em criança de 23 meses |

<!-- review:begin br-lt-20261225-montelukast_de_sodium-1 -->

## Ensaios clínicos registrados no Brasil

Esta tabela lista os ensaios clínicos intervencionais registrados no ClinicalTrials.gov que indicam Montelukast De Sodium como intervenção estudada e que têm pelo menos um centro de pesquisa no Brasil. Ela não é a mesma coisa que a seção “Evidências de Ensaios Clínicos” desta página: aquela seção trata dos ensaios das indicações previstas pelo modelo, sem filtro de país, enquanto esta tabela responde se o medicamento tem ensaios registrados no Brasil. Os títulos dos ensaios e os nomes dos centros são transcritos do registro e não foram traduzidos. O registro de um ensaio não é evidência de que o medicamento funcione para aquela indicação e não altera o nível de evidência nem a recomendação desta página.

| Número de registro | Título do ensaio | Fase | Situação | Participantes | Centro de pesquisa no Brasil | Período |
|------|------|------|------|------|------|------|
| [NCT05405166](https://clinicaltrials.gov/study/NCT05405166) | SC Versus IV Isatuximab in Combination With Pomalidomide and Dexamethasone in RRMM | Phase 3 | Active Not Recruiting | 531 | Núcleo de Oncologia e Hematologia do Ceará- Site Number : 0760006 · MultiHemo - Recife - Rua Padre Carapuceiro- Site Number : 0760007 · CHN - Complexo Hospitalar de Niterói- Site Number : 0760008 e mais 3 | 2022-06-23 – 2027-10-22 |
| [NCT04270409](https://clinicaltrials.gov/study/NCT04270409) | Isatuximab in Combination With Lenalidomide and Dexamethasone in High-risk Smoldering Multiple Myeloma | Phase 3 | Active Not Recruiting | 337 | Investigational Site Number :0760002 | 2020-06-16 – 2033-10-21 |
| [NCT02104674](https://clinicaltrials.gov/study/NCT02104674) | A Study Evaluating the Efficacy and Safety of Lebrikizumab in Adult Patients With Mild to Moderate Asthma | Phase 3 | Completed | 313 | Santa Casa de Misericordia de Porto Alegre · Ufsc - Nupaiva · Faculdade de Medicina do ABC - FMABC; Oncologia e Hematologia e mais 1 | 2014-06-07 – 2016-01-22 |
| [NCT05704049](https://clinicaltrials.gov/study/NCT05704049) | A Study to Investigate Subcutaneous Isatuximab in Combination With Carfilzomib and Dexamethasone in Adult Participants With Relapsed and/or Refractory… | Phase 2 | Active Not Recruiting | 118 | Hospital Mae de Deus Site Number : 0760002 · Clinica São Germano- Site Number : 0760003 · Hospital das Clinicas da Faculdade de Medicina da Universidade de Sao Paulo- Site Number : 0760001 | 2023-04-05 – 2028-05-12 |

Fonte: ClinicalTrials.gov (filtro AREA[LocationCountry]Brazil AND AREA[StudyType]INTERVENTIONAL); 4 registros encontrados, 4 exibidos, em ordem de fase e número de participantes. Consultado em 2026-12-25.

<!-- review:end br-lt-20261225-montelukast_de_sodium-1 -->

## Informações de Comercialização no Brasil

<!-- licenses:begin -->

| Registro | Produto | Situação |
|------|------|------|
| 100290005 | SINGULAIR | Ativo |
| 100431068 | PIEMONTE | Ativo |
| 100431145 | MONTELUCASTE DE SÓDIO | Ativo |
| 100431320 | PIEMONTE | Ativo |
| 100431400 | ÁRIA | Ativo |
| 103700607 | MULTILER | Ativo |
| 105730013 | OXCENE | Ativo |
| 105730405 | MONTELAIR | Ativo |
| 105730707 | MONTELUCASTE DE SÓDIO | Ativo |
| 109740335 | FISCHIO® | Ativo |
| 109740336 | FISCHIO® | Ativo |
| 109740338 | MONTELUCASTE DE SÓDIO | Ativo |
| 123520282 | MONTELUCASTE DE SÓDIO | Ativo |
| 143810301 | MONTELUCASTE SÓDICO | Ativo |
| 154230223 | UNIAIR | Ativo |
| 155370114 | MONTELUCASTE DE SÓDIO | Ativo |
| 155840596 | MONTELUCASTE DE SÓDIO | Ativo |
| 156510035 | MONTELUCASTE SÓDICO | Ativo |
| 118190363 | MONTELUCASTE DE SÓDIO | Cancelado |
| 167730631 | MONTELUCASTE DE SÓDIO | Cancelado |

Os dados contêm apenas parte dos registros; a lista pode estar incompleta.

<!-- licenses:end -->

São pelo menos 20 registros válidos de medicamentos com um único princípio ativo. Esta lista pode ser parcial.

<!-- review:begin br-lf-20261225-montelukast_de_sodium-1 -->

## Resumo dos fatos dos registros no Brasil

Esta tabela é gerada pelo programa a partir dos dados abertos de medicamentos da ANVISA usados neste relatório. Os dados de Montelukast De Sodium têm 20 registros: 18 vigente(s) e 2 cancelado(s). Os números da tabela contam apenas os registros vigentes, e o texto da coluna de itens é transcrito da ANVISA, sem tradução.

| Categoria | Item (como consta na ANVISA) | Registros vigentes |
|------|------|------|
| Classe terapêutica | ANTIASMATICOS | 18 |

Fonte: dados abertos de medicamentos da ANVISA, conforme os dados usados neste relatório; contagem sobre 18 registros vigentes. O programa recalcula esta tabela sempre que os dados de registro mudam. Consultado em 2026-12-25.

<!-- review:end br-lf-20261225-montelukast_de_sodium-1 -->

## Considerações de Segurança

Consulte a bula para informações de segurança.

## Conclusão e Próximos Passos

**Decisão: Proceed with Guardrails**

**Justificativa:**
Há estudos diretos em bronquite obstrutiva recorrente (fase 4, status desconhecido) e em bronquite eosinofílica não asmática (fase 4, status desconhecido). A maior parte da evidência, porém, trata de bronquiolite e de bronquiolite obliterante, que são entidades diferentes. O único ensaio de fase 3 (NCT00076973) trata de bronquiolite por VSR, e sua relevância direta para bronquite não foi confirmada. A literatura que mais examina o tema, as revisões sobre bronquiolite, tem resultados que exigem leitura crítica antes de qualquer inferência de benefício. O nível de evidência foi mantido em L2, com cautela, pois nenhum ensaio concluído de fase 2/3 estuda a bronquite propriamente dita.

**Para prosseguir, é necessário:**
- Confirmar o desfecho e a conclusão dos ensaios NCT04613180 e NCT01121016, hoje com status desconhecido.
- Verificar se o ensaio NCT00076973 avaliou de fato bronquite ou apenas bronquiolite por VSR, e ler os resultados das revisões sistemáticas sobre bronquiolite.
- Obter os dados de advertências e contraindicações da bula na ANVISA.
- Obter os dados detalhados do mecanismo de ação.
- Definir a população-alvo (por exemplo, crianças com bronquite obstrutiva recorrente ou adultos com bronquite eosinofílica) e os desfechos clínicos.

<!-- review:begin log -->

## Registro de verificação

Abaixo está o registro de verificação desta página: afirmações conferidas com os dados oficiais de registro (dados abertos de medicamentos da ANVISA). As correções se limitam a fatos básicos; as previsões do modelo, os níveis de evidência e as conclusões não foram reescritos. A frase que dizia não haver dados sobre o mecanismo de ação foi substituída por um trecho da bula oficial ou da base de dados citada (com tradução não oficial).

| Data da verificação | Item | Ação | Fonte |
|------|------|------|------|
| 2026-12-21 | Frase “não há dados sobre o mecanismo de ação” substituída por trecho da bula dos EUA | Frase sobre a falta de dados do mecanismo de ação substituída por um trecho com fonte | [DailyMed: Singulair (montelukast sodium) prescribing information, Organon LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=482dcc92-b47f-4ea6-854a-f5ac2aea7842) |
| 2026-12-25 | Resumo dos fatos dos registros da ANVISA no Brasil (contagem sobre 18 registros vigentes) | Seção com fontes acrescentada | [ANVISA — dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-12-25 | Ensaios registrados no Brasil: 4 (selecionados no ClinicalTrials.gov pelo país do centro de pesquisa) | Seção com fontes acrescentada | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Aviso de isenção de responsabilidade

Este conteúdo é apenas para fins de pesquisa e não constitui aconselhamento médico.
É necessária validação clínica antes de qualquer aplicação clínica.

---


---
layout: default
title: Pegaspargase
parent: Apenas Predição do Modelo (L5)
nav_order: 511
evidence_level: L5
indication_count: 7
monitor_inn: "PEGASPARGASE"
predicted_indications: ["pregerminal center chronic lymphocytic leukemia/small lymphocytic lymphoma", "chronic lymphocytic leukemia/small lymphocytic lymphoma with immunoglobulin heavy chain variable-region gene somatic hypermutation", "follicular lymphoma", "methylcobalamin deficiency type cblE", "lymphoid neoplasm", "Hodgkins lymphoma", "blast phase chronic myelogenous leukemia, BCR-ABL1 positive"]
last_modified_at: 2026-11-20
description: "Pegaspargase: nova indicação prevista, Pregerminal center chronic lymphocytic leukemia/small lymphocytic lymphoma (nível de evidência L5). No Brasil, registros na ANVISA: 3 (ativos: 1)"
---

# Pegaspargase
{: .fs-9 }

Nível de evidência: **L5** | Indicações previstas: **7** 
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

## Pegaspargase: Pregerminal center chronic lymphocytic leukemia/small lymphocytic lymphoma
{: .text-alpha }

## Resumo em Uma Frase

Pegaspargase é uma forma pegilada da enzima asparaginase, usada originalmente no tratamento da leucemia linfoblástica aguda (LLA).
O modelo TxGNN prevê que ele pode ser eficaz para **leucemia linfocítica crônica/linfoma linfocítico de pequenas células pré-germinal (pregerminal center chronic lymphocytic leukemia/small lymphocytic lymphoma)**, mas **não há ensaios clínicos nem publicações** que estudem diretamente essa doença: trata-se de uma previsão exclusivamente do modelo.

---

## Visão Geral Rápida

| Item | Conteúdo |
|------|------|
| Indicação Original | Não consta nos dados locais |
| Nova Indicação Prevista | Pregerminal center chronic lymphocytic leukemia/small lymphocytic lymphoma |
| Pontuação de Previsão TxGNN | 0.9995 |
| Nível de Evidência | L5 |
| Situação no Mercado Brasileiro | Comercializado (registros ativos: 1 de 3) |
| Número de Registros | 3 (ativos: 1) |
| Decisão Recomendada | Hold |

---

## Por que Esta Previsão é Razoável?

Segundo a seção “Mechanism of Action” da bula aprovada pela FDA dos EUA (Prescribing Information) para Pegaspargase (tradução não oficial): “A L-asparaginase é uma enzima que catalisa a conversão do aminoácido L-asparagina em ácido aspártico e amônia. Acredita-se que o efeito farmacológico de ONCASPAR se baseie na morte de células leucêmicas devido à depleção de asparagina plasmática.” Texto original em inglês: "L-asparaginase is an enzyme that catalyzes the conversion of the amino acid L-asparagine into aspartic acid and ammonia. The pharmacological effect of ONCASPAR is thought to be based on the killing of leukemic cells due to depletion of plasma asparagine." ([DailyMed: Oncaspar (pegaspargase) prescribing information, Servier Pharmaceuticals LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=ac7b6a6f-6ddb-48c6-8088-d8a8e3fea6ce), versão de 2024-10-07; acessado em 2026-11-19). Segundo informações conhecidas, a asparaginase degrada a asparagina circulante, e células linfoides imaturas com baixa expressão de asparagina sintetase dependem desse aminoácido para sobreviver. Esse racional é bem estabelecido na LLA.

A relação com a nova indicação é fraca. A LLC/LLP é composta por células B maduras, de proliferação lenta, e nada indica a mesma dependência de asparagina. A pontuação alta provavelmente reflete a proximidade na ontologia com as indicações de leucemia linfoide, e não um sinal biológico independente. Isso vale também para o subtipo com hipermutação somática dos genes da região variável da cadeia pesada de imunoglobulina (pontuação idêntica, 0,9995).

---

## Evidências de Ensaios Clínicos

Atualmente não há ensaios clínicos relacionados registrados para a indicação principal (LLC/LLP pré-germinal).

Para contexto, o modelo também associou o pegaspargase a "neoplasia linfoide" (rank 5), com ensaios majoritariamente em LLA, que é a indicação original e, portanto, não constituem evidência direta da nova indicação principal. Exemplos:

| Número do Ensaio | Fase | Status | Participantes | Principais Achados |
|---------|------|------|------|---------|
| [NCT00967057](https://clinicaltrials.gov/study/NCT00967057) | Phase 3 | Concluído | 470 | Estudo internacional em LLA recidivante/refratária; indicação original |
| [NCT00905034](https://clinicaltrials.gov/study/NCT00905034) | Phase 2 | Concluído | 37 | Regime MOAD com pegaspargase em resgate de LLA |
| [NCT05602194](https://clinicaltrials.gov/study/NCT05602194) | Phase 3 | Ativo, sem recrutamento | 440 | Levocarnitina para prevenir hepatotoxicidade associada à asparaginase |
| [NCT06376721](https://clinicaltrials.gov/study/NCT06376721) | Phase 1/2 | Recrutando | 43 | Linperlisib + camrelizumabe + pegaspargase em linfoma NK/T recidivante/refratário |
| [NCT02396043](https://clinicaltrials.gov/study/NCT02396043) | Phase 2 | Desconhecido | 50 | Regime BFM-95 modificado em linfoma linfoblástico T do adulto |

---

## Evidências da Literatura

Atualmente não há literatura relacionada à indicação principal (LLC/LLP pré-germinal).

Literatura de contexto, em doenças linfoides diferentes:

| PMID | Ano | Tipo | Periódico | Principais Achados |
|------|-----|------|------|---------|
| [27723108](https://pubmed.ncbi.nlm.nih.gov/27723108/) | 2017 | Ensaio Phase 2 | Hematol Oncol | Regime MESA (com pegaspargase) em linfoma NK/T: resposta completa de 43,5% e resposta global de 87% em 46 pacientes |
| [34449095](https://pubmed.ncbi.nlm.nih.gov/34449095/) | 2021 | Estudo multicêntrico | Am J Hematol | P-GEMOX seguido de radioterapia em linfoma NK/T em estágio inicial |
| [36781296](https://pubmed.ncbi.nlm.nih.gov/36781296/) | 2023 | Revisão | Leuk Lymphoma | Opinião de especialistas sobre uso e manejo de toxicidade da asparaginase na LLA |
| [30626253](https://pubmed.ncbi.nlm.nih.gov/30626253/) | 2019 | Coorte | Leuk Lymphoma | Atividade plasmática da asparaginase e depleção de asparagina com pegaspargase em LLA |

---

<!-- review:begin br-lt-20261225-pegaspargase-1 -->

## Ensaios clínicos registrados no Brasil

Esta tabela lista os ensaios clínicos intervencionais registrados no ClinicalTrials.gov que indicam Pegaspargase como intervenção estudada e que têm pelo menos um centro de pesquisa no Brasil. Ela não é a mesma coisa que a seção “Evidências de Ensaios Clínicos” desta página: aquela seção trata dos ensaios das indicações previstas pelo modelo, sem filtro de país, enquanto esta tabela responde se o medicamento tem ensaios registrados no Brasil. Os títulos dos ensaios e os nomes dos centros são transcritos do registro e não foram traduzidos. O registro de um ensaio não é evidência de que o medicamento funcione para aquela indicação e não altera o nível de evidência nem a recomendação desta página.

| Número de registro | Título do ensaio | Fase | Situação | Participantes | Centro de pesquisa no Brasil | Período |
|------|------|------|------|------|------|------|
| [NCT03860844](https://clinicaltrials.gov/study/NCT03860844) | Isatuximab in Combination With Chemotherapy in Pediatric Patients With Relapsed/Refractory Acute Lymphoblastic Leukemia or Acute Myeloid Leukemia | Phase 2 | Terminated | 67 | Investigational Site Number :0760013 · Investigational Site Number :0760006 · Investigational Site Number :0760007 e mais 4 | 2019-08-06 – 2023-05-26 |

Fonte: ClinicalTrials.gov (filtro AREA[LocationCountry]Brazil AND AREA[StudyType]INTERVENTIONAL); 1 registro encontrado, 1 exibido, em ordem de fase e número de participantes. Consultado em 2026-12-25.

<!-- review:end br-lt-20261225-pegaspargase-1 -->

## Informações de Comercialização no Brasil

<!-- licenses:begin -->

| Registro | Produto | Empresa detentora | Situação |
|------|------|------|------|
| 112780076 | ONCASPAR | LABORATÓRIOS SERVIER DO BRASIL LTDA | Ativo |
| 156280010 | ONCASPAR | BAXALTA BRASIL BIOCIÊNCIA LTDA | Cancelado |
| 169790012 | ONCASPAR | SHIRE FARMACÊUTICA BRASIL LTDA. | Cancelado |

<!-- licenses:end -->

---

## Citotoxicidade

| Item | Conteúdo |
|------|------|
| Classificação de Citotoxicidade | Enzima antineoplásica (depletora de asparagina), não é um citotóxico convencional clássico |
| Risco de Mielossupressão | Consulte as advertências e precauções na bula |
| Classificação de Emetogenicidade | Consulte as advertências e precauções na bula |
| Itens de Monitoramento | Função hepática, amilase/lipase, coagulação e fibrinogênio, glicemia, atividade da asparaginase |
| Proteção no Manuseio | Seguir os regulamentos institucionais de manuseio de antineoplásicos |

---

<!-- review:begin br-lf-20261225-pegaspargase-1 -->

## Resumo dos fatos dos registros no Brasil

Esta tabela é gerada pelo programa a partir dos dados abertos de medicamentos da ANVISA usados neste relatório. Os dados de Pegaspargase têm 3 registros: 1 vigente(s) e 2 cancelado(s). Os números da tabela contam apenas os registros vigentes, e o texto da coluna de itens é transcrito da ANVISA, sem tradução.

| Categoria | Item (como consta na ANVISA) | Registros vigentes |
|------|------|------|
| Classe terapêutica | ANTINEOPLASICO | 1 |
| Categoria regulatória | Biológico | 1 |
| Composição | Monofármaco | 1 |
| Empresa detentora | 42374207000176 - LABORATÓRIOS SERVIER DO BRASIL LTDA | 1 |

Fonte: dados abertos de medicamentos da ANVISA, conforme os dados usados neste relatório; contagem sobre 1 registro vigente. O programa recalcula esta tabela sempre que os dados de registro mudam. Consultado em 2026-12-25.

<!-- review:end br-lf-20261225-pegaspargase-1 -->

## Considerações de Segurança

- **Interações Medicamentosas**: foram identificadas 100 interações, todas de gravidade moderada nos dados exibidos. Exemplos: corticosteroides (hidrocortisona, dexametasona, betametasona, triamcinolona, budesonida), antidiabéticos (metformina, acarbose, alogliptina, canagliflozina, dapagliflozina, dulaglutida, clorpropamida), antibióticos (doxiciclina, tetraciclina, claritromicina), ácido acetilsalicílico e bupropiona.
- **Pontos de atenção da literatura**: hepatotoxicidade, pancreatite, trombose, hipersensibilidade e toxicidade maior em adultos e adolescentes/jovens adultos.

Consulte a bula para advertências e contraindicações.

---

## Conclusão e Próximos Passos

**Decisão: Hold**

**Justificativa:**
- A previsão principal (LLC/LLP pré-germinal) baseia-se apenas na pontuação do modelo, sem ensaios ou publicações sobre a própria doença. Não há racional biológico para dependência de asparagina, e a pontuação parece refletir proximidade de ontologia.

**Para prosseguir, é necessário:**
- Estudos pré-clínicos que mostrem sensibilidade de células de LLC/LLP à depleção de asparagina (expressão de asparagina sintetase).
- Dados do mecanismo de ação e da bula da ANVISA (advertências e contraindicações; o texto de indicação dos registros está vazio).
- Se houver interesse em reposicionamento, avaliar separadamente o linfoma NK/T extranodal, onde a literatura é mais consistente, como indicação própria (não é a previsão principal deste relatório).

<!-- review:begin log -->

## Registro de verificação

Abaixo está o registro de verificação desta página: afirmações conferidas com os dados oficiais de registro (dados abertos de medicamentos da ANVISA). As correções se limitam a fatos básicos; as previsões do modelo, os níveis de evidência e as conclusões não foram reescritos. A frase que dizia não haver dados sobre o mecanismo de ação foi substituída por um trecho da bula oficial ou da base de dados citada (com tradução não oficial).

| Data da verificação | Item | Ação | Fonte |
|------|------|------|------|
| 2026-11-19 | Frase “não há dados sobre o mecanismo de ação” substituída por trecho da bula dos EUA | Frase sobre a falta de dados do mecanismo de ação substituída por um trecho com fonte | [DailyMed: Oncaspar (pegaspargase) prescribing information, Servier Pharmaceuticals LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=ac7b6a6f-6ddb-48c6-8088-d8a8e3fea6ce) |
| 2026-12-25 | Resumo dos fatos dos registros da ANVISA no Brasil (contagem sobre 1 registro vigente) | Seção com fontes acrescentada | [ANVISA — dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-12-25 | Ensaios registrados no Brasil: 1 (selecionados no ClinicalTrials.gov pelo país do centro de pesquisa) | Seção com fontes acrescentada | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Aviso de isenção de responsabilidade

Este conteúdo é apenas para fins de pesquisa e não constitui aconselhamento médico.
É necessária validação clínica antes de qualquer aplicação clínica.

---


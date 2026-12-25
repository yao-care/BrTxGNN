---
layout: default
title: Enfortumab Vedotin
parent: Apenas Predição do Modelo (L5)
nav_order: 290
evidence_level: L5
indication_count: 9
last_modified_at: 2026-11-24
description: "Enfortumab Vedotin: nova indicação prevista, Hanseníase (leprosy) (nível de evidência L5). Indicação original: Agentes antineoplásicos"
monitor_inn: "enfortumab vedotin"
predicted_indications: ["leprosy", "multiple endocrine neoplasia", "cytomegalovirus infection", "candidiasis", "cerebral infarction", "HIV infectious disease", "homozygous familial hypercholesterolemia", "malignant catarrh", "infectious bovine rhinotracheitis"]
---

# Enfortumab Vedotin
{: .fs-9 }

Nível de evidência: **L5** | Indicações previstas: **9** 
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

## Enfortumabe vedotina: De agente antineoplásico para hanseníase (previsão computacional)
{: .text-alpha }

## Resumo em Uma Frase

Enfortumabe vedotina (PADCEV) é um conjugado anticorpo-fármaco registrado na ANVISA na categoria de "agentes antineoplásicos".
O modelo TxGNN prevê que pode ser eficaz para **hanseníase (leprosy)**, mas atualmente há **0 ensaios clínicos** e **0 publicações** apoiando esta direção. Trata-se de uma previsão exclusivamente computacional.

## Visão Geral Rápida

| Item | Conteúdo |
|------|------|
| Indicação Original | Agentes antineoplásicos |
| Nova Indicação Prevista | Hanseníase (leprosy) |
| Pontuação de Previsão TxGNN | 0,9953 |
| Nível de Evidência | L5 |
| Situação no Mercado Brasileiro | Comercializado (registros ativos: 1 de 2) |
| Número de Registros | 2 (ativos: 1) |
| Decisão Recomendada | Hold |

## Por que Esta Previsão é Razoável?

Segundo a seção “Mechanism of Action” da bula aprovada pela FDA dos EUA (Prescribing Information) para Enfortumab Vedotin (tradução não oficial): “O enfortumabe vedotina-ejfv é um ADC. O anticorpo é uma IgG1 kappa humana dirigida contra a Nectina-4, uma proteína de adesão localizada na superfície das células. A molécula pequena, MMAE, é um agente desorganizador de microtúbulos, ligado ao anticorpo por meio de um ligante clivável por protease.” Texto original em inglês: "Enfortumab vedotin-ejfv is an ADC. The antibody is a human IgG1 kappa directed against Nectin-4, an adhesion protein located on the surface of cells. The small molecule, MMAE, is a microtubule-disrupting agent, attached to the antibody via a protease-cleavable linker." ([DailyMed: Padcev Ejfv (enfortumab vedotin) prescribing information, SEAGEN INC.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b5631d3e-4604-4363-8f20-11dfc5a4a8ed), versão de 2026-08-04; acessado em 2026-11-19). Segundo informações conhecidas, enfortumabe vedotina é um conjugado anticorpo-fármaco dirigido contra a Nectina-4, que entrega a monometil auristatina E (MMAE), um agente que rompe os microtúbulos. Sua eficácia como antineoplásico em carcinoma urotelial é conhecida.

Não há relação mecanística identificada entre esse tipo de ação e a infecção por *Mycobacterium leprae*. Nada nos dados conecta o direcionamento à Nectina-4 ou a entrega de carga citotóxica à hanseníase. A pontuação alta (0,9953) vem do modelo TxGNN (aprendizado profundo) e pode refletir similaridades que o modelo aprendeu entre doenças relacionadas, não evidência biológica, sem respaldo em ensaios ou literatura. A similaridade com a indicação original ainda não foi avaliada.

Outras indicações previstas pelo modelo (também todas de nível L5 e com recomendação Hold) incluem neoplasia endócrina múltipla, infecção por citomegalovírus, candidíase, infarto cerebral, infecção por HIV, hipercolesterolemia familiar homozigótica, febre catarral maligna e rinotraqueíte infecciosa bovina. As duas últimas são doenças veterinárias, provavelmente artefatos do modelo TxGNN (aprendizado profundo), que pode refletir similaridades aprendidas entre doenças relacionadas, não evidência biológica. As publicações associadas a citomegalovírus (relato de caso de esofagite ulcerativa grave após enfortumabe vedotina + pembrolizumabe) e a candidíase (análise de farmacovigilância FAERS sobre conjugados anticorpo-fármaco em câncer de bexiga) apontam para sinais de segurança, não para benefício terapêutico.

<!-- review:begin br-lt-20261225-enfortumab_vedotin-1 -->

## Ensaios clínicos registrados no Brasil

Esta tabela lista os ensaios clínicos intervencionais registrados no ClinicalTrials.gov que indicam Enfortumab Vedotin como intervenção estudada e que têm pelo menos um centro de pesquisa no Brasil. Ela não é a mesma coisa que a seção “Evidências de Ensaios Clínicos” desta página: aquela seção trata dos ensaios das indicações previstas pelo modelo, sem filtro de país, enquanto esta tabela responde se o medicamento tem ensaios registrados no Brasil. Os títulos dos ensaios e os nomes dos centros são transcritos do registro e não foram traduzidos. O registro de um ensaio não é evidência de que o medicamento funcione para aquela indicação e não altera o nível de evidência nem a recomendação desta página.

| Número de registro | Título do ensaio | Fase | Situação | Participantes | Centro de pesquisa no Brasil | Período |
|------|------|------|------|------|------|------|
| [NCT07720284](https://clinicaltrials.gov/study/NCT07720284) | An Open-label Study to Investigate the Efficacy and Safety of Dato-DXd + Rilvegostomig vs SoC in Adult Participants With High-risk MIUC | Phase 3 | Recruiting | 915 | Research Site | 2026-07-16 – 2032-11-23 |
| [NCT04960709](https://clinicaltrials.gov/study/NCT04960709) | Treatment Combination of Durvalumab, Tremelimumab and Enfortumab Vedotin or Durvalumab and Enfortumab Vedotin in Patients With Muscle Invasive Bladder… | Phase 3 | Active Not Recruiting | 712 | Research Site | 2021-08-05 – 2028-09-08 |
| [NCT07566156](https://clinicaltrials.gov/study/NCT07566156) | Enfortumab Vedotin in Combination With Pembrolizumab vs. Concurrent Chemoradiotherapy (cCRT) in People With Muscle Invasive Bladder Cancer (EV-309) | Phase 3 | Recruiting | 390 | Site BR01087 · Site BR01095 · Site BR01066 e mais 4 | 2026-05-11 – 2032-02-29 |

Fonte: ClinicalTrials.gov (filtro AREA[LocationCountry]Brazil AND AREA[StudyType]INTERVENTIONAL); 3 registros encontrados, 3 exibidos, em ordem de fase e número de participantes. Consultado em 2026-12-25.

<!-- review:end br-lt-20261225-enfortumab_vedotin-1 -->

## Informações de Comercialização no Brasil

<!-- licenses:begin -->

| Registro | Produto | Empresa detentora | Situação |
|------|------|------|------|
| 121100501 | PADCEV | PFIZER BRASIL LTDA | Ativo |
| 122140119 | PADCEV | ADIUM S.A. | Cancelado |

<!-- licenses:end -->

## Citotoxicidade

| Item | Conteúdo |
|------|------|
| Classificação de Citotoxicidade | Conjugado anticorpo-fármaco (terapia alvo com carga citotóxica, MMAE) |
| Risco de Mielossupressão | Consulte as advertências e precauções na bula |
| Classificação de Emetogenicidade | Consulte as advertências e precauções na bula |
| Itens de Monitoramento | Consulte as advertências e precauções na bula |
| Proteção no Manuseio | Consulte as advertências e precauções na bula; por conter carga citotóxica, seguir os regulamentos de manuseio de citotóxicos |

<!-- review:begin br-lf-20261225-enfortumab_vedotin-1 -->

## Resumo dos fatos dos registros no Brasil

Esta tabela é gerada pelo programa a partir dos dados abertos de medicamentos da ANVISA usados neste relatório. Os dados de Enfortumab Vedotin têm 2 registros: 1 vigente(s) e 1 cancelado(s). Os números da tabela contam apenas os registros vigentes, e o texto da coluna de itens é transcrito da ANVISA, sem tradução.

| Categoria | Item (como consta na ANVISA) | Registros vigentes |
|------|------|------|
| Classe terapêutica | AGENTES ANTINEOPLÁSICOS | 1 |
| Categoria regulatória | Biológico | 1 |
| Composição | Monofármaco | 1 |
| Empresa detentora | 61072393000133 - PFIZER BRASIL LTDA | 1 |

Fonte: dados abertos de medicamentos da ANVISA, conforme os dados usados neste relatório; contagem sobre 1 registro vigente. O programa recalcula esta tabela sempre que os dados de registro mudam. Consultado em 2026-12-25.

<!-- review:end br-lf-20261225-enfortumab_vedotin-1 -->

## Considerações de Segurança

- **Interações Medicamentosas**: foram identificadas 147 interações no total. Entre as listadas, a de gravidade **maior** é com **claritromicina**. As demais, de gravidade **moderada**, envolvem principalmente antidiabéticos (acarbose, metformina, pioglitazona, glimepirida, glipizida, glibenclamida, linagliptina, saxagliptina, alogliptina), inibidores de SGLT2 (canagliflozina, dapagliflozina, empagliflozina, ertugliflozina), agonistas de GLP-1 (albiglutida, dulaglutida, exenatida), além de aprepitanto, clorpropamida e acetoexamida.
- Os sinais de segurança observados na literatura (esofagite ulcerativa grave em associação com pembrolizumabe; sinais de farmacovigilância em câncer de bexiga) reforçam a cautela, sobretudo em populações com infecções.

Para advertências e contraindicações, consulte a bula.

## Conclusão e Próximos Passos

**Decisão: Hold**

**Justificativa:**
- A previsão para hanseníase não tem ensaios clínicos, literatura nem mecanismo plausível (nível L5).

<!-- review:begin br-lic-20261106-enfortumab_vedotin-2 -->

> **Correção de verificação (2026-11-06)**: Texto original: “A previsão para hanseníase não tem ensaios clínicos, literatura nem mecanismo plausível (nível L5). Além disso, o único registro no Brasil está cancelado, e um fármaco citotóxico e imunossupressor dificilmente seria adequado para uma doença infecciosa tratável com terapias estabelecidas.” Removido: a afirmação de que os registros estariam cancelados, vencidos ou inválidos não correspondia aos dados de registro (dados abertos de medicamentos da ANVISA, em 2026-11-06). Os números atualizados de registros estão no resumo rápido e nas informações de comercialização. Fonte: [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv).

<!-- review:end br-lic-20261106-enfortumab_vedotin-2 -->

**Para prosseguir, é necessário:**
- Obter e analisar a bula da ANVISA (advertências e contraindicações), lacuna que bloqueia a triagem de segurança.
- Obter dados do mecanismo de ação via DrugBank e avaliar qualquer elo biológico entre Nectina-4/MMAE e hanseníase.
- Buscar evidências pré-clínicas que justifiquem a hipótese antes de qualquer estudo clínico.
- Esclarecer a situação regulatória e a viabilidade de acesso ao produto no Brasil.

<!-- review:begin br-lic-20261031-enfortumab_vedotin-1 -->

> **Correção de verificação (2026-10-31)**: Texto original: “Esclarecer a situação regulatória (registro cancelado) e a viabilidade de acesso ao produto no Brasil.” Removido: a afirmação de que os registros estariam cancelados, vencidos ou inválidos não correspondia aos dados de registro (dados abertos de medicamentos da ANVISA, em 2026-10-31). Os números atualizados de registros estão no resumo rápido e nas informações de comercialização. Fonte: [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv).

<!-- review:end br-lic-20261031-enfortumab_vedotin-1 -->

<!-- review:begin log -->

## Registro de verificação

Abaixo está o registro de verificação desta página: afirmações conferidas com os dados oficiais de registro (dados abertos de medicamentos da ANVISA). As correções se limitam a fatos básicos; as previsões do modelo, os níveis de evidência e as conclusões não foram reescritos. A frase que dizia não haver dados sobre o mecanismo de ação foi substituída por um trecho da bula oficial ou da base de dados citada (com tradução não oficial).

| Data da verificação | Item | Ação | Fonte |
|------|------|------|------|
| 2026-10-31 | Removido: “(registro cancelado)” | Corrigido (revisado em 2026-11-24; versão anterior guardada no registro) | [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-11-06 | Removido: “Além disso, o único registro no Brasil está cancelado, e um fármaco citotóxico e imunossupressor dificilmente seria adequado para uma doença” | Corrigido (revisado em 2026-11-24; versão anterior guardada no registro) | [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-11-19 | Frase “não há dados sobre o mecanismo de ação” substituída por trecho da bula dos EUA | Frase sobre a falta de dados do mecanismo de ação substituída por um trecho com fonte | [DailyMed: Padcev Ejfv (enfortumab vedotin) prescribing information, SEAGEN INC.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b5631d3e-4604-4363-8f20-11dfc5a4a8ed) |
| 2026-12-25 | Resumo dos fatos dos registros da ANVISA no Brasil (contagem sobre 1 registro vigente) | Seção com fontes acrescentada | [ANVISA — dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-12-25 | Ensaios registrados no Brasil: 3 (selecionados no ClinicalTrials.gov pelo país do centro de pesquisa) | Seção com fontes acrescentada | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Aviso de isenção de responsabilidade

Este conteúdo é apenas para fins de pesquisa e não constitui aconselhamento médico.
É necessária validação clínica antes de qualquer aplicação clínica.

---


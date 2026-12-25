---
layout: default
title: Desmopressin
parent: Apenas Predição do Modelo (L5)
nav_order: 257
evidence_level: L5
indication_count: 6
last_modified_at: 2026-11-20
description: "Desmopressin: nova indicação prevista, Deficiência congênita de protrombina (congenital prothrombin deficien… (nível de evidência L5). Indicação original: Outros hormônios mediadores e produtos equiv…"
monitor_inn: "desmopressin"
predicted_indications: ["congenital prothrombin deficiency", "inherited thrombophilia", "Glanzmann thrombasthenia", "primary release disorder of platelets", "Scott syndrome", "flood factor deficiency"]
---

# Desmopressin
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

## Desmopressina: De "outros hormônios mediadores" para deficiência congênita de protrombina
{: .text-alpha }

## Resumo em Uma Frase

Desmopressina é um análogo sintético da vasopressina, registrado na ANVISA na categoria "outros hormônios mediadores e produtos equivalentes".
O modelo TxGNN prevê que pode ser eficaz para **deficiência congênita de protrombina (congenital prothrombin deficiency)**, mas não há **nenhum ensaio clínico** e apenas **1 publicação** (uma revisão geral de 1993) ligada a essa direção. A previsão não é sustentada por mecanismo plausível.

## Visão Geral Rápida

| Item | Conteúdo |
|------|------|
| Indicação Original | Outros hormônios mediadores e produtos equivalentes |
| Nova Indicação Prevista | Deficiência congênita de protrombina (congenital prothrombin deficiency) |
| Pontuação de Previsão TxGNN | 0,9970 |
| Nível de Evidência | L5 |
| Situação no Mercado Brasileiro | Comercializado (registros ativos: 5 de 10) |
| Número de Registros | 10 (ativos: 5) |
| Decisão Recomendada | Hold |

## Por que Esta Previsão é Razoável?

Segundo a seção “Mechanism of Action” da bula aprovada pela FDA dos EUA (Prescribing Information) para Desmopressin (tradução não oficial): “O acetato de desmopressina aumenta os níveis plasmáticos da atividade do fator VIII em pacientes com hemofilia e doença de von Willebrand Tipo I. Os efeitos antidiuréticos do acetato de desmopressina são mediados pela estimulação dos receptores de vasopressina 2 (V2), aumentando assim a reabsorção de água no rim e, consequentemente, reduzindo a produção de urina. O acetato de desmopressina é um hormônio de reposição do hormônio antidiurético no tratamento do diabetes insipidus central.” Texto original em inglês: "Desmopressin acetate increases plasma levels of factor VIII activity in patients with hemophilia and von Willebrand's disease Type I. The antidiuretic effects of desmopressin acetate are mediated by stimulation of vasopressin 2 (V2) receptors, thereby increasing water re-absorption in the kidney, and hence reducing urine production. Desmopressin acetate is a replacement hormone for antidiuretic hormone in the treatment of central diabetes insipidus." ([DailyMed: Ddavp (desmopressin acetate) prescribing information, Ferring Pharmaceuticals Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=651f6fee-a2c7-431b-8d5d-58b156c72244), versão de 2022-09-28; acessado em 2026-11-19). Segundo informações conhecidas, a desmopressina aumenta os níveis plasmáticos do fator de von Willebrand (VWF) e do fator VIII por liberação mediada pelo receptor V2 a partir dos estoques endoteliais.

A protrombina (fator II) não é um fator sabidamente responsivo à desmopressina. Portanto, **não há justificativa mecanística clara** para esta indicação. A pontuação elevada do TxGNN provavelmente reflete a proximidade na rede de conhecimento com outros distúrbios hemorrágicos, e não um vínculo farmacológico direto.

Vale notar que a desmopressina é bem estabelecida em outros distúrbios hemorrágicos (hemofilia A leve e certos subtipos da doença de von Willebrand), o que explica a proximidade na rede, mas não sustenta por si só a deficiência de protrombina.

## Evidências de Ensaios Clínicos

Atualmente não há ensaios clínicos relacionados registrados.

## Evidências da Literatura

| PMID | Ano | Tipo | Periódico | Principais Achados |
|------|-----|------|------|---------|
| [7684674](https://pubmed.ncbi.nlm.nih.gov/7684674/) | 1993 | Revisão | Drugs | Revisão das opções racionais de tratamento de distúrbios hemorrágicos hereditários (hemofilia A, doença de von Willebrand), avaliando segurança, eficácia e custo; não aborda especificamente a desmopressina na deficiência de protrombina |

<!-- review:begin br-lt-20261225-desmopressin-1 -->

## Ensaios clínicos registrados no Brasil

Esta tabela lista os ensaios clínicos intervencionais registrados no ClinicalTrials.gov que indicam Desmopressin como intervenção estudada e que têm pelo menos um centro de pesquisa no Brasil. Ela não é a mesma coisa que a seção “Evidências de Ensaios Clínicos” desta página: aquela seção trata dos ensaios das indicações previstas pelo modelo, sem filtro de país, enquanto esta tabela responde se o medicamento tem ensaios registrados no Brasil. Os títulos dos ensaios e os nomes dos centros são transcritos do registro e não foram traduzidos. O registro de um ensaio não é evidência de que o medicamento funcione para aquela indicação e não altera o nível de evidência nem a recomendação desta página.

| Número de registro | Título do ensaio | Fase | Situação | Participantes | Centro de pesquisa no Brasil | Período |
|------|------|------|------|------|------|------|
| [NCT03343418](https://clinicaltrials.gov/study/NCT03343418) | Effects of Prophylactic Desmopressin on Blood Coagulation Parameters in Heart Valve Surgery | Phase 4 | Unknown | 108 | Incor - Heart Institute - University of Sao Paulo | 2015-02 – 2017-11 |
| [NCT06622187](https://clinicaltrials.gov/study/NCT06622187) | Bleeding Prevention With Desmopressin for Allograft Kidney Biopsies | Phase 4 | Enrolling By Invitation | 96 | Hospital de Clinicas de Porto Alegre | 2024-08-14 – 2026-06-14 |

Fonte: ClinicalTrials.gov (filtro AREA[LocationCountry]Brazil AND AREA[StudyType]INTERVENTIONAL); 2 registros encontrados, 2 exibidos, em ordem de fase e número de participantes. Consultado em 2026-12-25.

<!-- review:end br-lt-20261225-desmopressin-1 -->

## Informações de Comercialização no Brasil

<!-- licenses:begin -->

| Registro | Produto | Empresa detentora | Situação |
|------|------|------|------|
| 106460172 | ACETATO DE DESMOPRESSINA | LABORATORIO QUIMICO FARMACEUTICO BERGAMO LTDA | Ativo |
| 106460234 | DOSYX | LABORATORIO QUIMICO FARMACEUTICO BERGAMO LTDA | Ativo |
| 110390115 | FURP-DESMOPRESSINA | FUNDAÇÃO PARA O REMÉDIO POPULAR - FURP | Ativo |
| 128760015 | DDAVP | LABORATÓRIOS FERRING LTDA | Ativo |
| 128760021 | EPONIM | LABORATÓRIOS FERRING LTDA | Ativo |
| 108580192 | DESMOPRIN | PRODOTTI LABORATÓRIO FARMACÊUTICO LTDA. | Cancelado |
| 109740186 | DESMURIN | BIOLAB SANUS FARMACÊUTICA LTDA | Cancelado |
| 128760001 | DDAVP | LABORATÓRIOS FERRING LTDA | Cancelado |
| 146820022 | D-VOID | SUN FARMACÊUTICA DO BRASIL LTDA | Cancelado |
| 154710003 | D-VOID | SUN FARMACÊUTICA LTDA | Cancelado |

<!-- licenses:end -->

<!-- review:begin br-lf-20261225-desmopressin-1 -->

## Resumo dos fatos dos registros no Brasil

Esta tabela é gerada pelo programa a partir dos dados abertos de medicamentos da ANVISA usados neste relatório. Os dados de Desmopressin têm 10 registros: 5 vigente(s) e 5 cancelado(s). Os números da tabela contam apenas os registros vigentes, e o texto da coluna de itens é transcrito da ANVISA, sem tradução.

| Categoria | Item (como consta na ANVISA) | Registros vigentes |
|------|------|------|
| Classe terapêutica | OUTROS HORMONIOS MEDIADORES E PRODUTOS EQUIVALENTES | 5 |
| Categoria regulatória | Similar | 3 |
| Categoria regulatória | Genérico | 1 |
| Categoria regulatória | Novo | 1 |
| Composição | Monofármaco | 5 |
| Empresa detentora | 61282661000141 - LABORATORIO QUIMICO FARMACEUTICO BERGAMO LTDA | 2 |
| Empresa detentora | 74232034000148 - LABORATÓRIOS FERRING LTDA | 2 |
| Empresa detentora | 43640754000119 - FUNDAÇÃO PARA O REMÉDIO POPULAR - FURP | 1 |

Fonte: dados abertos de medicamentos da ANVISA, conforme os dados usados neste relatório; contagem sobre 5 registros vigentes. O programa recalcula esta tabela sempre que os dados de registro mudam. Consultado em 2026-12-25.

<!-- review:end br-lf-20261225-desmopressin-1 -->

## Considerações de Segurança

- **Contraindicações (com base em associações do grafo de conhecimento, não em bula)**: hipertensão, rinite alérgica, rinite vasomotora, doença arterial coronariana, insuficiência renal, faringite, resfriado comum, fibrose cística, infecções do trato respiratório, doença de von Willebrand, diabetes insípido dipsogênico, polidipsia e intoxicação hídrica.
- **Interações medicamentosas**: foram identificadas 172 interações. Entre as de gravidade **maior** estão os corticosteroides (hidrocortisona, triancinolona, dexametasona, beclometasona, betametasona, budesonida, prednisolona e prednisona). Entre as de gravidade **moderada** estão epinefrina, loperamida, morfina (inclusive lipossomal), ópio e clorpropamida. Há ainda uma interação **menor** com ácido acetilsalicílico.
- **Risco geral do fármaco**: a literatura compilada menciona hiponatremia e, raramente, eventos trombóticos arteriais, o que é especialmente relevante diante da previsão de "trombofilia hereditária" (estado pró-trombótico).

As advertências e contraindicações da bula brasileira não estavam disponíveis; consulte a bula para informações completas de segurança.

## Conclusão e Próximos Passos

**Decisão: Hold**

**Justificativa:**
- Não há ensaios clínicos, a única publicação é uma revisão geral antiga e não existe vínculo mecanístico plausível entre a desmopressina e a deficiência de protrombina. Além disso, o medicamento tem registros na ANVISA (situação e números atualizados no resumo rápido e na tabela de registros).

<!-- review:begin br-lic-20261201s-desmopressin-1 -->

> **Correção de verificação (2026-12-01)**: Texto original: “Além disso, o medicamento é comercializado no Brasil, com 5 registros válidos de 5.” Removidos números ou situação fixos dos registros (revisão de 2026-12-01): mudam com os dados semanais da ANVISA; os números e a situação atualizados estão no resumo rápido e na tabela de registros da seção de comercialização. Fonte: [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv).

<!-- review:end br-lic-20261201s-desmopressin-1 -->

**Para prosseguir, é necessário:**
- Dados do mecanismo de ação (MOA) no DrugBank.
- Bula da ANVISA com advertências e contraindicações (lacuna que bloqueia a triagem de segurança).
- Justificativa mecanística ou dados pré-clínicos que sustentem o uso na deficiência de protrombina.

**Observações sobre as demais previsões do modelo (todas sem ensaios clínicos registrados):**

| Indicação prevista | Pontuação | Nível | Avaliação |
|------|------|------|------|
| Trombofilia hereditária | 0,9944 | L5 | Mecanisticamente implausível; pode representar risco de segurança, pois a desmopressina é pró-coagulante |
| Trombastenia de Glanzmann | 0,9930 | L4 | Apoio apenas indireto e anedótico (revisões e relatos de caso); a desmopressina não corrige o defeito da integrina αIIbβ3. Questão de pesquisa |
| Distúrbio primário de liberação plaquetária | 0,9926 | L3 | Observações clínicas pequenas, incluindo estudo pediátrico em defeito tipo aspirina (PMID 21509710) e revisão de 2023 (PMID 36656570); resposta variável. É a previsão com mais apoio. Questão de pesquisa |
| Síndrome de Scott | 0,9916 | L4 | Sem dados clínicos com desmopressina; mecanismo não corrige o defeito |
| "Flood factor deficiency" | 0,9915 | L5 | Provável erro de mapeamento do nome da doença; requer curadoria antes de qualquer avaliação |

<!-- review:begin br-pred-20261222-desmopressin-1 -->

> **Correção de verificação (2026-12-22)**: Texto original: “Pseudo-doença de von Willebrand / 0,9916 / L4 / Conflita com a fisiopatologia; considerada relativamente contraindicada” Removida a linha: a pseudo-doença de von Willebrand é um uso já conhecido/contraindicação filtrada pelo known_use_filter do pacote de evidências, portanto não é uma indicação prevista e não deve constar da tabela de previsões. As previsões publicadas estão no front matter e no resumo rápido. Fonte: [Pacote de evidências (known_use_filter) – TxGNN](https://brtxgnn.yao.care/methodology/).

<!-- review:end br-pred-20261222-desmopressin-1 -->

<!-- review:begin log -->

## Registro de verificação

Abaixo está o registro de verificação desta página: afirmações conferidas com os dados oficiais de registro (dados abertos de medicamentos da ANVISA). As correções se limitam a fatos básicos; as previsões do modelo, os níveis de evidência e as conclusões não foram reescritos. A frase que dizia não haver dados sobre o mecanismo de ação foi substituída por um trecho da bula oficial ou da base de dados citada (com tradução não oficial).

| Data da verificação | Item | Ação | Fonte |
|------|------|------|------|
| 2026-11-19 | Frase “não há dados sobre o mecanismo de ação” substituída por trecho da bula dos EUA | Frase sobre a falta de dados do mecanismo de ação substituída por um trecho com fonte | [DailyMed: Ddavp (desmopressin acetate) prescribing information, Ferring Pharmaceuticals Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=651f6fee-a2c7-431b-8d5d-58b156c72244) |
| 2026-12-01 | „Além disso, o medicamento é comercializado no Brasil, com 5 registros válidos de 5.“ → „Além disso, o medicamento tem registros na ANVISA (situação e números atualizados no resum“ | Corrigido | [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-12-22 | Pseudo-doença de von Willebrand / 0,9916 / L4 / Conflita com a fisiopatologia; considerada relativamente contraindicada | Corrigido | [Pacote de evidências (known_use_filter) – TxGNN](https://brtxgnn.yao.care/methodology/) |
| 2026-12-25 | Resumo dos fatos dos registros da ANVISA no Brasil (contagem sobre 5 registros vigentes) | Seção com fontes acrescentada | [ANVISA — dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-12-25 | Ensaios registrados no Brasil: 2 (selecionados no ClinicalTrials.gov pelo país do centro de pesquisa) | Seção com fontes acrescentada | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Aviso de isenção de responsabilidade

Este conteúdo é apenas para fins de pesquisa e não constitui aconselhamento médico.
É necessária validação clínica antes de qualquer aplicação clínica.

---


---
layout: default
title: Acetazolamida
parent: Apenas Predição do Modelo (L5)
nav_order: 19
evidence_level: L5
indication_count: 10
drugbank_id: DB00819
monitor_inn: "Acetazolamide"
predicted_indications: ["exercise-induced malignant hyperthermia", "hypertrophic cardiomyopathy", "congenital myopathy with excess of thin filaments", "hypertrophic cardiomyopathy due to intensive athletic training", "distal myopathy, Tateyama type", "cirrhotic cardiomyopathy", "cardiomyopathy", "intestinal obstruction", "glycogen storage disease due to acid maltase deficiency, late-onset", "unclassified intestinal pseudoobstruction"]
last_modified_at: 2026-11-24
description: "Acetazolamida: nova indicação prevista, hipertermia maligna induzida por exercício (exercise-induced malignant hyperthermia) (nível de evidência L5). No Brasil, registros na ANVISA: 3 (ativos: 1)"
---

# Acetazolamida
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

## Acetazolamida: hipertermia maligna induzida por exercício (exercise-induced malignant hyperthermia)
{: .text-alpha }

## Resumo em Uma Frase

Acetazolamida é um inibidor da anidrase carbônica, com registros na ANVISA (situação e números atualizados no resumo rápido e na tabela de registros).
O modelo TxGNN prevê que pode ser eficaz para **hipertermia maligna induzida por exercício (exercise-induced malignant hyperthermia)**, mas **não há ensaios clínicos nem publicações** que apoiem essa direção; trata-se apenas de uma previsão do modelo.

<!-- review:begin br-lic-20261201s-acetazolamida-1 -->

> **Correção de verificação (2026-12-01)**: Texto original: “, com registros ativos e cancelados no Brasil” Removidos números ou situação fixos dos registros (revisão de 2026-12-01): mudam com os dados semanais da ANVISA; os números e a situação atualizados estão no resumo rápido e na tabela de registros da seção de comercialização. Fonte: [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv).

<!-- review:end br-lic-20261201s-acetazolamida-1 -->

## Visão Geral Rápida

| Item | Conteúdo |
|------|------|
| Indicação Original | Não consta nos dados locais |
| Nova Indicação Prevista | hipertermia maligna induzida por exercício (exercise-induced malignant hyperthermia) |
| Pontuação de Previsão TxGNN | 0.9995 |
| Nível de Evidência | L5 |
| Situação no Mercado Brasileiro | Comercializado (registros ativos: 1 de 3) |
| Número de Registros | 3 (ativos: 1) |
| Decisão Recomendada | Hold |

## Por que Esta Previsão é Razoável?

Segundo a seção “Clinical Pharmacology” da bula aprovada pela FDA dos EUA (Prescribing Information) para Acetazolamida (tradução não oficial): “A acetazolamida é um potente inibidor da anidrase carbônica, eficaz no controle da secreção de líquidos (p. ex., alguns tipos de glaucoma), no tratamento de certos distúrbios convulsivos (p. ex., epilepsia) e na promoção da diurese em casos de retenção anormal de líquidos (p. ex., edema cardíaco). A acetazolamida não é um diurético mercurial.” Texto original em inglês: "Acetazolamide is a potent carbonic anhydrase inhibitor, effective in the control of fluid secretion (e.g., some types of glaucoma), in the treatment of certain convulsive disorders (e.g., epilepsy), and in the promotion of diuresis in instances of abnormal fluid retention (e.g., cardiac edema). Acetazolamide is not a mercurial diuretic." ([DailyMed: acetazolamide prescribing information, Chartwell RX, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=e8e48a25-5f6c-4b5a-a5f2-ee87aabea33b), versão de 2026-11-10; acessado em 2026-11-19). Sabe-se, de forma geral, que a acetazolamida inibe a anidrase carbônica, o que altera o equilíbrio ácido-base e iônico dos tecidos.

Uma ligação plausível, porém não verificada, é que o fármaco module o equilíbrio iônico e ácido-base no músculo esquelético, como ocorre em paralisias periódicas. Já a hipertermia maligna é impulsionada pela liberação desregulada de cálcio pelo receptor RyR1, e nenhum dado sustenta um papel da acetazolamida nesse mecanismo.

Portanto, a previsão se apoia somente na pontuação do modelo. Sem estudos que abordem diretamente a doença, ela deve ser tratada como hipótese a ser testada, não como achado.

## Evidências de Ensaios Clínicos

Atualmente não há ensaios clínicos relacionados registrados.

## Evidências da Literatura

Atualmente não há literatura relacionada.

<!-- review:begin br-lt-20261225-acetazolamida-1 -->

## Ensaios clínicos registrados no Brasil

Esta tabela lista os ensaios clínicos intervencionais registrados no ClinicalTrials.gov que indicam Acetazolamida como intervenção estudada e que têm pelo menos um centro de pesquisa no Brasil. Ela não é a mesma coisa que a seção “Evidências de Ensaios Clínicos” desta página: aquela seção trata dos ensaios das indicações previstas pelo modelo, sem filtro de país, enquanto esta tabela responde se o medicamento tem ensaios registrados no Brasil. Os títulos dos ensaios e os nomes dos centros são transcritos do registro e não foram traduzidos. O registro de um ensaio não é evidência de que o medicamento funcione para aquela indicação e não altera o nível de evidência nem a recomendação desta página.

| Número de registro | Título do ensaio | Fase | Situação | Participantes | Centro de pesquisa no Brasil | Período |
|------|------|------|------|------|------|------|
| [NCT07469722](https://clinicaltrials.gov/study/NCT07469722) | POcus INTERvention for Tailoring Diuretic Strategy in Acute Decompensated Heart Failure | Phase 2/3 | Not Yet Recruiting | 128 | Hospital de Clínicas de Porto Alegre | 2026-03-23 – 2028-07-01 |
| [NCT03720288](https://clinicaltrials.gov/study/NCT03720288) | Acetazolamide in Patients With Acute Heart Failure | Phase 3 | Unknown | 90 | Instituto do Coração - HMFMUSP | 2018-10-01 – 2020-10-01 |
| [NCT00804921](https://clinicaltrials.gov/study/NCT00804921) | Effectiveness of Oral Acetazolamide, Brimonidine Tartarate, and Anterior Chamber Paracentesis in Intraocular Pressure (IOP) After Bevacizumab | Phase 2 | Completed | – | School of Medicine - Clinical Hospital | – |

Fonte: ClinicalTrials.gov (filtro AREA[LocationCountry]Brazil AND AREA[StudyType]INTERVENTIONAL); 3 registros encontrados, 3 exibidos, em ordem de fase e número de participantes. Consultado em 2026-12-25.

<!-- review:end br-lt-20261225-acetazolamida-1 -->

## Informações de Comercialização no Brasil

<!-- licenses:begin -->

| Registro | Produto | Empresa detentora | Situação |
|------|------|------|------|
| 104970289 | DIAMOX | UNIÃO QUÍMICA FARMACÊUTICA NACIONAL S/A | Ativo |
| 107150117 | ZOLAMOX | CAZI QUIMICA FARMACEUTICA INDUSTRIA E COMERCIO LTD | Cancelado |
| 121100102 | DIAMOX | PFIZER BRASIL LTDA | Cancelado |

<!-- licenses:end -->

<!-- review:begin br-lic-20261201s-acetazolamida-2 -->

> **Correção de verificação (2026-12-01)**: Texto original: “Dos registros listados, 1 está válido e 2 estão cancelados.” Removidos números ou situação fixos dos registros (revisão de 2026-12-01): mudam com os dados semanais da ANVISA; os números e a situação atualizados estão no resumo rápido e na tabela de registros da seção de comercialização. Fonte: [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv).

<!-- review:end br-lic-20261201s-acetazolamida-2 -->

<!-- review:begin br-lf-20261225-acetazolamida-1 -->

## Resumo dos fatos dos registros no Brasil

Esta tabela é gerada pelo programa a partir dos dados abertos de medicamentos da ANVISA usados neste relatório. Os dados de Acetazolamida têm 3 registros: 1 vigente(s) e 2 cancelado(s). Os números da tabela contam apenas os registros vigentes, e o texto da coluna de itens é transcrito da ANVISA, sem tradução.

| Categoria | Item (como consta na ANVISA) | Registros vigentes |
|------|------|------|
| Classe terapêutica | DIURETICOS SIMPLES | 1 |
| Categoria regulatória | Novo | 1 |
| Composição | Monofármaco | 1 |
| Empresa detentora | 60665981000118 - UNIÃO QUÍMICA FARMACÊUTICA NACIONAL S/A | 1 |

Fonte: dados abertos de medicamentos da ANVISA, conforme os dados usados neste relatório; contagem sobre 1 registro vigente. O programa recalcula esta tabela sempre que os dados de registro mudam. Consultado em 2026-12-25.

<!-- review:end br-lf-20261225-acetazolamida-1 -->

## Considerações de Segurança

Consulte a bula para informações de segurança.

## Conclusão e Próximos Passos

**Decisão: Hold**

**Justificativa:**
- A previsão não tem nenhum ensaio clínico ou publicação que estude a doença, e não há base mecanística clara que ligue a inibição da anidrase carbônica à hipertermia maligna (nível L5).

**Para prosseguir, é necessário:**
- Revisão sistemática da literatura sobre acetazolamida e hipertermia maligna ou miopatias relacionadas ao RyR1
- Dados do mecanismo de ação e estudos pré-clínicos em modelos musculares
- Obtenção e análise da bula da ANVISA para avaliar advertências e contraindicações
- Avaliação da compatibilidade de vias de administração com o uso proposto

<!-- review:begin log -->

## Registro de verificação

Abaixo está o registro de verificação desta página: afirmações conferidas com os dados oficiais de registro (dados abertos de medicamentos da ANVISA). As correções se limitam a fatos básicos; as previsões do modelo, os níveis de evidência e as conclusões não foram reescritos. A frase que dizia não haver dados sobre o mecanismo de ação foi substituída por um trecho da bula oficial ou da base de dados citada (com tradução não oficial).

| Data da verificação | Item | Ação | Fonte |
|------|------|------|------|
| 2026-11-06 | Removido: “Embora o sistema confirme **5 registros ativos** na ANVISA, todos os campos de detalhe (número de registro, nome comercial, forma farmacêuti” | Não aparece mais após a regeneração do relatório (2026-11-16: o relatório foi regenerado em novembro de 2026 e não contém mais esta afirmação; antes: Corrigido) | [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-11-19 | Frase “não há dados sobre o mecanismo de ação” substituída por trecho da bula dos EUA | Frase sobre a falta de dados do mecanismo de ação substituída por um trecho com fonte | [DailyMed: acetazolamide prescribing information, Chartwell RX, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=e8e48a25-5f6c-4b5a-a5f2-ee87aabea33b) |
| 2026-12-01 | „, com registros ativos e cancelados no Brasil“ → „, com registros na ANVISA (situação e números atualizados no resumo rápido e na tabela de “ | Corrigido | [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-12-01 | „Dos registros listados, 1 está válido e 2 estão cancelados.“ → removido | Corrigido | [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-12-25 | Resumo dos fatos dos registros da ANVISA no Brasil (contagem sobre 1 registro vigente) | Seção com fontes acrescentada | [ANVISA — dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-12-25 | Ensaios registrados no Brasil: 3 (selecionados no ClinicalTrials.gov pelo país do centro de pesquisa) | Seção com fontes acrescentada | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Aviso de isenção de responsabilidade

Este conteúdo é apenas para fins de pesquisa e não constitui aconselhamento médico.
É necessária validação clínica antes de qualquer aplicação clínica.

---


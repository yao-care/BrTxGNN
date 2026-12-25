---
layout: default
title: Glatiramer
parent: Apenas Predição do Modelo (L5)
nav_order: 343
evidence_level: L5
indication_count: 1
last_modified_at: 2026-11-24
description: "Glatiramer: nova indicação prevista, Hemoglobinopatia (hemoglobinopathy) (nível de evidência L5). Indicação original: Imunomodulador"
monitor_inn: "glatiramer"
predicted_indications: ["hemoglobinopathy"]
---

# Glatiramer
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

## Glatirâmer: De imunomodulador a hemoglobinopatia
{: .text-alpha }

## Resumo em Uma Frase

O acetato de glatirâmer é um imunomodulador, originalmente registrado na ANVISA com a indicação genérica "imunomodulador" (uso conhecido em esclerose múltipla).
O modelo TxGNN prevê que pode ser eficaz para **hemoglobinopatia (hemoglobinopathy)**,
mas atualmente há **0 ensaios clínicos** e apenas **1 publicação** vinculada, que não aborda diretamente essa direção.

## Visão Geral Rápida

| Item | Conteúdo |
|------|------|
| Indicação Original | Imunomodulador |
| Nova Indicação Prevista | Hemoglobinopatia (hemoglobinopathy) |
| Pontuação de Previsão TxGNN | 0,9903 |
| Nível de Evidência | L5 |
| Situação no Mercado Brasileiro | Comercializado (registros ativos: 3 de 5) |
| Número de Registros | 5 (ativos: 3) |
| Decisão Recomendada | Hold |

## Por que Esta Previsão é Razoável?

Segundo a seção “Mechanism of Action” da bula aprovada pela FDA dos EUA (Prescribing Information) para Glatiramer (tradução não oficial): “O(s) mecanismo(s) pelo(s) qual(is) o acetato de glatirâmer exerce seus efeitos em pacientes com EM não é(são) totalmente compreendido(s). No entanto, acredita-se que o acetato de glatirâmer atue modificando processos imunológicos que se acredita serem responsáveis pela patogênese da EM.” Texto original em inglês: "The mechanism(s) by which glatiramer acetate exerts its effects in patients with MS are not fully understood. However, glatiramer acetate is thought to act by modifying immune processes that are believed to be responsible for the pathogenesis of MS." ([DailyMed: Glatopa (glatiramer acetate) prescribing information, Bryant Ranch Prepack](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=0679689e-8930-4d6a-b922-5125082b2716), versão de 2026-10-26; acessado em 2026-11-19). Segundo informações conhecidas, o glatirâmer é um imunomodulador usado na esclerose múltipla, mas os dados compilados para este relatório não permitem estabelecer uma via plausível que o ligue à fisiopatologia das hemoglobinopatias (por exemplo, desequilíbrio das cadeias de globina, polimerização da hemoglobina ou hemólise crônica).

A previsão se apoia apenas na pontuação elevada do modelo TxGNN (deep learning) (0,9903), que pode refletir semelhanças aprendidas pelo modelo entre doenças relacionadas, e não evidência biológica. A única publicação vinculada (PMID 28372806) descreve um caso de distúrbios imunes após a suspensão do natalizumabe em esclerose múltipla, em uma paciente que por acaso tinha histórico de beta-talassemia. Não avalia o glatirâmer como tratamento de hemoglobinopatia e, portanto, não oferece suporte direto nem indireto claro.

Assim, a razoabilidade biológica da previsão permanece não demonstrada e deve ser tratada como hipótese gerada por modelo.

## Evidências de Ensaios Clínicos

Atualmente não há ensaios clínicos relacionados registrados.

## Evidências da Literatura

| PMID | Ano | Tipo | Periódico | Principais Achados |
|------|-----|------|------|---------|
| [28372806](https://pubmed.ncbi.nlm.nih.gov/28372806/) | 2017 | Relato de caso/Revisão (inferido pelo título) | Revue neurologique | Caso de mulher de 35 anos com esclerose múltipla (e histórico de beta-talassemia, bulimia e asma) que apresentou múltiplos distúrbios imunes após a suspensão do natalizumabe. Não trata de glatirâmer em hemoglobinopatia. |

<!-- review:begin br-lt-20261225-glatiramer-1 -->

## Ensaios clínicos registrados no Brasil

Esta tabela lista os ensaios clínicos intervencionais registrados no ClinicalTrials.gov que indicam Glatiramer como intervenção estudada e que têm pelo menos um centro de pesquisa no Brasil. Ela não é a mesma coisa que a seção “Evidências de Ensaios Clínicos” desta página: aquela seção trata dos ensaios das indicações previstas pelo modelo, sem filtro de país, enquanto esta tabela responde se o medicamento tem ensaios registrados no Brasil. Os títulos dos ensaios e os nomes dos centros são transcritos do registro e não foram traduzidos. O registro de um ensaio não é evidência de que o medicamento funcione para aquela indicação e não altera o nível de evidência nem a recomendação desta página.

| Número de registro | Título do ensaio | Fase | Situação | Participantes | Centro de pesquisa no Brasil | Período |
|------|------|------|------|------|------|------|
| [NCT00078338](https://clinicaltrials.gov/study/NCT00078338) | Rebif® Versus Copaxone® in the Treatment of Relapsing Remitting Multiple Sclerosis | Phase 4 | Completed | 764 | Campus Ribeirao Preto Faculdade de Medicina de Sao Paolo | 2004-02-16 – 2006-11-28 |
| [NCT00677664](https://clinicaltrials.gov/study/NCT00677664) | Effects of Copaxone in the Retinal Function in Diabetic Patients After Panphotocoagulation | Phase 4 | Unknown | 30 | Federal University of Sao Paulo | 2006-07 – 2008-09 |
| [NCT01633112](https://clinicaltrials.gov/study/NCT01633112) | MS Study Evaluating Safety and Efficacy of Two Doses of Fingolimod Versus Copaxone | Phase 3 | Terminated | 1064 | Novartis Investigative Site | 2012-08-09 – 2018-04-30 |

Fonte: ClinicalTrials.gov (filtro AREA[LocationCountry]Brazil AND AREA[StudyType]INTERVENTIONAL); 3 registros encontrados, 3 exibidos, em ordem de fase e número de participantes. Consultado em 2026-12-25.

<!-- review:end br-lt-20261225-glatiramer-1 -->

## Informações de Comercialização no Brasil

<!-- licenses:begin -->

| Registro | Produto | Empresa detentora | Situação |
|------|------|------|------|
| 155730001 | COPAXONE | TEVA FARMACÊUTICA LTDA. | Ativo |
| 155730064 | ACETATO DE GLATIRÂMER | TEVA FARMACÊUTICA LTDA. | Ativo |
| 156260032 | GLAMETIX | LABORATÓRIOS BAGÓ DO BRASIL S/A | Ativo |
| 112130203 | COPAXONE | BIOSINTÉTICA FARMACÊUTICA LTDA | Cancelado |
| 155730056 | ACETATO DE GLATIRÂMER | TEVA FARMACÊUTICA LTDA. | Cancelado |

<!-- licenses:end -->

<!-- review:begin br-lf-20261225-glatiramer-1 -->

## Resumo dos fatos dos registros no Brasil

Esta tabela é gerada pelo programa a partir dos dados abertos de medicamentos da ANVISA usados neste relatório. Os dados de Glatiramer têm 5 registros: 3 vigente(s) e 2 cancelado(s). Os números da tabela contam apenas os registros vigentes, e o texto da coluna de itens é transcrito da ANVISA, sem tradução.

| Categoria | Item (como consta na ANVISA) | Registros vigentes |
|------|------|------|
| Classe terapêutica | IMUNOMODULADOR | 3 |
| Categoria regulatória | Novo | 1 |
| Categoria regulatória | Genérico | 1 |
| Categoria regulatória | Similar | 1 |
| Composição | Monofármaco | 3 |
| Empresa detentora | 05333542000108 - TEVA FARMACÊUTICA LTDA. | 2 |
| Empresa detentora | 04748181000947 - LABORATÓRIOS BAGÓ DO BRASIL S/A | 1 |

Fonte: dados abertos de medicamentos da ANVISA, conforme os dados usados neste relatório; contagem sobre 3 registros vigentes. O programa recalcula esta tabela sempre que os dados de registro mudam. Consultado em 2026-12-25.

<!-- review:end br-lf-20261225-glatiramer-1 -->

## Considerações de Segurança

- **Interações Medicamentosas**: foi identificada 1 interação de gravidade **Maior** com o **natalizumabe** (fonte: DDInter). Recomenda-se evitar ou avaliar cuidadosamente a associação.

Para advertências e contraindicações, consulte a bula.

## Conclusão e Próximos Passos

**Decisão: Hold**

**Justificativa:**
- A previsão se baseia somente na pontuação do modelo (nível L5), sem ensaios clínicos, sem mecanismo plausível e com literatura não relacionada à indicação prevista. Além disso, o medicamento tem registros na ANVISA (situação e números atualizados no resumo rápido e na tabela de registros).

<!-- review:begin br-lic-20261201s-glatiramer-1 -->

> **Correção de verificação (2026-12-01)**: Texto original: “Além disso, o medicamento é comercializado no Brasil, com 3 registros válidos de 3.” Removidos números ou situação fixos dos registros (revisão de 2026-12-01): mudam com os dados semanais da ANVISA; os números e a situação atualizados estão no resumo rápido e na tabela de registros da seção de comercialização. Fonte: [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv).

<!-- review:end br-lic-20261201s-glatiramer-1 -->

**Para prosseguir, é necessário:**
- Obter o mecanismo de ação do glatirâmer (por exemplo, via DrugBank) e analisar se há ligação com a fisiopatologia das hemoglobinopatias.
- Obter a bula na ANVISA para avaliar advertências e contraindicações (lacuna bloqueante para a triagem de segurança).
- Realizar busca sistemática de literatura e estudos pré-clínicos que sustentem a hipótese.
- Esclarecer a situação regulatória e a compatibilidade de via de administração e forma farmacêutica.
- Avaliar o risco da interação de gravidade maior com o natalizumabe, em especial em pacientes com esclerose múltipla.

<!-- review:begin br-lic-20261031-glatiramer-1 -->

> **Correção de verificação (2026-10-31)**: Texto original: “Esclarecer a situação regulatória (registros cancelados) e a compatibilidade de via de administração e forma farmacêutica.” Removido: a afirmação de que os registros estariam cancelados, vencidos ou inválidos não correspondia aos dados de registro (dados abertos de medicamentos da ANVISA, em 2026-10-31). Os números atualizados de registros estão no resumo rápido e nas informações de comercialização. Fonte: [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv).

<!-- review:end br-lic-20261031-glatiramer-1 -->

<!-- review:begin log -->

## Registro de verificação

Abaixo está o registro de verificação desta página: afirmações conferidas com os dados oficiais de registro (dados abertos de medicamentos da ANVISA). As correções se limitam a fatos básicos; as previsões do modelo, os níveis de evidência e as conclusões não foram reescritos. A frase que dizia não haver dados sobre o mecanismo de ação foi substituída por um trecho da bula oficial ou da base de dados citada (com tradução não oficial).

| Data da verificação | Item | Ação | Fonte |
|------|------|------|------|
| 2026-10-31 | Removido: “(registros cancelados)” | Corrigido (revisado em 2026-11-24; versão anterior guardada no registro) | [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-11-19 | Frase “não há dados sobre o mecanismo de ação” substituída por trecho da bula dos EUA | Frase sobre a falta de dados do mecanismo de ação substituída por um trecho com fonte | [DailyMed: Glatopa (glatiramer acetate) prescribing information, Bryant Ranch Prepack](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=0679689e-8930-4d6a-b922-5125082b2716) |
| 2026-12-01 | „Além disso, o medicamento é comercializado no Brasil, com 3 registros válidos de 3.“ → „Além disso, o medicamento tem registros na ANVISA (situação e números atualizados no resum“ | Corrigido | [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-12-25 | Resumo dos fatos dos registros da ANVISA no Brasil (contagem sobre 3 registros vigentes) | Seção com fontes acrescentada | [ANVISA — dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-12-25 | Ensaios registrados no Brasil: 3 (selecionados no ClinicalTrials.gov pelo país do centro de pesquisa) | Seção com fontes acrescentada | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Aviso de isenção de responsabilidade

Este conteúdo é apenas para fins de pesquisa e não constitui aconselhamento médico.
É necessária validação clínica antes de qualquer aplicação clínica.

---


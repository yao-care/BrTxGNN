---
layout: default
title: Zanamivir
parent: Apenas Predição do Modelo (L5)
nav_order: 678
evidence_level: L5
indication_count: 2
last_modified_at: 2026-11-24
description: "Zanamivir: nova indicação prevista, Pielonefrite (Pyelonephritis) (nível de evidência L5). Indicação original: Influenza"
monitor_inn: "Zanamivir"
predicted_indications: ["pyelonephritis", "disorder of tyrosine metabolism"]
---

# Zanamivir
{: .fs-9 }

Nível de evidência: **L5** | Indicações previstas: **2** 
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

## Zanamivir: Da influenza à pielonefrite (previsão sem evidências de suporte)
{: .text-alpha }

## Resumo em Uma Frase

Zanamivir é um inibidor da neuraminidase viral, originalmente usado no tratamento da influenza.
O modelo TxGNN prevê que pode ser eficaz para **Pielonefrite (Pyelonephritis)**, mas atualmente há **0 ensaios clínicos** e **0 publicações** apoiando esta direção; trata-se apenas de uma previsão computacional.

## Visão Geral Rápida

| Item | Conteúdo |
|------|------|
| Indicação Original | Influenza |
| Nova Indicação Prevista | Pielonefrite (Pyelonephritis) |
| Pontuação de Previsão TxGNN | 0,9984 |
| Nível de Evidência | L5 |
| Situação no Mercado Brasileiro | Comercializado (registros ativos: 1 de 1) |
| Número de Registros | 1 (ativos: 1) |
| Decisão Recomendada | Hold |

## Por que Esta Previsão é Razoável?

Segundo as seções “Mechanism of Action” e “Microbiology” da bula aprovada pela FDA dos EUA (Prescribing Information) para Zanamivir (tradução não oficial): “O zanamivir é um medicamento antiviral com atividade contra o vírus influenza. […] O zanamivir é um inibidor da neuraminidase (NA) do vírus influenza, uma enzima que libera partículas virais da membrana plasmática das células infectadas e promove a disseminação do vírus no trato respiratório. Em ensaios de inibição da neuraminidase, o zanamivir é ativo contra todos os subtipos da enzima NA, de N1 a N9.” Texto original em inglês: "Zanamivir is an antiviral drug with activity against influenza virus. […] Zanamivir is an inhibitor of influenza virus neuraminidase (NA), an enzyme that releases viral particles from the plasma membrane of infected cells and promotes virus spread in the respiratory tract. In neuraminidase inhibition assays, zanamivir is active against all NA enzyme subtypes N1 to N9." ([DailyMed: Relenza (zanamivir) prescribing information, A-S Medication Solutions](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b4e68930-4e6d-4d27-b1f0-abf60d12e28d), versão de 2026-07-23; acessado em 2026-11-19). Segundo informações conhecidas, o zanamivir é um inibidor da neuraminidase do vírus influenza, e sua eficácia em influenza é o uso original do fármaco.

Não foi identificado vínculo mecanístico plausível com a pielonefrite. Essa doença é tipicamente uma infecção bacteriana do rim, enquanto o alvo do zanamivir (a neuraminidase viral) não é o mecanismo central dessas infecções. A pontuação elevada do TxGNN (0,9984) vem do modelo TxGNN (deep learning) e pode refletir semelhanças que o modelo aprendeu entre doenças relacionadas, não evidência biológica, sem respaldo em ensaios clínicos ou literatura nos dados compilados. A previsão deve, portanto, ser tratada com cautela e considerada especulativa.

## Considerações sobre as Demais Previsões

As outras nove indicações previstas também têm nível de evidência L5 e recomendação Hold. Nenhuma tem ensaios clínicos.

| Posição | Indicação Prevista | Pontuação TxGNN | Observação |
|------|------|------|------|
| 2 | Distúrbio do metabolismo da tirosina | 0,9902 | Três artigos recuperados tratam de resistência à neuraminidase na influenza, sem relação biológica com a doença (correspondência por palavras-chave) |

## Evidências de Ensaios Clínicos

Atualmente não há ensaios clínicos relacionados registrados.

## Evidências da Literatura

Atualmente não há literatura relacionada para a indicação principal (pielonefrite).

<!-- review:begin br-lt-20261225-zanamivir-1 -->

## Ensaios clínicos registrados no Brasil

Esta tabela lista os ensaios clínicos intervencionais registrados no ClinicalTrials.gov que indicam Zanamivir como intervenção estudada e que têm pelo menos um centro de pesquisa no Brasil. Ela não é a mesma coisa que a seção “Evidências de Ensaios Clínicos” desta página: aquela seção trata dos ensaios das indicações previstas pelo modelo, sem filtro de país, enquanto esta tabela responde se o medicamento tem ensaios registrados no Brasil. Os títulos dos ensaios e os nomes dos centros são transcritos do registro e não foram traduzidos. O registro de um ensaio não é evidência de que o medicamento funcione para aquela indicação e não altera o nível de evidência nem a recomendação desta página.

| Número de registro | Título do ensaio | Fase | Situação | Participantes | Centro de pesquisa no Brasil | Período |
|------|------|------|------|------|------|------|
| [NCT01231620](https://clinicaltrials.gov/study/NCT01231620) | A Study of Intravenous Zanamivir Versus Oral Oseltamivir in Adults and Adolescents Hospitalized With Influenza | Phase 3 | Completed | 626 | GSK Investigational Site | 2011-01-15 – 2015-03-18 |
| [NCT05648448](https://clinicaltrials.gov/study/NCT05648448) | A Phase 2 Trial Comparing Antiviral Treatments in Early Symptomatic Influenza | Phase 2 | Recruiting | 3000 | Universidade Federal de Minas Gerais | 2023-02-22 – 2027-01-01 |
| [NCT01014988](https://clinicaltrials.gov/study/NCT01014988) | Safety Study to Assess IV Zanamivir for Treatment of Influenza Infection in Patients Who Are in Hospital | Phase 2 | Completed | 202 | GSK Investigational Site | 2009-11 – 2015-02 |

Fonte: ClinicalTrials.gov (filtro AREA[LocationCountry]Brazil AND AREA[StudyType]INTERVENTIONAL); 3 registros encontrados, 3 exibidos, em ordem de fase e número de participantes. Consultado em 2026-12-25.

<!-- review:end br-lt-20261225-zanamivir-1 -->

## Informações de Comercialização no Brasil

<!-- licenses:begin -->

| Registro | Produto | Empresa detentora | Situação |
|------|------|------|------|
| 101070263 | RELENZA | GLAXOSMITHKLINE BRASIL LTDA | Ativo |

<!-- licenses:end -->

<!-- review:begin br-lf-20261225-zanamivir-1 -->

## Resumo dos fatos dos registros no Brasil

Esta tabela é gerada pelo programa a partir dos dados abertos de medicamentos da ANVISA usados neste relatório. Os dados de Zanamivir têm 1 registro: 1 vigente(s) e 0 cancelado(s). Os números da tabela contam apenas os registros vigentes, e o texto da coluna de itens é transcrito da ANVISA, sem tradução.

| Categoria | Item (como consta na ANVISA) | Registros vigentes |
|------|------|------|
| Classe terapêutica | ANTIVIROTICOS | 1 |
| Categoria regulatória | Novo | 1 |
| Composição | Monofármaco | 1 |
| Empresa detentora | 33247743000110 - GLAXOSMITHKLINE BRASIL LTDA | 1 |

Fonte: dados abertos de medicamentos da ANVISA, conforme os dados usados neste relatório; contagem sobre 1 registro vigente. O programa recalcula esta tabela sempre que os dados de registro mudam. Consultado em 2026-12-25.

<!-- review:end br-lf-20261225-zanamivir-1 -->

## Considerações de Segurança

- **Contraindicações previstas pelo grafo de conhecimento** (não provêm de bula): epilepsia, doença pulmonar obstrutiva crônica (DPOC), DPOC grave de início precoce, doença brônquica e delírio. Convém confirmar esses itens na bula antes de qualquer uso.
- **Interações medicamentosas** (8 identificadas):
  - Insulina humana inalatória de ação rápida: gravidade **moderada**.
  - Claritromicina, loratadina, montelucaste, cetotifeno, fexofenadina, ibuprofeno e diclofenaco: gravidade não classificada.

Para as demais informações de segurança, consulte a bula.

## Conclusão e Próximos Passos

**Decisão: Hold**

**Justificativa:**
- A pontuação do TxGNN é alta, mas não há ensaios clínicos, literatura ou mecanismo plausível que sustentem o uso do zanamivir na pielonefrite.

<!-- review:begin br-lic-20261106-zanamivir-1 -->

> **Correção de verificação (2026-11-06)**: Texto original: “A pontuação do TxGNN é alta, mas não há ensaios clínicos, literatura ou mecanismo plausível que sustentem o uso do zanamivir na pielonefrite. O fármaco também não está registrado no Brasil.” Removido: a afirmação de que os registros estariam cancelados, vencidos ou inválidos não correspondia aos dados de registro (dados abertos de medicamentos da ANVISA, em 2026-11-06). Os números atualizados de registros estão no resumo rápido e nas informações de comercialização. Fonte: [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv).

<!-- review:end br-lic-20261106-zanamivir-1 -->

**Para prosseguir, é necessário:**
- Dados do mecanismo de ação (MOA) para avaliar o vínculo mecanístico.
- Bula da ANVISA com advertências e contraindicações, atualmente ausente e que impede a triagem de segurança.
- Evidência pré-clínica ou clínica de atividade em pielonefrite, ou a reavaliação de outras previsões com maior plausibilidade biológica.
- Análise de compatibilidade de via de administração. O zanamivir é usado principalmente por via inalatória, o que pode não ser adequado para infecção renal.

<!-- review:begin br-lic-20261106-zanamivir-2 -->

> **Correção de verificação (2026-11-06)**: Texto original: “O zanamivir é usado principalmente por via inalatória, o que pode não ser adequado para infecção renal. / Avaliação regulatória sobre a ausência de registro no Brasil.” Removido: a afirmação de que os registros estariam cancelados, vencidos ou inválidos não correspondia aos dados de registro (dados abertos de medicamentos da ANVISA, em 2026-11-06). Os números atualizados de registros estão no resumo rápido e nas informações de comercialização. Fonte: [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv).

<!-- review:end br-lic-20261106-zanamivir-2 -->

<!-- review:begin log -->

## Registro de verificação

Abaixo está o registro de verificação desta página: afirmações conferidas com os dados oficiais de registro (dados abertos de medicamentos da ANVISA). As correções se limitam a fatos básicos; as previsões do modelo, os níveis de evidência e as conclusões não foram reescritos. A frase que dizia não haver dados sobre o mecanismo de ação foi substituída por um trecho da bula oficial ou da base de dados citada (com tradução não oficial).

| Data da verificação | Item | Ação | Fonte |
|------|------|------|------|
| 2026-11-06 | Removido: “O fármaco também não está registrado no Brasil” | Corrigido (revisado em 2026-11-24; versão anterior guardada no registro) | [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-11-06 | Removido: “Avaliação regulatória sobre a ausência de registro no Brasil” | Corrigido (revisado em 2026-11-24; versão anterior guardada no registro) | [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-11-19 | Frase “não há dados sobre o mecanismo de ação” substituída por trecho da bula dos EUA | Frase sobre a falta de dados do mecanismo de ação substituída por um trecho com fonte | [DailyMed: Relenza (zanamivir) prescribing information, A-S Medication Solutions](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b4e68930-4e6d-4d27-b1f0-abf60d12e28d) |
| 2026-12-25 | Resumo dos fatos dos registros da ANVISA no Brasil (contagem sobre 1 registro vigente) | Seção com fontes acrescentada | [ANVISA — dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-12-25 | Ensaios registrados no Brasil: 3 (selecionados no ClinicalTrials.gov pelo país do centro de pesquisa) | Seção com fontes acrescentada | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Aviso de isenção de responsabilidade

Este conteúdo é apenas para fins de pesquisa e não constitui aconselhamento médico.
É necessária validação clínica antes de qualquer aplicação clínica.

---


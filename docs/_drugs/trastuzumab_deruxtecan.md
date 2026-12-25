---
layout: default
title: Trastuzumab Deruxtecan
parent: Apenas Predição do Modelo (L5)
nav_order: 652
evidence_level: L5
indication_count: 1
last_modified_at: 2026-11-24
description: "Trastuzumab Deruxtecan: nova indicação prevista, Osteoporose induzida por fármacos (drug-induced osteoporosis) (nível de evidência L5). Indicação original: Antineoplásico"
monitor_inn: "trastuzumab deruxtecan"
predicted_indications: ["drug-induced osteoporosis"]
---

# Trastuzumab Deruxtecan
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

## Trastuzumabe deruxtecana: De antineoplásico (HER2) para osteoporose induzida por fármacos
{: .text-alpha }

## Resumo em Uma Frase

Trastuzumabe deruxtecana (ENHERTU) é um conjugado anticorpo-fármaco registrado na ANVISA com indicação genérica de "antineoplásico".
O modelo TxGNN prevê que pode ser eficaz para **Osteoporose induzida por fármacos (drug-induced osteoporosis)**,
mas atualmente há **0 ensaios clínicos** e **0 publicações** apoiando esta direção. A previsão é puramente computacional.

## Visão Geral Rápida

| Item | Conteúdo |
|------|------|
| Indicação Original | Antineoplásico |
| Nova Indicação Prevista | Osteoporose induzida por fármacos (drug-induced osteoporosis) |
| Pontuação de Previsão TxGNN | 0,9931 |
| Nível de Evidência | L5 |
| Situação no Mercado Brasileiro | Comercializado (registros ativos: 1 de 1) |
| Número de Registros | 1 (ativos: 1) |
| Decisão Recomendada | Hold |

## Por que Esta Previsão é Razoável?

Segundo a seção “Mechanism of Action” da bula aprovada pela FDA dos EUA (Prescribing Information) para Trastuzumab Deruxtecan (tradução não oficial): “O fam-trastuzumabe deruxtecana-nxki é um conjugado anticorpo-fármaco direcionado ao HER2. O anticorpo é uma IgG1 anti-HER2 humanizada. A molécula pequena, DXd, é um inibidor da topoisomerase I ligado ao anticorpo por um ligante clivável.” Texto original em inglês: "Fam-trastuzumab deruxtecan-nxki is a HER2-directed antibody-drug conjugate. The antibody is a humanized anti-HER2 IgG1. The small molecule, DXd, is a topoisomerase I inhibitor attached to the antibody by a cleavable linker." ([DailyMed: Enhertu (fam-trastuzumab deruxtecan-nxki) prescribing information, Daiichi Sankyo Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=7e67e73e-ddf4-4e4d-8b50-09d7514910b6), versão de 2026-05-15; acessado em 2026-11-19). Segundo informações conhecidas, o trastuzumabe deruxtecana é um conjugado anticorpo-fármaco dirigido ao HER2, com carga citotóxica inibidora da topoisomerase I (deruxtecana), usado em oncologia.

Não há vínculo mecanístico claro entre o direcionamento ao HER2 ou a inibição da topoisomerase I e o metabolismo ósseo, a regulação de osteoblastos/osteoclastos ou as vias envolvidas na perda óssea induzida por fármacos. A pontuação alta do TxGNN (0,9931) é apenas uma previsão computacional, sem respaldo de ensaios ou literatura.

Além disso, um ADC citotóxico é biologicamente improvável como tratamento de uma condição óssea crônica e não maligna: toxicidades conhecidas (doença pulmonar intersticial, mielossupressão, náusea, disfunção cardíaca) provavelmente superariam qualquer benefício especulativo. A própria terapia oncológica (por exemplo, falência ovariana por quimioterapia ou uso concomitante de corticoides) pode contribuir para a perda óssea, o que torna mais provável que o escore do modelo TxGNN (deep learning) reflita semelhanças que o modelo aprendeu entre doenças relacionadas, e não evidência biológica, do que um sinal terapêutico real.

## Informações de Comercialização no Brasil

<!-- licenses:begin -->

| Registro | Produto | Empresa detentora | Situação |
|------|------|------|------|
| 104540191 | ENHERTU | DAIICHI SANKYO BRASIL FARMACÊUTICA LTDA | Ativo |

<!-- licenses:end -->

## Citotoxicidade

| Item | Conteúdo |
|------|------|
| Classificação de Citotoxicidade | Conjugado anticorpo-fármaco (terapia alvo dirigida ao HER2) com carga citotóxica inibidora da topoisomerase I |
| Risco de Mielossupressão | Médio a alto (mielossupressão é toxicidade conhecida da classe; sem dados quantitativos nos dados compilados) |
| Classificação de Emetogenicidade | Média a alta (náusea é toxicidade conhecida) |
| Itens de Monitoramento | Hemograma completo com diferencial, função hepática e renal, função cardíaca (fração de ejeção), avaliação respiratória para doença pulmonar intersticial |
| Proteção no Manuseio | Seguir os regulamentos de manuseio de medicamentos citotóxicos. Consulte as advertências e precauções na bula |

<!-- review:begin br-lf-20261225-trastuzumab_deruxtecan-1 -->

## Resumo dos fatos dos registros no Brasil

Esta tabela é gerada pelo programa a partir dos dados abertos de medicamentos da ANVISA usados neste relatório. Os dados de Trastuzumab Deruxtecan têm 1 registros: 1 vigentes e 0 cancelados. Os números da tabela contam apenas os registros vigentes, e o texto da coluna de itens é transcrito da ANVISA, sem tradução.

| Categoria | Item (como consta na ANVISA) | Registros vigentes |
|------|------|------|
| Classe terapêutica | ANTINEOPLASICO | 1 |
| Categoria regulatória | Biológico | 1 |
| Composição | Monofármaco | 1 |
| Empresa detentora | 60874187000184 - DAIICHI SANKYO BRASIL FARMACÊUTICA LTDA | 1 |

Fonte: dados abertos de medicamentos da ANVISA, conforme os dados usados neste relatório; contagem sobre os 1 registros vigentes. O programa recalcula esta tabela sempre que os dados de registro mudam. Consultado em 2026-12-25.

<!-- review:end br-lf-20261225-trastuzumab_deruxtecan-1 -->

## Considerações de Segurança

- **Interações Medicamentosas**: foram identificadas 42 interações no total. Entre as principais:
  - **Gravidade maior**: deferiprona, samário (153Sm) lexidronam, adalimumabe, baricitinibe, certolizumabe pegol, cladribina, leflunomida, natalizumabe.
  - **Gravidade moderada**: palifermina, cloreto de estrôncio Sr-89, roflumilaste, cloranfenicol (inclusive oftálmico), alefacepte, alentuzumabe, anaquinra, azatioprina, canaquinumabe, fumarato de dimetila, niraparibe.
  - Muitas dessas interações envolvem imunossupressores ou fármacos mielossupressores, com risco aditivo de supressão da medula óssea e infecções.

Consulte a bula para as demais informações de segurança, como advertências e contraindicações.

## Conclusão e Próximos Passos

**Decisão: Hold**

**Justificativa:**
A previsão se baseia exclusivamente na pontuação do modelo (L5), sem ensaios clínicos, sem literatura e sem vínculo mecanístico plausível. O perfil de toxicidade de um ADC citotóxico torna a relação risco-benefício desfavorável para uma condição óssea crônica.

<!-- review:begin br-lic-20261106-trastuzumab_deruxtecan-2 -->

> **Correção de verificação (2026-11-06)**: Texto original: “O perfil de toxicidade de um ADC citotóxico torna a relação risco-benefício desfavorável para uma condição óssea crônica. Além disso, o único registro no Brasil está cancelado.” Removido: a afirmação de que os registros estariam cancelados, vencidos ou inválidos não correspondia aos dados de registro (dados abertos de medicamentos da ANVISA, em 2026-11-06). Os números atualizados de registros estão no resumo rápido e nas informações de comercialização. Fonte: [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv).

<!-- review:end br-lic-20261106-trastuzumab_deruxtecan-2 -->

**Para prosseguir, é necessário:**
- Dados de mecanismo de ação (MOA) e análise de plausibilidade biológica entre HER2/topoisomerase I e o metabolismo ósseo
- Evidências pré-clínicas ou clínicas que apoiem a indicação
- Bula atualizada da ANVISA, com advertências e contraindicações
- Esclarecimento da situação regulatória atual
- Avaliação de viabilidade da via de administração e da população-alvo

<!-- review:begin br-lic-20261031-trastuzumab_deruxtecan-1 -->

> **Correção de verificação (2026-10-31)**: Texto original: “Esclarecimento da situação regulatória atual (registro cancelado)” Removido: a afirmação de que os registros estariam cancelados, vencidos ou inválidos não correspondia aos dados de registro (dados abertos de medicamentos da ANVISA, em 2026-10-31). Os números atualizados de registros estão no resumo rápido e nas informações de comercialização. Fonte: [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv).

<!-- review:end br-lic-20261031-trastuzumab_deruxtecan-1 -->

<!-- review:begin log -->

## Registro de verificação

Abaixo está o registro de verificação desta página: afirmações conferidas com os dados oficiais de registro (dados abertos de medicamentos da ANVISA). As correções se limitam a fatos básicos; as previsões do modelo, os níveis de evidência e as conclusões não foram reescritos. A frase que dizia não haver dados sobre o mecanismo de ação foi substituída por um trecho da bula oficial ou da base de dados citada (com tradução não oficial).

| Data da verificação | Item | Ação | Fonte |
|------|------|------|------|
| 2026-10-31 | Removido: “(registro cancelado)” | Corrigido (revisado em 2026-11-24; versão anterior guardada no registro) | [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-11-06 | Removido: “Além disso, o único registro no Brasil está cancelado” | Corrigido (revisado em 2026-11-24; versão anterior guardada no registro) | [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-11-19 | Frase “não há dados sobre o mecanismo de ação” substituída por trecho da bula dos EUA | Frase sobre a falta de dados do mecanismo de ação substituída por um trecho com fonte | [DailyMed: Enhertu (fam-trastuzumab deruxtecan-nxki) prescribing information, Daiichi Sankyo Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=7e67e73e-ddf4-4e4d-8b50-09d7514910b6) |
| 2026-12-25 | Resumo dos fatos dos registros da ANVISA no Brasil (contagem sobre 1 registros vigentes) | Seção com fontes acrescentada | [ANVISA — dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |

<!-- review:end log -->

## Aviso de isenção de responsabilidade

Este conteúdo é apenas para fins de pesquisa e não constitui aconselhamento médico.
É necessária validação clínica antes de qualquer aplicação clínica.

---


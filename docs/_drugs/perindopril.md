---
layout: default
title: Perindopril
parent: Apenas Predição do Modelo (L5)
nav_order: 518
evidence_level: L5
indication_count: 4
last_modified_at: 2026-12-01
description: "Perindopril: nova indicação prevista, Doença renal hipertensiva maligna (malignant hypertensive renal disea… (nível de evidência L5). Indicação original: Anti-hipertensivos"
monitor_inn: "perindopril"
predicted_indications: ["malignant hypertensive renal disease", "pulmonary hypertension owing to lung disease and/or hypoxia", "pulmonary hypertension with unclear multifactorial mechanism", "Braddock syndrome"]
---

# Perindopril
{: .fs-9 }

Nível de evidência: **L5** | Indicações previstas: **4** 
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

## Perindopril: Da hipertensão arterial à doença renal hipertensiva maligna
{: .text-alpha }

## Resumo em Uma Frase

Perindopril é um inibidor da enzima conversora de angiotensina (IECA), originalmente usado como anti-hipertensivo.
O modelo TxGNN prevê que pode ser eficaz para **doença renal hipertensiva maligna (malignant hypertensive renal disease)**,
mas atualmente há **0 ensaios clínicos** e **1 publicação** (sem relevância direta) associados a esta direção. A previsão se apoia essencialmente no modelo e na plausibilidade mecanística.

## Visão Geral Rápida

| Item | Conteúdo |
|------|------|
| Indicação Original | Anti-hipertensivos |
| Nova Indicação Prevista | Doença renal hipertensiva maligna (malignant hypertensive renal disease) |
| Pontuação de Previsão TxGNN | 0,9977 |
| Nível de Evidência | L5 |
| Situação no Mercado Brasileiro | Comercializado (registros ativos: 6 de 11) |
| Número de Registros | 11 (ativos: 6) |
| Decisão Recomendada | Hold |

## Por que Esta Previsão é Razoável?

Segundo a seção “Mechanism of Action” da bula aprovada pela FDA dos EUA (Prescribing Information) para Perindopril (tradução não oficial): “O erbumina de perindopril é um pró-fármaco do perindoprilato, que inibe a ECA em seres humanos e animais. Acredita-se que o mecanismo pelo qual o perindoprilato reduz a pressão arterial seja principalmente a inibição da atividade da ECA.” Texto original em inglês: "Perindopril erbumine is a pro-drug for perindoprilat, which inhibits ACE in human subjects and animals. The mechanism through which perindoprilat lowers blood pressure is believed to be primarily inhibition of ACE activity." ([DailyMed: perindopril erbumine prescribing information, Aurobindo Pharma Limited](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=87768fbf-7c63-47da-8925-0316f343d6ef), versão de 2024-03-13; acessado em 2026-12-01). Segundo informações conhecidas, o perindopril é um IECA: bloqueia a formação de angiotensina II, reduzindo a pressão arterial e a pressão intraglomerular. Sua eficácia na hipertensão está estabelecida, e os IECA são amplamente reconhecidos também pela proteção renal.

A hipertensão e a lesão renal hipertensiva compartilham a mesma via fisiopatológica (sistema renina-angiotensina-aldosterona), o que torna a previsão biologicamente plausível. Contudo, não há evidência específica para a nefropatia hipertensiva maligna. A pontuação elevada do modelo provavelmente reflete a indicação já existente para hipertensão e a proximidade na rede de conhecimento, e não evidência nova.

O único artigo associado (PMID 36382821) trata da função do rim único após nefrectomia por câncer renal e não tem relevância direta com esta indicação.

## Evidências de Ensaios Clínicos

Atualmente não há ensaios clínicos relacionados registrados.

## Evidências da Literatura

| PMID | Ano | Tipo | Periódico | Principais Achados |
|------|-----|------|------|---------|
| [36382821](https://pubmed.ncbi.nlm.nih.gov/36382821/) | 2022 | Estudo observacional (inferido pelo título) | Urologiia | Função do rim solitário após nefrectomia por câncer renal; sem relevância direta para o perindopril ou para a nefropatia hipertensiva maligna |

## Informações de Comercialização no Brasil

<!-- licenses:begin -->

| Registro | Produto | Empresa detentora | Situação |
|------|------|------|------|
| 102351261 | PERINDOPRIL ERBUMINA + INDAPAMIDA | EMS S/A | Ativo |
| 112780074 | ACERTIL | LABORATÓRIOS SERVIER DO BRASIL LTDA | Ativo |
| 112780075 | ACERTANLO | LABORATÓRIOS SERVIER DO BRASIL LTDA | Ativo |
| 112780077 | ACERTALIX | LABORATÓRIOS SERVIER DO BRASIL LTDA | Ativo |
| 112780084 | TRIPLIXAM | LABORATÓRIOS SERVIER DO BRASIL LTDA | Ativo |
| 123520206 | PERINDOPRIL ERBUMINA | RANBAXY FARMACÊUTICA LTDA | Ativo |
| 105250036 | PERICOR | TORRENT DO BRASIL LTDA | Cancelado |
| 105250037 | PERINDOPRIL | TORRENT DO BRASIL LTDA | Cancelado |
| 110130257 | PERICARD PLUS | GLENMARK FARMACÊUTICA LTDA | Cancelado |
| 112780051 | COVERSYL | LABORATÓRIOS SERVIER DO BRASIL LTDA | Cancelado |
| 112780056 | COVERSYL PLUS | LABORATÓRIOS SERVIER DO BRASIL LTDA | Cancelado |

<!-- licenses:end -->

<!-- review:begin br-lic-20261124b-perindopril-1 -->

> **Correção de verificação (2026-11-24)**: Texto original: “Há ainda um sexto registro (TRIPLIXAM, inibidores da ECA, associações), também cancelado.” Removido: entre os registros citados como cancelados há registros que constam como ativos nos dados abertos de medicamentos da ANVISA (situação de 2026-11-23); a tabela de registros desta seção agora é gerada por programa a partir desses dados (os ativos primeiro), e os números atualizados estão no resumo rápido. Fonte: [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv).

<!-- review:end br-lic-20261124b-perindopril-1 -->

<!-- review:begin br-lf-20261225-perindopril-1 -->

## Resumo dos fatos dos registros no Brasil

Esta tabela é gerada pelo programa a partir dos dados abertos de medicamentos da ANVISA usados neste relatório. Os dados de Perindopril têm 11 registros: 6 vigente(s) e 5 cancelado(s). Os números da tabela contam apenas os registros vigentes, e o texto da coluna de itens é transcrito da ANVISA, sem tradução.

| Categoria | Item (como consta na ANVISA) | Registros vigentes |
|------|------|------|
| Classe terapêutica | ANTI-HIPERTENSIVOS | 4 |
| Classe terapêutica | INIBIDORES DA ENZIMA CONVERSORA DA ANGIOTENSINA, ASSOCIAÇÕES | 1 |
| Classe terapêutica | ANTI-HIPERTENSIVOS SIMPLES | 1 |
| Categoria regulatória | Novo | 4 |
| Categoria regulatória | Genérico | 2 |
| Composição | Associação | 4 |
| Composição | Monofármaco | 2 |
| Empresa detentora | 42374207000176 - LABORATÓRIOS SERVIER DO BRASIL LTDA | 4 |
| Empresa detentora | 57507378000365 - EMS S/A | 1 |
| Empresa detentora | 73663650000190 - RANBAXY FARMACÊUTICA LTDA | 1 |

Fonte: dados abertos de medicamentos da ANVISA, conforme os dados usados neste relatório; contagem sobre 6 registros vigentes. O programa recalcula esta tabela sempre que os dados de registro mudam. Consultado em 2026-12-25.

<!-- review:end br-lf-20261225-perindopril-1 -->

## Considerações de Segurança

- **Contraindicações e doenças associadas (grafo de conhecimento TxGNN, não extraídas da bula)**: doença renal, doença hepática, doença da vesícula biliar, angioedema (incluindo adquirido, hereditário e induzido por bloqueadores do sistema renina-angiotensina-aldosterona), neutropenia, agranulocitose, distúrbio hipotensivo, doença do tecido conjuntivo, doença óssea, doença da cartilagem, obstrução da artéria renal, piureter.
- **Interações Medicamentosas**: 213 interações registradas. Entre as de gravidade **maior** estão **citrato de potássio** e **bicarbonato de potássio** (risco de hiperpotassemia). As demais amostras são de gravidade moderada, incluindo corticosteroides (hidrocortisona, dexametasona, betametasona, budesonida, triamcinolona), antidiabéticos (metformina, alogliptina, saxagliptina, canagliflozina, dapagliflozina, empagliflozina, clorpropamida), ácido acetilsalicílico, morfina, bupropiona e dronabinol.
- **Pontos de atenção específicos**: em estenose bilateral da artéria renal ou rim único estenótico, os IECA podem precipitar lesão renal aguda. Relatos de caso na literatura descrevem angioedema potencialmente fatal associado a IECA.

## Conclusão e Próximos Passos

**Decisão: Hold**

**Justificativa:**
- A previsão tem pontuação alta no modelo TxGNN (deep learning) (0,9977), mas não há ensaios clínicos nem literatura relevante para a doença renal hipertensiva maligna (nível L4). O medicamento está comercializado no Brasil (6 registros válidos de 11), e a segurança renal exige cautela.

**Para prosseguir, é necessário:**
- Obter e analisar a bula na ANVISA (advertências e contraindicações), ainda indisponível.
- Complementar os dados de mecanismo de ação (DrugBank).
- Realizar revisão sistemática da literatura clínica sobre IECA em nefropatia hipertensiva maligna.
- Avaliar o risco renal (estenose de artéria renal, hiperpotassemia) e a situação regulatória.
- Se o interesse for mantido, considerar a indicação alternativa: hipertensão pulmonar por doença pulmonar e/ou hipóxia (há apenas estudos pré-clínicos em ratos, nível L4), também em *Hold*.

<!-- review:begin br-lic-20261106-perindopril-1 -->

> **Correção de verificação (2026-11-06)**: Texto original: “Avaliar o risco renal (estenose de artéria renal, hiperpotassemia) e a situação regulatória, já que não há registro válido no Brasil.” Removido: a afirmação de que os registros estariam cancelados, vencidos ou inválidos não correspondia aos dados de registro (dados abertos de medicamentos da ANVISA, em 2026-11-06). Os números atualizados de registros estão no resumo rápido e nas informações de comercialização. Fonte: [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv).

<!-- review:end br-lic-20261106-perindopril-1 -->

<!-- review:begin log -->

## Registro de verificação

Abaixo está o registro de verificação desta página: afirmações conferidas com os dados oficiais de registro (dados abertos de medicamentos da ANVISA). As correções se limitam a fatos básicos; as previsões do modelo, os níveis de evidência e as conclusões não foram reescritos. A frase que dizia não haver dados sobre o mecanismo de ação foi substituída por um trecho da bula oficial ou da base de dados citada (com tradução não oficial).

| Data da verificação | Item | Ação | Fonte |
|------|------|------|------|
| 2026-11-06 | Removido: “já que não há registro válido no Brasil” | Corrigido (revisado em 2026-11-24; versão anterior guardada no registro) | [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-11-24 | Removido: “Há ainda um sexto registro (TRIPLIXAM, inibidores da ECA, associações), também cancelado.” | Corrigido | [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-12-01 | Frase “não há dados sobre o mecanismo de ação” substituída por trecho da bula dos EUA | Frase sobre a falta de dados do mecanismo de ação substituída por um trecho com fonte | [DailyMed: perindopril erbumine prescribing information, Aurobindo Pharma Limited](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=87768fbf-7c63-47da-8925-0316f343d6ef) |
| 2026-12-25 | Resumo dos fatos dos registros da ANVISA no Brasil (contagem sobre 6 registros vigentes) | Seção com fontes acrescentada | [ANVISA — dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |

<!-- review:end log -->

## Aviso de isenção de responsabilidade

Este conteúdo é apenas para fins de pesquisa e não constitui aconselhamento médico.
É necessária validação clínica antes de qualquer aplicação clínica.

---


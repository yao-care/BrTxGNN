---
layout: default
title: Enalaprilat
parent: Apenas Predição do Modelo (L5)
nav_order: 288
evidence_level: L5
indication_count: 1
last_modified_at: 2026-11-24
description: "Enalaprilat: nova indicação prevista, Glaucoma Hereditário Primário (Primary Hereditary Glaucoma) (nível de evidência L5). Indicação original: Anti-hipertensivos"
monitor_inn: "enalaprilat"
predicted_indications: ["primary hereditary glaucoma"]
---

# Enalaprilat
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

## Enalaprilato: De anti-hipertensivo para glaucoma hereditário primário
{: .text-alpha }

## Resumo em Uma Frase

Enalaprilato é um inibidor da enzima conversora de angiotensina (ECA), originalmente registrado no Brasil como anti-hipertensivo (marca RENITEC).
O modelo TxGNN prevê que pode ser eficaz para **Glaucoma Hereditário Primário (Primary Hereditary Glaucoma)**,
mas atualmente há **0 ensaios clínicos** e **0 publicações** apoiando esta direção; a previsão se baseia apenas na pontuação do modelo.

## Visão Geral Rápida

| Item | Conteúdo |
|------|------|
| Indicação Original | Anti-hipertensivos |
| Nova Indicação Prevista | Glaucoma Hereditário Primário (Primary Hereditary Glaucoma) |
| Pontuação de Previsão TxGNN | 0,9909 |
| Nível de Evidência | L5 |
| Situação no Mercado Brasileiro | Comercializado (registros ativos: 1 de 1) |
| Número de Registros | 1 (ativos: 1) |
| Decisão Recomendada | Hold |

## Por que Esta Previsão é Razoável?

Segundo a seção “Mechanism of Action” da bula aprovada pela FDA dos EUA (Prescribing Information) para Enalaprilat (tradução não oficial): “O enalaprilato intravenoso, ou o enalapril oral, após hidrólise a enalaprilato, inibe a ECA em seres humanos e animais. A ECA é uma peptidil dipeptidase que catalisa a conversão da angiotensina I na substância vasoconstritora angiotensina II.” Texto original em inglês: "Intravenous enalaprilat, or oral enalapril, after hydrolysis to enalaprilat, inhibits ACE in human subjects and animals. ACE is a peptidyl dipeptidase that catalyzes the conversion of angiotensin I to the vasoconstrictor substance, angiotensin II." ([DailyMed: enalaprilat prescribing information, Dr. Reddys Laboratories Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=5d398da1-020c-ccb1-a775-ce8e0b29d621), versão de 2024-06-07; acessado em 2026-11-19). Segundo informações conhecidas, o enalaprilato é um inibidor da ECA (a enzima conversora de angiotensina, alvo ACE) e é a forma ativa do enalapril, usado para tratar hipertensão. Ao inibir a ECA, reduz a formação de angiotensina II.

Existem componentes do sistema renina-angiotensina em tecidos oculares, e já se propôs que a inibição da ECA possa influenciar a dinâmica do humor aquoso e a pressão intraocular. Esse é o único elo mecanístico plausível entre a indicação original (hipertensão) e a nova (glaucoma).

Esse vínculo, porém, é especulativo. O glaucoma hereditário primário (congênito/do desenvolvimento) costuma decorrer de anomalias genéticas do ângulo da câmara anterior (por exemplo, variantes em *CYP1B1* e *MYOC*), e não de um mecanismo ligado à hipertensão arterial. Além disso, o enalaprilato é uma formulação intravenosa, o que torna duvidosa sua adequação ao uso ocular crônico. A previsão, portanto, deve ser tratada como hipótese a validar, não como achado.

## Evidências de Ensaios Clínicos

Atualmente não há ensaios clínicos relacionados registrados.

## Evidências da Literatura

Atualmente não há literatura relacionada.

## Informações de Comercialização no Brasil

<!-- licenses:begin -->

| Registro | Produto | Empresa detentora | Situação |
|------|------|------|------|
| 100290031 | RENITEC | ORGANON FARMACÊUTICA LTDA. | Ativo |

<!-- licenses:end -->

<!-- review:begin br-lf-20261225-enalaprilat-1 -->

## Resumo dos fatos dos registros no Brasil

Esta tabela é gerada pelo programa a partir dos dados abertos de medicamentos da ANVISA usados neste relatório. Os dados de Enalaprilat têm 1 registros: 1 vigentes e 0 cancelados. Os números da tabela contam apenas os registros vigentes, e o texto da coluna de itens é transcrito da ANVISA, sem tradução.

| Categoria | Item (como consta na ANVISA) | Registros vigentes |
|------|------|------|
| Classe terapêutica | ANTI-HIPERTENSIVOS | 1 |
| Categoria regulatória | Novo | 1 |
| Composição | Associação | 1 |
| Empresa detentora | 45987013000134 - ORGANON FARMACÊUTICA LTDA. | 1 |

Fonte: dados abertos de medicamentos da ANVISA, conforme os dados usados neste relatório; contagem sobre os 1 registros vigentes. O programa recalcula esta tabela sempre que os dados de registro mudam. Consultado em 2026-12-25.

<!-- review:end br-lf-20261225-enalaprilat-1 -->

## Considerações de Segurança

- **Contraindicações (associações no grafo de conhecimento, não texto de bula)**: o grafo de conhecimento do TxGNN (PrimeKG) registra contraindicação com angioedema em suas diversas formas: angioedema, angioedema adquirido, angioedema induzido por bloqueadores do sistema renina-angiotensina-aldosterona, angioedema não histaminérgico, angioedema hereditário e angioedema hereditário com deficiência de C1-inibidor.
- **Interações Medicamentosas**: foi registrada 1 entrada, de natureza farmacológica e não de interação entre fármacos: o alvo ECA (gene *ACE*), que é o próprio mecanismo do enalaprilato. Não há dados suficientes para avaliar a segurança nesta nova indicação.

Para as demais informações de segurança, consulte a bula.

## Conclusão e Próximos Passos

**Decisão: Hold**

**Justificativa:**
- A única sustentação é a alta pontuação do modelo (0,9909), sem nenhum ensaio clínico ou publicação. O mecanismo é especulativo e pouco conectado às causas genéticas do glaucoma hereditário primário.

<!-- review:begin br-lic-20261106-enalaprilat-1 -->

> **Correção de verificação (2026-11-06)**: Texto original: “O mecanismo é especulativo e pouco conectado às causas genéticas do glaucoma hereditário primário. Além disso, o produto está com registro cancelado no Brasil e é de uso intravenoso.” Removido: a afirmação de que os registros estariam cancelados, vencidos ou inválidos não correspondia aos dados de registro (dados abertos de medicamentos da ANVISA, em 2026-11-06). Os números atualizados de registros estão no resumo rápido e nas informações de comercialização. Fonte: [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv).

<!-- review:end br-lic-20261106-enalaprilat-1 -->

**Para prosseguir, é necessário:**
- Obter dados do mecanismo de ação (por exemplo, via DrugBank) e avaliar a relevância do sistema renina-angiotensina ocular no glaucoma hereditário.
- Realizar estudos pré-clínicos e revisão da literatura sobre inibidores da ECA e pressão intraocular.
- Obter e analisar a bula na ANVISA (advertências e contraindicações), pois esses dados ainda não estão disponíveis.
- Avaliar a viabilidade de via de administração e formulação adequadas ao uso ocular, já que o enalaprilato é intravenoso.
- Considerar o risco de angioedema, contraindicação registrada no grafo de conhecimento.
- Esclarecer a situação regulatória.

<!-- review:begin br-lic-20261106-enalaprilat-2 -->

> **Correção de verificação (2026-11-06)**: Texto original: “Esclarecer a situação regulatória, dado que o único registro no Brasil está cancelado.” Removido: a afirmação de que os registros estariam cancelados, vencidos ou inválidos não correspondia aos dados de registro (dados abertos de medicamentos da ANVISA, em 2026-11-06). Os números atualizados de registros estão no resumo rápido e nas informações de comercialização. Fonte: [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv).

<!-- review:end br-lic-20261106-enalaprilat-2 -->

<!-- review:begin log -->

## Registro de verificação

Abaixo está o registro de verificação desta página: afirmações conferidas com os dados oficiais de registro (dados abertos de medicamentos da ANVISA). As correções se limitam a fatos básicos; as previsões do modelo, os níveis de evidência e as conclusões não foram reescritos. A frase que dizia não haver dados sobre o mecanismo de ação foi substituída por um trecho da bula oficial ou da base de dados citada (com tradução não oficial).

| Data da verificação | Item | Ação | Fonte |
|------|------|------|------|
| 2026-11-06 | Removido: “Além disso, o produto está com registro cancelado no Brasil e é de uso intravenoso” | Corrigido (revisado em 2026-11-24; versão anterior guardada no registro) | [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-11-06 | Removido: “dado que o único registro no Brasil está cancelado” | Corrigido (revisado em 2026-11-24; versão anterior guardada no registro) | [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-11-19 | Frase “não há dados sobre o mecanismo de ação” substituída por trecho da bula dos EUA | Frase sobre a falta de dados do mecanismo de ação substituída por um trecho com fonte | [DailyMed: enalaprilat prescribing information, Dr. Reddys Laboratories Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=5d398da1-020c-ccb1-a775-ce8e0b29d621) |
| 2026-12-25 | Resumo dos fatos dos registros da ANVISA no Brasil (contagem sobre 1 registros vigentes) | Seção com fontes acrescentada | [ANVISA — dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |

<!-- review:end log -->

## Aviso de isenção de responsabilidade

Este conteúdo é apenas para fins de pesquisa e não constitui aconselhamento médico.
É necessária validação clínica antes de qualquer aplicação clínica.

---


---
layout: default
title: Givosiran
parent: Apenas Predição do Modelo (L5)
nav_order: 342
evidence_level: L5
indication_count: 9
last_modified_at: 2026-11-24
description: "Givosiran: nova indicação prevista, Esclerose hepatoportal (hepatoportal sclerosis) (nível de evidência L5). Indicação original: Outros produtos que atuam sobre o sistema nervoso"
monitor_inn: "givosiran"
predicted_indications: ["hepatoportal sclerosis", "idiopathic copper-associated cirrhosis", "early-onset familial noncirrhotic portal hypertension", "primitive portal vein thrombosis", "hepatopulmonary syndrome", "chronic hepatitis C virus infection", "glycogen storage disease due to hepatic glycogen synthase deficiency", "chronic hepatitis B virus infection", "disorder of phenylalanine metabolism"]
---

# Givosiran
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

## Givosiran: De outros produtos que atuam sobre o sistema nervoso para Esclerose hepatoportal
{: .text-alpha }

## Resumo em Uma Frase

Givosiran é um RNA interferente curto (siRNA) conjugado a GalNAc, registrado no Brasil na categoria "outros produtos que atuam sobre o sistema nervoso".
O modelo TxGNN prevê que pode ser eficaz para **esclerose hepatoportal (hepatoportal sclerosis)**, mas há **0 ensaios clínicos** e **0 publicações** apoiando esta direção. A previsão é puramente computacional.

## Visão Geral Rápida

| Item | Conteúdo |
|------|------|
| Indicação Original | Outros produtos que atuam sobre o sistema nervoso |
| Nova Indicação Prevista | Esclerose hepatoportal (hepatoportal sclerosis) |
| Pontuação de Previsão TxGNN | 1,0000 |
| Nível de Evidência | L5 |
| Situação no Mercado Brasileiro | Comercializado (registros ativos: 1 de 1) |
| Número de Registros | 1 (ativos: 1) |
| Decisão Recomendada | Hold |

## Por que Esta Previsão é Razoável?

Segundo a seção “Mechanism of Action” da bula aprovada pela FDA dos EUA (Prescribing Information) para Givosiran (tradução não oficial): “A givosirana é um RNA de interferência pequeno de fita dupla que causa a degradação do mRNA da aminolevulinato sintase 1 ( ALAS1 ) nos hepatócitos por meio de interferência de RNA, reduzindo os níveis elevados de mRNA de ALAS1 hepático. Isso leva à redução dos níveis circulantes dos intermediários neurotóxicos ácido aminolevulínico (ALA) e porfobilinogênio (PBG), fatores associados às crises e a outras manifestações da doença da AHP.” Texto original em inglês: "Givosiran is a double-stranded small interfering RNA that causes degradation of aminolevulinate synthase 1 ( ALAS1 ) mRNA in hepatocytes through RNA interference, reducing the elevated levels of liver ALAS1 mRNA. This leads to reduced circulating levels of neurotoxic intermediates aminolevulinic acid (ALA) and porphobilinogen (PBG), factors associated with attacks and other disease manifestations of AHP." ([DailyMed: Givlaari (givosiran sodium) prescribing information, Alnylam Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=167e663c-11e1-497b-a3fc-951d65d58eaa), versão de 2025-09-10; acessado em 2026-11-19). Segundo informações conhecidas, givosiran é um siRNA conjugado a GalNAc que silencia a enzima hepática ALAS1, reduzindo a produção dos intermediários neurotóxicos ALA e PBG. Sua indicação aprovada em outros países é a prevenção de crises de porfiria hepática aguda.

Não foi identificada relação mecanística plausível entre a supressão de ALAS1 e a patologia vascular e portal da esclerose hepatoportal. A pontuação muito alta do TxGNN (1,0000) vem do modelo de aprendizado profundo e pode refletir semelhanças que o modelo aprendeu entre doenças hepáticas relacionadas, e não evidência biológica. Ressalta-se que outras quatro doenças tiveram exatamente a mesma pontuação, o que reforça essa leitura.

## Evidências de Ensaios Clínicos

Atualmente não há ensaios clínicos relacionados registrados para esclerose hepatoportal.

## Evidências da Literatura

Atualmente não há literatura relacionada para esclerose hepatoportal.

## Informações de Comercialização no Brasil

<!-- licenses:begin -->

| Registro | Produto | Situação |
|------|------|------|
| 193610002 | GIVLAARI | Ativo |

<!-- licenses:end -->

<!-- review:begin br-lf-20261225-givosiran-1 -->

## Resumo dos fatos dos registros no Brasil

Esta tabela é gerada pelo programa a partir dos dados abertos de medicamentos da ANVISA usados neste relatório. Os dados de Givosiran têm 1 registros: 1 vigentes e 0 cancelados. Os números da tabela contam apenas os registros vigentes, e o texto da coluna de itens é transcrito da ANVISA, sem tradução.

| Categoria | Item (como consta na ANVISA) | Registros vigentes |
|------|------|------|
| Classe terapêutica | OUTROS PRODUTOS QUE ATUAM SOBRE O SISTEMA NERVOSO | 1 |

Fonte: dados abertos de medicamentos da ANVISA, conforme os dados usados neste relatório; contagem sobre os 1 registros vigentes. O programa recalcula esta tabela sempre que os dados de registro mudam. Consultado em 2026-12-25.

<!-- review:end br-lf-20261225-givosiran-1 -->

## Considerações de Segurança

- **Interações Medicamentosas:** foram identificadas 87 interações no total; os dados compilados listam 20, das quais uma é de nível **grave** e as demais de nível moderado.
  - **Grave:** eliglustate.
  - **Moderado (principais):** anfotericina B (e formulações lipídicas, lipossomal e sulfato de colesterila), aminoglicosídeos (canamicina, neomicina, estreptomicina), vancomicina, mesalazina, balsalazida, olsalazina, sulfassalazina, metoclopramida, naltrexona, alosetrona, exenatida, fenfluramina, dexfenfluramina e cafeína.

Para advertências e contraindicações, consulte a bula.

## Conclusão e Próximos Passos

**Decisão: Hold**

**Justificativa:**
- Não há ensaios clínicos nem literatura para esclerose hepatoportal, e não existe vínculo mecanístico plausível; a pontuação alta do modelo TxGNN (aprendizado profundo) pode refletir semelhanças aprendidas entre doenças relacionadas, e não evidência biológica. Além disso, o medicamento tem registro na ANVISA (situação e números atualizados no resumo rápido e na tabela de registros).

<!-- review:begin br-lic-20261201s-givosiran-1 -->

> **Correção de verificação (2026-12-01)**: Texto original: “Além disso, o único registro brasileiro está válido e o medicamento é comercializado.” Removidos números ou situação fixos dos registros (revisão de 2026-12-01): mudam com os dados semanais da ANVISA; os números e a situação atualizados estão no resumo rápido e na tabela de registros da seção de comercialização. Fonte: [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv).

<!-- review:end br-lic-20261201s-givosiran-1 -->

**Para prosseguir, é necessário:**
- Obter a bula da ANVISA (advertências e contraindicações), lacuna considerada bloqueadora para a triagem de segurança.
- Obter dados do mecanismo de ação na DrugBank.
- Justificativa biológica independente que ligue ALAS1/metabolismo do heme à esclerose hepatoportal, antes de qualquer investimento.
- Considerar redirecionar a avaliação para a porfiria por deficiência de ALA desidratase (L4), com revisão sistemática dos poucos casos publicados e avaliação do papel da produção eritroide de ALA.

<!-- review:begin log -->

## Registro de verificação

Abaixo está o registro de verificação desta página: afirmações conferidas com os dados oficiais de registro (dados abertos de medicamentos da ANVISA). As correções se limitam a fatos básicos; as previsões do modelo, os níveis de evidência e as conclusões não foram reescritos. A frase que dizia não haver dados sobre o mecanismo de ação foi substituída por um trecho da bula oficial ou da base de dados citada (com tradução não oficial).

| Data da verificação | Item | Ação | Fonte |
|------|------|------|------|
| 2026-11-12 | Tabela: registro 193610002 (GIVLAARI) está ativo, não cancelado | Substituído pela tabela de registros gerada por programa (antes: Corrigido) | [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-11-19 | Frase “não há dados sobre o mecanismo de ação” substituída por trecho da bula dos EUA | Frase sobre a falta de dados do mecanismo de ação substituída por um trecho com fonte | [DailyMed: Givlaari (givosiran sodium) prescribing information, Alnylam Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=167e663c-11e1-497b-a3fc-951d65d58eaa) |
| 2026-12-01 | „Além disso, o único registro brasileiro está válido e o medicamento é comercializado.“ → „Além disso, o medicamento tem registro na ANVISA (situação e números atualizados no resumo“ | Corrigido | [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-12-25 | Resumo dos fatos dos registros da ANVISA no Brasil (contagem sobre 1 registros vigentes) | Seção com fontes acrescentada | [ANVISA — dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |

<!-- review:end log -->

## Aviso de isenção de responsabilidade

Este conteúdo é apenas para fins de pesquisa e não constitui aconselhamento médico.
É necessária validação clínica antes de qualquer aplicação clínica.

---


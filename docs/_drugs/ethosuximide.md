---
layout: default
title: Ethosuximide
parent: Apenas Predição do Modelo (L5)
nav_order: 303
evidence_level: L5
indication_count: 1
last_modified_at: 2026-11-24
description: "Ethosuximide: nova indicação prevista, Síndrome Nefrogênica de Antidiurese Inapropriada (Nephrogenic Syndrom… (nível de evidência L5). Indicação original: Anticonvulsivantes"
monitor_inn: "ethosuximide"
predicted_indications: ["nephrogenic syndrome of inappropriate antidiuresis"]
---

# Ethosuximide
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

## Etosuximida: Do tratamento anticonvulsivante à síndrome nefrogênica de antidiurese inapropriada
{: .text-alpha }

## Resumo em Uma Frase

Etosuximida é um anticonvulsivante, registrado no Brasil na classe dos anticonvulsivantes.
O modelo TxGNN prevê que pode ser eficaz para a **Síndrome Nefrogênica de Antidiurese Inapropriada (Nephrogenic Syndrome of Inappropriate Antidiuresis, NSIAD)**,
mas atualmente há **0 ensaios clínicos** e **0 publicações** apoiando esta direção; a previsão se baseia apenas na pontuação do modelo.

## Visão Geral Rápida

| Item | Conteúdo |
|------|------|
| Indicação Original | Anticonvulsivantes |
| Nova Indicação Prevista | Síndrome Nefrogênica de Antidiurese Inapropriada (Nephrogenic Syndrome of Inappropriate Antidiuresis) |
| Pontuação de Previsão TxGNN | 0,9991 |
| Nível de Evidência | L5 |
| Situação no Mercado Brasileiro | Comercializado (registros ativos: 1 de 1) |
| Número de Registros | 1 (ativos: 1) |
| Decisão Recomendada | Hold |

## Por que Esta Previsão é Razoável?

Segundo a seção “Clinical Pharmacology” da bula aprovada pela FDA dos EUA (Prescribing Information) para Ethosuximide (tradução não oficial): “A etossuximida suprime a atividade de ponta-onda paroxística de três ciclos por segundo associada a lapsos de consciência, que é comum nas crises de ausência (pequeno mal). A frequência dos ataques epileptiformes é reduzida, aparentemente pela depressão do córtex motor e pela elevação do limiar do sistema nervoso central a estímulos convulsivos.” Texto original em inglês: "Ethosuximide suppresses the paroxysmal three cycle per second spike and wave activity associated with lapses of consciousness which is common in absence (petit mal) seizures. The frequency of epileptiform attacks is reduced, apparently by depression of the motor cortex and elevation of the threshold of the central nervous system to convulsive stimuli." ([DailyMed: Zarontin (ethosuximide) prescribing information, Parke-Davis Div of Pfizer Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=0e008f33-70a1-4bc6-b3a0-d45214418ab6), versão de 2026-05-25; acessado em 2026-11-19). Segundo informações conhecidas, a etosuximida é geralmente descrita como bloqueadora de canais de cálcio do tipo T em neurônios talâmicos, o que explica seu uso em crises anticonvulsivantes (em especial crises de ausência).

A NSIAD é causada por mutações de ganho de função no receptor V2 da vasopressina (AVPR2), que levam à ativação constitutiva do receptor e à retenção de água independentemente da vasopressina. Não há, nos dados disponíveis, nenhuma ligação farmacológica plausível entre o bloqueio de canais de cálcio do tipo T e a hiperatividade do receptor V2.

Assim, a única sustentação da previsão é a pontuação muito alta do modelo TxGNN (aprendizado profundo) (0,9991), cuja justificativa não está disponível. Qualquer conexão seria especulativa e exigiria validação mecanística independente. A pontuação vem do modelo TxGNN (aprendizado profundo) e pode refletir semelhanças que o modelo aprendeu entre doenças relacionadas, como fenótipos compartilhados (hiponatremia ou crises convulsivas), e não evidência biológica de uma relação farmacológica real.

## Informações de Comercialização no Brasil

<!-- licenses:begin -->

| Registro | Produto | Empresa detentora | Situação |
|------|------|------|------|
| 101180141 | ETOXIN | APSEN FARMACEUTICA S/A | Ativo |

<!-- licenses:end -->

<!-- review:begin br-lf-20261225-ethosuximide-1 -->

## Resumo dos fatos dos registros no Brasil

Esta tabela é gerada pelo programa a partir dos dados abertos de medicamentos da ANVISA usados neste relatório. Os dados de Ethosuximide têm 1 registros: 1 vigentes e 0 cancelados. Os números da tabela contam apenas os registros vigentes, e o texto da coluna de itens é transcrito da ANVISA, sem tradução.

| Categoria | Item (como consta na ANVISA) | Registros vigentes |
|------|------|------|
| Classe terapêutica | ANTICONVULSIVANTES | 1 |
| Categoria regulatória | Similar | 1 |
| Composição | Monofármaco | 1 |
| Empresa detentora | 62462015000129 - APSEN FARMACEUTICA S/A | 1 |

Fonte: dados abertos de medicamentos da ANVISA, conforme os dados usados neste relatório; contagem sobre os 1 registros vigentes. O programa recalcula esta tabela sempre que os dados de registro mudam. Consultado em 2026-12-25.

<!-- review:end br-lf-20261225-ethosuximide-1 -->

## Considerações de Segurança

- **Contraindicações segundo o grafo de conhecimento do TxGNN (não são texto de bula)**: ansiedade, transtorno neurótico, transtorno distímico, doença renal, piureter, doença hematológica, doença hepática, doença da vesícula biliar, lúpus eritematoso sistêmico (inclusive pediátrico), neutropenia, agranulocitose e porfiria aguda intermitente.
- **Interações Medicamentosas**: foram identificadas 92 interações no total; entre as listadas, todas de gravidade moderada, estão:
  - Depressores do SNC e opioides: morfina (inclusive lipossomal), ópio, etanol, dronabinol, nabilona, prometazina, clorfeniramina.
  - Antieméticos e outros: aprepitanto, metoclopramida, sibutramina.
  - Antimaláricos: cloroquina, mefloquina, hidroxicloroquina.
  - Outros: cobicistate, ácido fólico, levofolinato, folinato (leucovorina), deferasirox, fostamatinibe.

As advertências e contraindicações da bula brasileira não foram obtidas nos dados compilados; consulte a bula para confirmá-las.

## Conclusão e Próximos Passos

**Decisão: Hold**

**Justificativa:**
A previsão tem apenas a pontuação do modelo como suporte (nível L5), sem ensaios clínicos nem literatura, e não há ligação mecanística plausível entre a etosuximida e a fisiopatologia da NSIAD.

<!-- review:begin br-lic-20261106-ethosuximide-1 -->

> **Correção de verificação (2026-11-06)**: Texto original: “A previsão tem apenas a pontuação do modelo como suporte (nível L5), sem ensaios clínicos nem literatura, e não há ligação mecanística plausível entre a etosuximida e a fisiopatologia da NSIAD. Além disso, o único registro no Brasil está cancelado.” Removido: a afirmação de que os registros estariam cancelados, vencidos ou inválidos não correspondia aos dados de registro (dados abertos de medicamentos da ANVISA, em 2026-11-06). Os números atualizados de registros estão no resumo rápido e nas informações de comercialização. Fonte: [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv).

<!-- review:end br-lic-20261106-ethosuximide-1 -->

**Para prosseguir, é necessário:**
- Obter o mecanismo de ação documentado (por exemplo, via DrugBank) e avaliar uma possível ligação com a via do receptor V2/AVPR2.
- Fazer busca sistemática de literatura e de ensaios clínicos sobre etosuximida em NSIAD ou hiponatremia relacionada.
- Obter e analisar a bula da ANVISA (advertências e contraindicações) para a triagem de segurança.
- Realizar validação pré-clínica independente do mecanismo, caso se deseje seguir adiante.
- Avaliar a viabilidade regulatória e comercial.
- Considerar o perfil de segurança (sinais hematológicos, hepáticos e renais) antes de qualquer uso em população com NSIAD.

<!-- review:begin br-lic-20261106-ethosuximide-2 -->

> **Correção de verificação (2026-11-06)**: Texto original: “Avaliar a viabilidade regulatória e comercial, dado que o registro no Brasil está cancelado.” Removido: a afirmação de que os registros estariam cancelados, vencidos ou inválidos não correspondia aos dados de registro (dados abertos de medicamentos da ANVISA, em 2026-11-06). Os números atualizados de registros estão no resumo rápido e nas informações de comercialização. Fonte: [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv).

<!-- review:end br-lic-20261106-ethosuximide-2 -->

<!-- review:begin log -->

## Registro de verificação

Abaixo está o registro de verificação desta página: afirmações conferidas com os dados oficiais de registro (dados abertos de medicamentos da ANVISA). As correções se limitam a fatos básicos; as previsões do modelo, os níveis de evidência e as conclusões não foram reescritos. A frase que dizia não haver dados sobre o mecanismo de ação foi substituída por um trecho da bula oficial ou da base de dados citada (com tradução não oficial).

| Data da verificação | Item | Ação | Fonte |
|------|------|------|------|
| 2026-11-06 | Removido: “Além disso, o único registro no Brasil está cancelado” | Corrigido (revisado em 2026-11-24; versão anterior guardada no registro) | [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-11-06 | Removido: “dado que o registro no Brasil está cancelado” | Corrigido (revisado em 2026-11-24; versão anterior guardada no registro) | [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-11-19 | Frase “não há dados sobre o mecanismo de ação” substituída por trecho da bula dos EUA | Frase sobre a falta de dados do mecanismo de ação substituída por um trecho com fonte | [DailyMed: Zarontin (ethosuximide) prescribing information, Parke-Davis Div of Pfizer Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=0e008f33-70a1-4bc6-b3a0-d45214418ab6) |
| 2026-12-25 | Resumo dos fatos dos registros da ANVISA no Brasil (contagem sobre 1 registros vigentes) | Seção com fontes acrescentada | [ANVISA — dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |

<!-- review:end log -->

## Aviso de isenção de responsabilidade

Este conteúdo é apenas para fins de pesquisa e não constitui aconselhamento médico.
É necessária validação clínica antes de qualquer aplicação clínica.

---


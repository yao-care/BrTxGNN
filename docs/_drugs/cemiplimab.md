---
layout: default
title: Cemiplimab
parent: Apenas Predição do Modelo (L5)
nav_order: 213
evidence_level: L5
indication_count: 5
last_modified_at: 2026-11-03
monitor_inn: "cemiplimab"
predicted_indications: ["gallbladder adenosquamous carcinoma", "rectal cloacogenic carcinoma", "adenosquamous prostate carcinoma", "urethral verrucous carcinoma", "pancreatic adenosquamous carcinoma"]
description: "Cemiplimab: nova indicação prevista, carcinoma adenoescamoso da vesícula biliar (gallbladder adenosquamous carcinoma) (nível de evidência L5). No Brasil, registros na ANVISA: 2 (ativos: 1)"
---

# Cemiplimab
{: .fs-9 }

Nível de evidência: **L5** | Indicações previstas: **5** 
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

## Cemiplimab: carcinoma adenoescamoso da vesícula biliar (gallbladder adenosquamous carcinoma)
{: .text-alpha }

## Resumo em Uma Frase

Cemiplimabe é um anticorpo monoclonal que bloqueia a proteína PD-1; nos dados da ANVISA, consta como LIBTAYO, na classe dos antineoplásicos.
O modelo TxGNN prevê que pode ser eficaz para **carcinoma adenoescamoso da vesícula biliar (gallbladder adenosquamous carcinoma)**,
mas, até o momento, **não há ensaios clínicos nem publicações** nos dados compilados para este relatório que apoiem essa direção.

<!-- review:begin br-lic-20261201s-cemiplimab-1 -->

> **Correção de verificação (2026-12-01)**: Texto original: “, comercializado no Brasil como LIBTAYO e registrado como antineoplásico” Removidos números ou situação fixos dos registros (revisão de 2026-12-01): mudam com os dados semanais da ANVISA; os números e a situação atualizados estão no resumo rápido e na tabela de registros da seção de comercialização. Fonte: [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv).

<!-- review:end br-lic-20261201s-cemiplimab-1 -->

## Visão Geral Rápida

| Item | Conteúdo |
|------|------|
| Indicação Original | Não consta nos dados locais |
| Nova Indicação Prevista | carcinoma adenoescamoso da vesícula biliar (gallbladder adenosquamous carcinoma) |
| Pontuação de Previsão TxGNN | 0.9999 |
| Nível de Evidência | L5 |
| Situação no Mercado Brasileiro | Comercializado (registros ativos: 1 de 2) |
| Número de Registros | 2 (ativos: 1) |
| Decisão Recomendada | Hold |

## Por que Esta Previsão é Razoável?

O cemiplimabe (DrugBank DB14707) é um anticorpo que se liga ao receptor PD-1 humano (gene PDCD1) e bloqueia sua interação com PD-L1, com CI50 inferior a 1 nM em ensaio ELISA. Ao liberar o "freio" imunológico sobre os linfócitos T, favorece a resposta do organismo contra células tumorais. Os dados compilados não trazem uma descrição formal do mecanismo de ação, mas essa informação farmacológica sobre o alvo está disponível.

O fármaco tem uso reconhecido em carcinoma espinocelular cutâneo, com respostas em cerca de 50% dos pacientes com doença avançada em ensaios publicados em 2018. Como o tumor previsto tem um componente escamoso, é possível traçar uma lógica de que o bloqueio de PD-1 poderia ser aplicável.

Essa ligação, porém, é puramente computacional. Não foram fornecidos ensaios ou literatura para este tumor biliar raro, e a plausibilidade mecanística não substitui evidência clínica.

## Informações de Comercialização no Brasil

<!-- licenses:begin -->

| Registro | Produto | Empresa detentora | Situação |
|------|------|------|------|
| 122140130 | LIBTAYO | ADIUM S.A. | Ativo |
| 183260303 | LIBTAYO | SANOFI MEDLEY FARMACÊUTICA LTDA. | Cancelado |

<!-- licenses:end -->

<!-- review:begin br-lic-20261201s-cemiplimab-2 -->

> **Correção de verificação (2026-12-01)**: Texto original: “Há 1 registro válido e 1 cancelado, num total de 2 registros.” Removidos números ou situação fixos dos registros (revisão de 2026-12-01): mudam com os dados semanais da ANVISA; os números e a situação atualizados estão no resumo rápido e na tabela de registros da seção de comercialização. Fonte: [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv).

<!-- review:end br-lic-20261201s-cemiplimab-2 -->

<!-- review:begin br-lf-20261225-cemiplimab-1 -->

## Resumo dos fatos dos registros no Brasil

Esta tabela é gerada pelo programa a partir dos dados abertos de medicamentos da ANVISA usados neste relatório. Os dados de Cemiplimab têm 2 registros: 1 vigentes e 1 cancelados. Os números da tabela contam apenas os registros vigentes, e o texto da coluna de itens é transcrito da ANVISA, sem tradução.

| Categoria | Item (como consta na ANVISA) | Registros vigentes |
|------|------|------|
| Classe terapêutica | ANTINEOPLASICO | 1 |
| Categoria regulatória | Biológico | 1 |
| Composição | Monofármaco | 1 |
| Empresa detentora | 55980684000127 - ADIUM S.A. | 1 |

Fonte: dados abertos de medicamentos da ANVISA, conforme os dados usados neste relatório; contagem sobre os 1 registros vigentes. O programa recalcula esta tabela sempre que os dados de registro mudam. Consultado em 2026-12-25.

<!-- review:end br-lf-20261225-cemiplimab-1 -->

## Considerações de Segurança

**Interações Medicamentosas** (10 registradas; 9 de gravidade moderada, todas com corticosteroides):
- Hidrocortisona, triancinolona, dexametasona, betametasona, budesonida, prednisolona, prednisona, metilprednisolona e deflazacorte.
- Os corticosteroides podem reduzir a atividade de um imunoterápico como o cemiplimabe; a combinação exige avaliação clínica.

Consulte a bula para as demais informações de segurança, como advertências e contraindicações.

## Conclusão e Próximos Passos

**Decisão: Hold**

**Justificativa:**
- A previsão tem pontuação alta (0,9999), mas não há ensaios clínicos nem literatura sobre este tumor. O nível de evidência é L5.

**Para prosseguir, é necessário:**
- Revisão sistemática da literatura sobre bloqueio de PD-1 em carcinomas adenoescamosos biliares.
- Dados de mecanismo de ação e avaliação de biomarcadores (como expressão de PD-L1 e instabilidade de microssatélites) neste tipo de tumor.
- Obtenção e análise da bula na ANVISA (advertências e contraindicações).
- Avaliação da via de administração e da viabilidade de um estudo exploratório de fase 2.

<!-- review:begin log -->

## Registro de verificação

Abaixo está o registro de verificação desta página: afirmações conferidas com os dados oficiais de registro (dados abertos de medicamentos da ANVISA). As correções se limitam a fatos básicos; as previsões do modelo, os níveis de evidência e as conclusões não foram reescritos.

| Data da verificação | Item | Ação | Fonte |
|------|------|------|------|
| 2026-12-01 | „, comercializado no Brasil como LIBTAYO e registrado como antineoplásico“ → „; nos dados da ANVISA, consta como LIBTAYO, na classe dos antineoplásicos“ | Corrigido | [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-12-01 | „Há 1 registro válido e 1 cancelado, num total de 2 registros.“ → removido | Corrigido | [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-12-25 | Resumo dos fatos dos registros da ANVISA no Brasil (contagem sobre 1 registros vigentes) | Seção com fontes acrescentada | [ANVISA — dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |

<!-- review:end log -->

## Aviso de isenção de responsabilidade

Este conteúdo é apenas para fins de pesquisa e não constitui aconselhamento médico.
É necessária validação clínica antes de qualquer aplicação clínica.

---


---
layout: default
title: Bupivacaine Monohydrate Hydrochloride
parent: Apenas Predição do Modelo (L5)
nav_order: 163
evidence_level: L5
indication_count: 4
drugbank_id: DB00297
monitor_inn: "Bupivacaine"
predicted_indications: ["acrodermatitis chronica atrophicans", "neonatal dermatomyositis", "secondary interstitial lung disease specific to childhood associated with a connective tissue disease", "amyopathic dermatomyositis"]
last_modified_at: 2026-12-22
description: "Bupivacaine Monohydrate Hydrochloride: nova indicação prevista, Acrodermatitis chronica atrophicans (nível de evidência L5). Indicação original: ANESTESICOS LOCAIS"
---

# Bupivacaine Monohydrate Hydrochloride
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

## Bupivacaine Monohydrate Hydrochloride: Acrodermatitis chronica atrophicans
{: .text-alpha }

---

## Resumo em Uma Frase

Bupivacaína monohidrato cloridrato é a forma salina da bupivacaína, anestésico local de longa duração utilizado em anestesia regional e bloqueios nervosos. O modelo TxGNN **não gerou nenhuma previsão de reposicionamento** para este composto na execução atual. Sem indicações previstas e sem dados regulatórios no Brasil, a avaliação completa não pode ser realizada neste momento.

---

## Visão Geral Rápida

| Item | Conteúdo |
|------|------|
| Indicação Original | ANESTESICOS LOCAIS |
| Nova Indicação Prevista | Acrodermatitis chronica atrophicans |
| Pontuação de Previsão TxGNN | 0.9923 |
| Nível de Evidência | — |
| Situação no Mercado Brasileiro | Comercializado (registros ativos: 13 de 13) |
| Número de Registros | 13 (ativos: 13) |
| Decisão Recomendada | Hold |

---

## Informações de Comercialização no Brasil

<!-- licenses:begin -->

| Registro | Produto | Situação |
|------|------|------|
| 102980053 | NEOCAINA | Ativo |
| 102980077 | NEOCAINA PESADA | Ativo |
| 102980350 | NEOCAÍNA COM VASOCONSTRITOR | Ativo |
| 102980616 | NOVABUPI PESADA | Ativo |
| 103870053 | CLORIDRATO DE BUPIVACAÍNA | Ativo |
| 103870055 | CLORIDRATO DE BUPIVACAÍNA HIPERBÁRICA | Ativo |
| 103870087 | HYPOBUP H | Ativo |
| 103870088 | HYPOBUP | Ativo |
| 104970185 | BUPSTESIC | Ativo |
| 104970207 | BUPSTESIC COM VASO | Ativo |
| 104971448 | BUPICAN | Ativo |
| 113430108 | TRADINOL | Ativo |
| 113430168 | CLORIDRATO DE BUPIVACAÍNA + GLICOSE | Ativo |

<!-- licenses:end -->

<!-- review:begin br-lf-20261225-bupivacaine_monohydrate_hydrochloride-1 -->

## Resumo dos fatos dos registros no Brasil

Esta tabela é gerada pelo programa a partir dos dados abertos de medicamentos da ANVISA usados neste relatório. Os dados de Bupivacaine Monohydrate Hydrochloride têm 13 registros: 13 vigentes e 0 cancelados. Os números da tabela contam apenas os registros vigentes, e o texto da coluna de itens é transcrito da ANVISA, sem tradução.

| Categoria | Item (como consta na ANVISA) | Registros vigentes |
|------|------|------|
| Classe terapêutica | ANESTESICOS LOCAIS | 13 |

Fonte: dados abertos de medicamentos da ANVISA, conforme os dados usados neste relatório; contagem sobre os 13 registros vigentes. O programa recalcula esta tabela sempre que os dados de registro mudam. Consultado em 2026-12-25.

<!-- review:end br-lf-20261225-bupivacaine_monohydrate_hydrochloride-1 -->

## Considerações de Segurança

Consulte a bula para informações de segurança.

---

## Conclusão e Próximos Passos

**Decisão: Hold**

**Justificativa:**
O modelo TxGNN não produziu nenhuma previsão de reposicionamento para Bupivacaína Monohidrato Cloridrato nesta execução.

<!-- review:begin br-lic-20261106-bupivacaine_monohydrate_hydrochloride-1 -->

> **Correção de verificação (2026-11-06)**: Texto original: “O modelo TxGNN não produziu nenhuma previsão de reposicionamento para Bupivacaína Monohidrato Cloridrato nesta execução, e o fármaco não possui registro de comercialização no Brasil, tornando inviável o avanço da análise com os dados atuais.” Removido: a afirmação de que os registros estariam cancelados, vencidos ou inválidos não correspondia aos dados de registro (dados abertos de medicamentos da ANVISA, em 2026-11-06). Os números atualizados de registros estão no resumo rápido e nas informações de comercialização. Fonte: [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv).

<!-- review:end br-lic-20261106-bupivacaine_monohydrate_hydrochloride-1 -->

**Para prosseguir, é necessário:**
- Verificar se o identificador do fármaco está correto — confirmar se `BUPIVACAINE MONOHYDRATE HYDROCHLORIDE` deve ser normalizado para `BUPIVACAINE` no pipeline de mapeamento TxGNN
- Obter o DrugBank ID correspondente para acessar MOA, categorias farmacológicas e dados de segurança (Data Gap DG002)
- Baixar e analisar a bula ANVISA para preencher advertências, contraindicações e indicações originais (Data Gap DG001)
- Reprocessar o candidato pelo TxGNN após correção do identificador para verificar se surgem previsões de reposicionamento

<!-- review:begin br-lic-20261106-bupivacaine_monohydrate_hydrochloride-2 -->

> **Correção de verificação (2026-11-06)**: Texto original: “Baixar e analisar a bula ANVISA/TFDA para preencher advertências, contraindicações e indicações originais (Data Gap DG001)” Removido: a afirmação contradizia os dados de registro (dados abertos de medicamentos da ANVISA, em 2026-11-06). Os números atualizados de registros estão no resumo rápido e nas informações de comercialização. Fonte: [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv).

<!-- review:end br-lic-20261106-bupivacaine_monohydrate_hydrochloride-2 -->

<!-- review:begin log -->

## Registro de verificação

Abaixo está o registro de verificação desta página: afirmações conferidas com os dados oficiais de registro (dados abertos de medicamentos da ANVISA). As correções se limitam a fatos básicos; as previsões do modelo, os níveis de evidência e as conclusões não foram reescritos.

| Data da verificação | Item | Ação | Fonte |
|------|------|------|------|
| 2026-11-06 | Removido: “e o fármaco não possui registro de comercialização no Brasil, tornando inviável o avanço da análise com os dados atuais” | Corrigido (revisado em 2026-11-24; versão anterior guardada no registro) | [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-11-06 | Removido: “A/TFD” | Corrigido (revisado em 2026-11-24; versão anterior guardada no registro) | [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-12-25 | Resumo dos fatos dos registros da ANVISA no Brasil (contagem sobre 13 registros vigentes) | Seção com fontes acrescentada | [ANVISA — dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |

<!-- review:end log -->

## Aviso de isenção de responsabilidade

Este conteúdo é apenas para fins de pesquisa e não constitui aconselhamento médico.
É necessária validação clínica antes de qualquer aplicação clínica.

---


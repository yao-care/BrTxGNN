---
layout: default
title: Levothyroxine Sodium
parent: Apenas Predição do Modelo (L5)
nav_order: 566
evidence_level: L5
indication_count: 4
drugbank_id: DB00451
monitor_inn: "Levothyroxine"
predicted_indications: ["renal hypodysplasia/aplasia", "bilateral renal agenesis", "Potter sequence", "Carney complex"]
last_modified_at: 2026-12-22
description: "Levothyroxine Sodium: nova indicação prevista, Renal hypodysplasia/aplasia (nível de evidência L5). Indicação original: HORMONIOS TIREOIDEANOS SIMPLES OU ASSOCIADOS ENTRE SI"
---

# Levothyroxine Sodium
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

## Levothyroxine Sodium: Renal hypodysplasia/aplasia
{: .text-alpha }

## Resumo

Levotiroxina Sódica é um hormônio tireoidiano sintético, classicamente utilizado no tratamento do hipotireoidismo. O modelo TxGNN **não gerou nenhuma predição de nova indicação** para este fármaco na rodada atual de análise. Adicionalmente, o Evidence Pack apresenta lacunas críticas de dados — incluindo ausência de informações regulatórias, mecanismo de ação e perfil de segurança — que tornam a avaliação de reposicionamento impossível neste momento.

---

## Visão Geral Rápida

| Item | Conteúdo |
|------|------|
| Indicação Original | HORMONIOS TIREOIDEANOS SIMPLES OU ASSOCIADOS ENTRE SI |
| Nova Indicação Prevista | Renal hypodysplasia/aplasia |
| Pontuação de Previsão TxGNN | 0.9967 |
| Nível de Evidência | L5 (sem predição do modelo, sem estudos identificados) |
| Situação no Mercado Brasileiro | Comercializado (registros ativos: 6 de 6) |
| Número de Registros | 6 (ativos: 6) |
| Decisão Recomendada | **Hold** |

> Levotiroxina é um fármaco amplamente comercializado no Brasil (ex.: Puran T4, Synthroid).

<!-- review:begin br-lic-20261106-levothyroxine_sodium-1 -->

> **Correção de verificação (2026-11-06)**: Texto original: “> ⚠️ **Atenção**: A consulta à base regulatória retornou 0 registros para Levotiroxina Sódica, o que pode indicar uma falha de busca. Levotiroxina é um fármaco amplamente comercializado no Brasil (ex.: Puran T4, Synthroid). Recomenda-se verificação manual na base ANVISA antes de interpretar este resultado como ausência de registro.” Removido: a afirmação de que os registros estariam cancelados, vencidos ou inválidos não correspondia aos dados de registro (dados abertos de medicamentos da ANVISA, em 2026-11-06). Os números atualizados de registros estão no resumo rápido e nas informações de comercialização. Fonte: [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv).

<!-- review:end br-lic-20261106-levothyroxine_sodium-1 -->

---

## Por que Não Há Predição?

O modelo TxGNN retornou a lista de `predicted_indications` vazia para este fármaco. As possíveis causas incluem:

1. **Mapeamento de DrugBank não resolvido** — o campo `drugbank_id` está nulo, o que pode ter impedido o alinhamento do fármaco ao grafo de conhecimento TxGNN.
3. **Lacuna de MOA (DG002)** — sem mecanismo de ação disponível, a análise de relacionamento mecanístico foi prejudicada.

---

## Informações de Comercialização no Brasil

<!-- licenses:begin -->

| Registro | Produto | Situação |
|------|------|------|
| 100890202 | EUTHYROX | Ativo |
| 100890359 | EUTHYROX | Ativo |
| 100890416 | LEVOTIROXINA SÓDICA | Ativo |
| 105530329 | SYNTHROID | Ativo |
| 105730366 | LEVOID | Ativo |
| 183260353 | PURAN T4 | Ativo |

<!-- licenses:end -->

## Considerações de Segurança

Consulte a bula para informações de segurança.

---

## Conclusão e Próximos Passos

**Decisão: Hold**

**Justificativa:**
Sem predições do modelo e com múltiplas lacunas críticas de dados, não há base suficiente para avaliar o potencial de reposicionamento deste fármaco neste momento.

**Para prosseguir, é necessário:**
- **[DG001 — Bloqueante]** Baixar e analisar a bula oficial no portal ANVISA para extrair advertências, contraindicações e indicações aprovadas
- **[DG002 — Alta prioridade]** Consultar a API do DrugBank para obter o `drugbank_id` e o mecanismo de ação (MOA) da Levotiroxina Sódica
- **Verificação regulatória manual** — confirmar situação de registro na ANVISA (o retorno de 0 registros é provavelmente um falso negativo)
- **Re-execução do pipeline TxGNN** após resolução das lacunas acima, garantindo que o DrugBank ID esteja preenchido e as indicações originais estruturadas

<!-- review:begin log -->

## Registro de verificação

Abaixo está o registro de verificação desta página: afirmações conferidas com os dados oficiais de registro (dados abertos de medicamentos da ANVISA). As correções se limitam a fatos básicos; as previsões do modelo, os níveis de evidência e as conclusões não foram reescritos.

| Data da verificação | Item | Ação | Fonte |
|------|------|------|------|
| 2026-11-06 | Removido: “⚠️ **Atenção**: A consulta à base regulatória retornou 0 registros para Levotiroxina Sódica, o que pode indicar uma falha de busca. Recomend” | Corrigido (revisado em 2026-11-24; versão anterior guardada no registro) | [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |

<!-- review:end log -->

## Aviso de isenção de responsabilidade

Este conteúdo é apenas para fins de pesquisa e não constitui aconselhamento médico.
É necessária validação clínica antes de qualquer aplicação clínica.

---


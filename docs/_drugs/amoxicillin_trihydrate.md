---
layout: default
title: Amoxicillin Trihydrate
parent: Apenas Predição do Modelo (L5)
nav_order: 64
evidence_level: L5
indication_count: 8
drugbank_id: DB01060
monitor_inn: "Amoxicillin"
predicted_indications: ["polyclonal hyperviscosity syndrome", "hyperamylasemia", "congenital analbuminemia", "blood group incompatibility", "premalignant hematological system disease", "monoclonal gammopathy", "hematological disease associated with an acquired peripheral neuropathy", "septicemic plague"]
last_modified_at: 2026-12-22
description: "Amoxicillin Trihydrate: nova indicação prevista, Polyclonal hyperviscosity syndrome (nível de evidência L5). Indicação original: PENICILINA DE AMPLO ESPECTRO"
---

# Amoxicillin Trihydrate
{: .fs-9 }

Nível de evidência: **L5** | Indicações previstas: **8** 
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

## Amoxicillin Trihydrate: Polyclonal hyperviscosity syndrome
{: .text-alpha }

## Resumo em Uma Frase

Amoxicilina tri-hidratada é um antibiótico da classe das penicilinas, amplamente reconhecido no tratamento de infecções bacterianas respiratórias, urinárias, otites, sinusites e erradicação de *Helicobacter pylori*.
O modelo TxGNN **não gerou nenhuma previsão de reposicionamento** para este fármaco no ciclo de análise atual, provavelmente devido à ausência do identificador DrugBank e à nomenclatura não padronizada utilizada na consulta.
Sem indicações previstas, a avaliação de evidências clínicas e de literatura não pode ser concluída neste ciclo.

---

## Visão Geral Rápida

| Item | Conteúdo |
|------|------|
| Indicação Original | PENICILINA DE AMPLO ESPECTRO; ANTIBIOTICOS SISTEMICOS SIMPLES |
| Nova Indicação Prevista | Polyclonal hyperviscosity syndrome |
| Pontuação de Previsão TxGNN | 0.9963 |
| Nível de Evidência | L5 (sem previsão do modelo, sem estudos associados) |
| Situação no Mercado Brasileiro | Comercializado (registros ativos: pelo menos 19) |
| Número de Registros ANVISA | pelo menos 20 |
| Decisão Recomendada | **Hold** |

---

## Por que os Dados Estão Ausentes?

A consulta foi realizada com a nomenclatura **"AMOXICILLIN TRIHYDRATE"** (em inglês), porém a ANVISA registra os medicamentos predominantemente com a denominação em português: **"AMOXICILINA TRI-HIDRATADA"** ou simplesmente **"AMOXICILINA"**. Isso explica o resultado zero de licenças — não indica que o fármaco esteja ausente do mercado brasileiro, mas sim que a busca não encontrou correspondência pela grafia utilizada.

Adicionalmente, o campo `drugbank_id` está ausente (`null`), o que impede o modelo TxGNN de indexar corretamente o fármaco na rede de conhecimento e gerar previsões de reposicionamento. O identificador provável na base DrugBank é **DB01060**.

---

## Informações de Comercialização no Brasil

<!-- licenses:begin -->

| Registro | Produto | Situação |
|------|------|------|
| 100431170 | SINOT | Ativo |
| 103700504 | AMOXICILINA | Ativo |
| 104971359 | AMOXICILINA | Ativo |
| 105730548 | AMOXICILINA TRI-HIDRATADA | Ativo |
| 105730558 | AMOXICILINA | Ativo |
| 105830880 | AMOXICILINA | Ativo |
| 105830891 | AMOXICILINA | Ativo |
| 105830895 | AMOXICILINA | Ativo |
| 118190265 | AMOXICILINA | Ativo |
| 118190478 | OCYLIN | Ativo |
| 123520184 | AMOXICILINA | Ativo |
| 125680375 | APLUC | Ativo |
| 135690722 | VELAMOX BD | Ativo |
| 151670028 | AMOXICILINA | Ativo |
| 155840102 | AMOXICILINA | Ativo |
| 155840141 | AMOXICILINA | Ativo |
| 156490003 | AMOXICILINA | Ativo |
| 167730477 | POLIMOXIL | Ativo |
| 170420029 | AMOXICILINA | Ativo |
| 103700682 | HINCOMOX | Cancelado |

Os dados contêm apenas parte dos registros; a lista pode estar incompleta.

<!-- licenses:end -->

## Considerações de Segurança

Consulte a bula para informações de segurança.

---

## Conclusão e Próximos Passos

**Decisão: Hold**

**Justificativa:**
O modelo TxGNN não gerou previsões de reposicionamento por ausência de mapeamento DrugBank e falha na consulta regulatória por incompatibilidade de nomenclatura. Não há base de previsão para avaliar neste ciclo.

**Para prosseguir, é necessário:**

- **[Crítico]** Mapear o DrugBank ID correto — provavelmente `DB01060` — e reprocessar o candidato no pipeline TxGNN
- **[Crítico]** Reexecutar a consulta ANVISA com a nomenclatura correta em português: `"AMOXICILINA TRI-HIDRATADA"` ou `"AMOXICILINA"`
- **[Alto]** Obter dados de MOA via DrugBank API (mecanismo esperado: inibição da síntese de parede celular bacteriana por ligação às proteínas de ligação à penicilina — PBPs)
- **[Alto]** Reexecutar consulta de segurança (DDI, advertências, contraindicações) após correção do identificador
- Após os pontos acima, repetir o ciclo completo de análise para que previsões e evidências possam ser devidamente avaliadas
## Aviso de isenção de responsabilidade

Este conteúdo é apenas para fins de pesquisa e não constitui aconselhamento médico.
É necessária validação clínica antes de qualquer aplicação clínica.

---


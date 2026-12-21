---
layout: default
title: Amoxicillin Sodium
parent: Apenas Predição do Modelo (L5)
nav_order: 63
evidence_level: L5
indication_count: 8
drugbank_id: DB01060
monitor_inn: "Amoxicillin"
predicted_indications: ["polyclonal hyperviscosity syndrome", "hyperamylasemia", "congenital analbuminemia", "blood group incompatibility", "premalignant hematological system disease", "monoclonal gammopathy", "hematological disease associated with an acquired peripheral neuropathy", "septicemic plague"]
last_modified_at: 2026-12-22
description: "Amoxicillin Sodium: nova indicação prevista, Polyclonal hyperviscosity syndrome (nível de evidência L5). Indicação original: PENICILINA DE AMPLO ESPECTRO"
---

# Amoxicillin Sodium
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

## Amoxicillin Sodium: Polyclonal hyperviscosity syndrome
{: .text-alpha }

## Resumo

AMOXICILLIN SODIUM é a forma sódica (geralmente injetável) da amoxicilina, um antibiótico beta-lactâmico amplamente utilizado no tratamento de infecções bacterianas.
O modelo TxGNN **não gerou previsões de reposicionamento** para este fármaco no ciclo atual, possivelmente por ausência de mapeamento DrugBank ou cobertura insuficiente no grafo de conhecimento.
Sem previsões disponíveis, não é possível conduzir análise de reposicionamento neste momento.

---

## Visão Geral Rápida

| Item | Conteúdo |
|------|----------|
| Indicação Original | PENICILINA DE AMPLO ESPECTRO; ANTIBIOTICOS SISTEMICOS SIMPLES |
| Nova Indicação Prevista | Polyclonal hyperviscosity syndrome |
| Pontuação de Previsão TxGNN | 0.9963 |
| Nível de Evidência | L5 (sem previsão do modelo) |
| Situação no Mercado Brasileiro | Comercializado (registros ativos: pelo menos 19) |
| Número de Registros ANVISA | pelo menos 20 |
| Decisão Recomendada | **Hold** |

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
O Evidence Pack não contém previsões de novas indicações pelo TxGNN, e o fármaco não possui registros ANVISA sob o INN "AMOXICILLIN SODIUM", impossibilitando tanto a análise de reposicionamento quanto a avaliação regulatória no Brasil.

**Para prosseguir, é necessário:**

- **Resolver DG001 (Bloqueante):** Localizar e analisar a bula ANVISA/TFDA para obter advertências e contraindicações
- **Resolver DG002 (Alto):** Consultar DrugBank API para obter o mecanismo de ação (MOA) e o DrugBank ID, permitindo que o TxGNN processe corretamente o fármaco
- **Reprocessar previsão TxGNN:** Após normalização do nome INN e mapeamento DrugBank, reexecutar o pipeline de previsão
- **Investigar registros ANVISA alternativos:** Buscar sob variantes do nome, como "AMOXICILINA", "AMOXICILLIN TRIHYDRATE" ou o nome comercial correspondente
## Aviso de isenção de responsabilidade

Este conteúdo é apenas para fins de pesquisa e não constitui aconselhamento médico.
É necessária validação clínica antes de qualquer aplicação clínica.

---


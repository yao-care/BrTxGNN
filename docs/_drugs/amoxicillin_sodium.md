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
last_modified_at: 2026-12-23
description: "Amoxicillin Sodium: nova indicação prevista, Síndrome de hiperviscosidade policlonal (polyclonal hyperviscosity syndrome) (nível de evidência L5). Indicação original: PENICILINA DE AMPLO ESPECTRO"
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

## Amoxicillin Sodium: Síndrome de hiperviscosidade policlonal (polyclonal hyperviscosity syndrome)
{: .text-alpha }

## Resumo em Uma Frase

Amoxicilina sódica é uma penicilina de amplo espectro, usada como antibiótico sistêmico.
O modelo TxGNN prevê que pode ser eficaz para **síndrome de hiperviscosidade policlonal (polyclonal hyperviscosity syndrome)**, mas **não há ensaios clínicos nem publicações** que apoiem esta direção. Trata-se apenas de uma previsão computacional.

## Visão Geral Rápida

| Item | Conteúdo |
|------|------|
| Indicação Original | PENICILINA DE AMPLO ESPECTRO; ANTIBIOTICOS SISTEMICOS SIMPLES |
| Nova Indicação Prevista | Síndrome de hiperviscosidade policlonal (polyclonal hyperviscosity syndrome) |
| Pontuação de Previsão TxGNN | 0.9963 |
| Nível de Evidência | L5 |
| Situação no Mercado Brasileiro | Comercializado (registros ativos: pelo menos 19) |
| Número de Registros | pelo menos 20 |
| Decisão Recomendada | Hold |

## Por que Esta Previsão é Razoável?

Segundo as seções “Mechanism of Action” e “Microbiology” da bula aprovada pela FDA dos EUA (Prescribing Information) para Amoxicillin Sodium (tradução não oficial): “A amoxicilina é um fármaco antibacteriano. […] A amoxicilina é semelhante à penicilina em sua ação bactericida contra bactérias sensíveis durante o estágio de multiplicação ativa. Ela atua por meio da inibição da biossíntese da parede celular, o que leva à morte das bactérias.” Texto original em inglês: "Amoxicillin is an antibacterial drug. […] Amoxicillin is similar to penicillin in its bactericidal action against susceptible bacteria during the stage of active multiplication. It acts through the inhibition of cell wall biosynthesis that leads to the death of the bacteria." ([DailyMed: amoxicillin prescribing information, A-S Medication Solutions](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=156ef8e9-b6e4-4512-865f-7139c90c8f9b), versão de 2026-11-26; acessado em 2026-12-22). Segundo o conhecimento geral, a amoxicilina é um antibacteriano beta-lactâmico que inibe a síntese da parede celular bacteriana.

A síndrome de hiperviscosidade policlonal decorre do aumento de imunoglobulinas séricas e não é um processo infeccioso. Por isso, não foi identificado um vínculo mecanístico plausível entre a ação antibacteriana do fármaco e essa condição. A pontuação alta do modelo é apenas uma previsão computacional, sem estudos que a sustentem.

## Evidências de Ensaios Clínicos

Atualmente não há ensaios clínicos relacionados registrados.

## Evidências da Literatura

Atualmente não há literatura relacionada.

## Informações de Comercialização no Brasil

Os dados compilados indicam situação de comercialização ativa, com pelo menos 20 registros (a lista pode ser parcial): 19 válidos e 1 cancelado, todos de produto de ingrediente único.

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

## Conclusão e Próximos Passos

**Decisão: Hold**

**Justificativa:**
Não há ensaios clínicos nem literatura sobre esta indicação, e não existe vínculo mecanístico plausível entre um antibacteriano e uma condição não infecciosa. A previsão permanece apenas como hipótese computacional (nível L5).

**Para prosseguir, é necessário:**
- Dados do mecanismo de ação do fármaco e justificativa biológica para a hiperviscosidade
- Estudos pré-clínicos ou clínicos que avaliem diretamente a síndrome de hiperviscosidade policlonal
- Extração das advertências e contraindicações da bula na ANVISA para a triagem de segurança

<!-- review:begin log -->

## Registro de verificação

Abaixo, o registro de verificação desta página. A frase que dizia não haver dados sobre o mecanismo de ação foi substituída por um trecho da bula oficial ou da base de dados citada (com tradução não oficial); as previsões do modelo, os níveis de evidência e as conclusões não foram reescritos.

| Data da verificação | Item | Ação | Fonte |
|------|------|------|------|
| 2026-12-22 | Frase “não há dados sobre o mecanismo de ação” substituída por trecho da bula dos EUA | Frase sobre a falta de dados do mecanismo de ação substituída por um trecho com fonte | [DailyMed: amoxicillin prescribing information, A-S Medication Solutions](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=156ef8e9-b6e4-4512-865f-7139c90c8f9b) |
| 2026-12-22 | Frase “não há dados sobre o mecanismo de ação” substituída por trecho da bula dos EUA | Frase sobre a falta de dados do mecanismo de ação substituída por um trecho com fonte | [DailyMed: amoxicillin prescribing information, A-S Medication Solutions](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=156ef8e9-b6e4-4512-865f-7139c90c8f9b) |

<!-- review:end log -->

## Aviso de isenção de responsabilidade

Este conteúdo é apenas para fins de pesquisa e não constitui aconselhamento médico.
É necessária validação clínica antes de qualquer aplicação clínica.

---


---
layout: default
title: Ampicillin Sodium
parent: Apenas Predição do Modelo (L5)
nav_order: 67
evidence_level: L5
indication_count: 9
drugbank_id: DB00415
monitor_inn: "Ampicillin"
predicted_indications: ["laryngitis", "Ureaplasma urethritis", "chronic rhinosinusitis", "chronic ethmoidal sinusitis", "gingivitis", "paranasal sinus neoplasm (disease)", "bacterial arthritis", "conjunctivitis", "pericoronitis"]
last_modified_at: 2026-12-22
description: "Ampicillin Sodium: nova indicação prevista, Laryngitis (nível de evidência L5). Indicação original: PENICILINA DE AMPLO ESPECTRO"
---

# Ampicillin Sodium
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

## Ampicillin Sodium: Laryngitis
{: .text-alpha }

## Resumo em Uma Frase

Ampicillin Sódico é um antibiótico de amplo espectro da classe das aminopenicilinas, classicamente utilizado no tratamento de infecções bacterianas como pneumonia, infecções urinárias e meningite bacteriana.
No ciclo de processamento atual, o modelo TxGNN **não gerou nenhuma predição** de nova indicação para este fármaco.
A avaliação está comprometida pela ausência de registros no mercado brasileiro e pela inexistência de candidatos de reposicionamento no pack de evidências.

---

## Visão Geral Rápida

| Item | Conteúdo |
|------|------|
| Indicação Original | PENICILINA DE AMPLO ESPECTRO; ANTINFECCIOSOS; ANTIBIOTICOS SISTEMICOS SIMPLES; ANTIBIOTICOS SISTEMICOS-ASSOCIACOES MEDICAMENTOSAS |
| Nova Indicação Prevista | Laryngitis |
| Pontuação de Previsão TxGNN | 0.9997 |
| Nível de Evidência | — |
| Situação no Mercado Brasileiro | Comercializado (registros ativos: pelo menos 16) |
| Número de Registros | pelo menos 20 |
| Decisão Recomendada | Hold |

---

## Por Que Não Há Predições?

Ampicillin Sódico é o sal sódico da ampicilina, enquanto o grafo TxGNN tipicamente indexa o composto-pai pela forma de base livre (ampicillin, DrugBank DB00415). A discrepância de nomenclatura entre o nome submetido ("AMPICILLIN SODIUM") e o identificador canônico no DrugBank pode explicar o resultado `success / 0 registros` na consulta ANVISA e a ausência de mapeamento automático. Uma re-submissão usando o nome INN simplificado **ampicillin** ou o DrugBank ID `DB00415` provavelmente resolverá o problema.

---

## Informações de Comercialização no Brasil

<!-- licenses:begin -->

| Registro | Produto | Situação |
|------|------|------|
| 100430687 | AMPLACILINA | Ativo |
| 100430793 | SULBACTAM SÓDICO + AMPICILINA SÓDICA | Ativo |
| 102350431 | AMPICILINA | Ativo |
| 103700299 | AMPICILINA SÓDICA | Ativo |
| 103700793 | ULCTAM | Ativo |
| 116370098 | CILINON | Ativo |
| 116370186 | AMPICILINA SÓDICA + SULBACTAM SÓDICO | Ativo |
| 116370202 | AMPCTAN | Ativo |
| 118190010 | AMPICILAB | Ativo |
| 118190170 | AMPICILINA | Ativo |
| 125680144 | AMPICILINA | Ativo |
| 125680201 | AMPICILINA | Ativo |
| 155620032 | AMPICILINA SÓDICA + SULBACTAM SÓDICA | Ativo |
| 174200006 | AMPICILINA SÓDICA | Ativo |
| 174200008 | AMPICILINA SÓDICA + SULBACTAM SÓDICA | Ativo |
| 188300001 | AMPICILINA SÓDICA + SULBACTAM SÓDICO | Ativo |
| 100410185 | AMPLATIL | Cancelado |
| 100410214 | AMPICILINA SÓDICA + SULBACTAM SÓDICO | Cancelado |
| 100430755 | AMPICILINA | Cancelado |
| 103700673 | TEUPLAFEC | Cancelado |

Os dados contêm apenas parte dos registros; a lista pode estar incompleta.

<!-- licenses:end -->

## Considerações de Segurança

Consulte a bula para informações de segurança.

---

## Conclusão e Próximos Passos

**Decisão: Hold**

**Justificativa:**
Não há base de evidências computacionais para avançar neste momento.

**Para prosseguir, é necessário:**
- **Resolver o mapeamento DrugBank**: Re-submeter a consulta com o nome INN canônico `ampicillin` ou com o ID `DB00415` para localizar corretamente o nó no grafo TxGNN
- **Re-executar o pipeline de predição** após confirmação do mapeamento, a fim de obter scores TxGNN válidos
- **Consultar ANVISA diretamente**: Verificar se há registros sob variações do nome (ampicilina, ampicillin trihydrate, ampicillin sodium) para atualizar o campo `market_status`
- **Recuperar MOA e dados de segurança**: Preencher mecanismo de ação via DrugBank API (`DB00415`) e obter advertências/contraindicações da bula ANVISA para viabilizar a análise de segurança da fase S1
## Aviso de isenção de responsabilidade

Este conteúdo é apenas para fins de pesquisa e não constitui aconselhamento médico.
É necessária validação clínica antes de qualquer aplicação clínica.

---


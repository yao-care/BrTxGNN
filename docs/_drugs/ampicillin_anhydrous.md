---
layout: default
title: Ampicillin Anhydrous
parent: Apenas Predição do Modelo (L5)
nav_order: 66
evidence_level: L5
indication_count: 9
drugbank_id: DB00415
monitor_inn: "Ampicillin"
predicted_indications: ["laryngitis", "Ureaplasma urethritis", "chronic rhinosinusitis", "chronic ethmoidal sinusitis", "gingivitis", "paranasal sinus neoplasm (disease)", "bacterial arthritis", "conjunctivitis", "pericoronitis"]
last_modified_at: 2026-12-22
description: "Ampicillin Anhydrous: nova indicação prevista, Laryngitis (nível de evidência L5). Indicação original: PENICILINA DE AMPLO ESPECTRO"
---

# Ampicillin Anhydrous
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

## Ampicillin Anhydrous: Laryngitis
{: .text-alpha }

## Resumo em Uma Frase

Ampicillin Anhydrous é a forma anidra da ampicilina, antibiótico de amplo espectro da classe das aminopenicilinas (β-lactâmicos), classicamente utilizado no tratamento de infecções bacterianas.
O modelo TxGNN **não gerou previsões de reposicionamento** para este composto no ciclo de dados atual,
pois o DrugBank ID não foi mapeado, impedindo a execução do algoritmo de reposicionamento.

---

## Visão Geral Rápida

| Item | Conteúdo |
|------|------|
| Indicação Original | PENICILINA DE AMPLO ESPECTRO; ANTINFECCIOSOS; ANTIBIOTICOS SISTEMICOS SIMPLES; ANTIBIOTICOS SISTEMICOS-ASSOCIACOES MEDICAMENTOSAS |
| Nova Indicação Prevista | Laryngitis |
| Pontuação de Previsão TxGNN | 0.9997 |
| Nível de Evidência | L5 – Sem previsão disponível |
| Situação no Mercado Brasileiro | Comercializado (registros ativos: pelo menos 16) |
| Número de Registros | pelo menos 20 |
| Decisão Recomendada | Hold |

---

## Por que Não Houve Previsão?

Ampicillin Anhydrous é a forma anidra da ampicilina, antibiótico de amplo espectro da família das aminopenicilinas. Atua inibindo as PBPs (Proteínas Ligantes de Penicilina), enzimas essenciais à síntese da parede celular bacteriana, levando à lise e morte do microrganismo. Essa classe é ativa contra uma ampla gama de bactérias Gram-positivas e Gram-negativas.

A ausência de previsões TxGNN não indica que o composto seja inadequado para reposicionamento, mas sim que o pipeline não dispôs de informações mínimas para processá-lo. Dois problemas foram identificados:

1. **DrugBank ID não mapeado**: Sem a vinculação a um nó da rede de conhecimento do TxGNN, o algoritmo de reposicionamento não é executado. O DrugBank ID provável para ampicilina base é **DB00415**; é necessário validar esse mapeamento e reprocessar o pipeline.
2. **Sem registros ANVISA para esta denominação**: Nenhuma licença ativa foi encontrada para "AMPICILLIN ANHYDROUS" no Brasil. A ampicilina pode estar registrada sob denominação distinta (e.g., ampicilina tri-hidratada), o que demanda verificação cruzada antes de concluir ausência de mercado.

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
Sem previsão gerada pelo TxGNN e sem registros ANVISA confirmados para esta denominação específica, não existem evidências suficientes para conduzir uma avaliação de reposicionamento no ciclo atual. Trata-se de uma lacuna de dados no pipeline, não de uma contraindicação ao composto.

**Para prosseguir, é necessário:**
- Validar e mapear o DrugBank ID correto (candidato: **DB00415** – ampicillin) e reprocessar o pipeline TxGNN
- Verificar se ampicilina em outras formas farmacêuticas ou denominações possui registros ANVISA ativos que abranjam esta forma anidra
- Obter dados completos de MOA via DrugBank API (lacuna DG002 — prioridade Alta)
- Baixar e analisar a bula na ANVISA para advertências e contraindicações (lacuna DG001 — prioridade Bloqueante)
- Após resolução das lacunas, reexecutar o Evidence Pack e gerar novo relatório de avaliação
## Aviso de isenção de responsabilidade

Este conteúdo é apenas para fins de pesquisa e não constitui aconselhamento médico.
É necessária validação clínica antes de qualquer aplicação clínica.

---


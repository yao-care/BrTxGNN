---
layout: default
title: Avibactam Sodium
parent: Apenas Predição do Modelo (L5)
nav_order: 94
evidence_level: L5
indication_count: 4
drugbank_id: DB09060
monitor_inn: "Avibactam"
predicted_indications: ["ureter tuberculosis", "urinary schistosomiasis", "polyclonal hyperviscosity syndrome", "hyperamylasemia"]
last_modified_at: 2026-12-22
description: "Avibactam Sodium: nova indicação prevista, Ureter tuberculosis (nível de evidência L5). Indicação original: ANTIBACTERIANOS PARA USO SISTÊMICO"
---

# Avibactam Sodium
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

## Avibactam Sodium: Ureter tuberculosis
{: .text-alpha }

## Resumo em Uma Frase

Avibactam sódico é um inibidor de beta-lactamase não-beta-lactâmico, utilizado em combinação com ceftazidima para tratar infecções bacterianas por gram-negativos multirresistentes.
O modelo TxGNN **não gerou predições de reposicionamento** para este fármaco nesta rodada de análise, impossibilitando a identificação de novas indicações candidatas.
O fármaco **não possui registros** no Brasil, e os dados essenciais de segurança e mecanismo de ação precisam ser complementados antes de qualquer avaliação adicional.

---

## Visão Geral Rápida

| Item | Conteúdo |
|------|------|
| Indicação Original | ANTIBACTERIANOS PARA USO SISTÊMICO |
| Nova Indicação Prevista | Ureter tuberculosis |
| Pontuação de Previsão TxGNN | 0.9911 |
| Nível de Evidência | L5 — sem predições geradas pelo modelo |
| Situação no Mercado Brasileiro | Comercializado (registros ativos: 2 de 2) |
| Número de Registros | 2 (ativos: 2) |
| Decisão Recomendada | Hold |

---

## Por que Não Há Predições Disponíveis?

Avibactam sódico é um inibidor de beta-lactamase de nova geração, ativo contra enzimas das classes A, C e parte da classe D (incluindo KPC e OXA-48). É utilizado exclusivamente em combinação com ceftazidima — o produto combinado (ceftazidima/avibactam) restaura a atividade antibacteriana frente a organismos como *Klebsiella pneumoniae* produtora de carbapenemase e *Pseudomonas aeruginosa* resistente. Avibactam sódico, por si só, não possui atividade antibacteriana intrínseca.

Nesta rodada de análise, o pipeline TxGNN não produziu candidatos de reposicionamento para este fármaco.

A consulta ao DrugBank retornou 1 resultado no log de rastreamento, indicando que o composto existe na base, mas o ID não foi capturado no Evidence Pack. Confirmar esse ID e re-executar o mapeamento é o passo mais crítico para desbloquear as predições.

---

## Informações de Comercialização no Brasil

<!-- licenses:begin -->

| Registro | Produto | Situação |
|------|------|------|
| 121100443 | TORGENA | Ativo |
| 121100486 | RYAMBIC | Ativo |

<!-- licenses:end -->

## Considerações de Segurança

Consulte a bula para informações de segurança.

---

## Conclusão e Próximos Passos

**Decisão: Hold**

**Justificativa:**
O modelo TxGNN não gerou nenhuma predição de reposicionamento para avibactam sódico, e os dados regulatórios, de segurança e mecanismo de ação estão ausentes ou incompletos. Sem esses elementos, não há base técnica suficiente para avançar na avaliação.

**Para prosseguir, é necessário:**
- **[Bloqueante]** Confirmar o DrugBank ID de avibactam sódico a partir do resultado já retornado pela consulta ao DrugBank, e re-executar o mapeamento no pipeline TxGNN
- **[Alta prioridade]** Obter a bula/monografia do produto (ex.: Avycaz, registrado na FDA e EMA) para preencher MOA, advertências e contraindicações
- Re-executar o pipeline TxGNN completo após correção do mapeamento de identidade do fármaco
- Avaliar se o reposicionamento deve ser analisado para avibactam sódico como entidade isolada ou para a combinação ceftazidima/avibactam como um único agente terapêutico
## Aviso de isenção de responsabilidade

Este conteúdo é apenas para fins de pesquisa e não constitui aconselhamento médico.
É necessária validação clínica antes de qualquer aplicação clínica.

---


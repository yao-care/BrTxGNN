---
layout: default
title: Dexamethasone Phosphate
parent: Apenas Predição do Modelo (L5)
nav_order: 303
evidence_level: L5
indication_count: 9
drugbank_id: DB01234
monitor_inn: "Dexamethasone"
predicted_indications: ["alopecia mucinosa", "telogen effluvium", "Quinquaud's folliculitis decalvans", "alopecia antibody deficiency", "hereditary hypotrichosis with recurrent skin vesicles", "alopecia-intellectual disability-hypergonadotropic hypogonadism syndrome", "atrichia with papular lesions", "alopecia universalis onychodystrophy vitiligo", "prolapse of lacrimal gland"]
last_modified_at: 2026-12-22
description: "Dexamethasone Phosphate: nova indicação prevista, Alopecia mucinosa (nível de evidência L5). Indicação original: GLICOCORTICOIDES SISTEMICOS"
---

# Dexamethasone Phosphate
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

## Dexamethasone Phosphate: Alopecia mucinosa
{: .text-alpha }

## Resumo em Uma Frase

Dexametasona fosfato é um glicocorticoide sintético com atividade anti-inflamatória e imunossupressora.
O modelo TxGNN prevê que pode ser eficaz para **alopecia mucinosa (alopecia mucinosa)**,
mas até o momento há **0 ensaios clínicos** e **0 publicações** apoiando esta direção. A previsão se baseia apenas no modelo.

## Visão Geral Rápida

| Item | Conteúdo |
|------|------|
| Indicação Original | GLICOCORTICOIDES SISTEMICOS; GLICOCORTICOIDES TOPICO OFTALMOLOGICO SIMPLES; ANTINFECCIOSOS TOPICOS PARA USO OFTALMICO; ANTINFECCIOSOS TOPICOS-ASSOCIACOES MEDICAMENTOSAS |
| Nova Indicação Prevista | Alopecia mucinosa |
| Pontuação de Previsão TxGNN | 0.9999 |
| Nível de Evidência | L5 |
| Situação no Mercado Brasileiro | Comercializado (registros ativos: pelo menos 15) |
| Número de Registros | pelo menos 20 |
| Decisão Recomendada | Hold |

## Por que Esta Previsão é Razoável?

Segundo a seção “Mechanism of Action” da bula aprovada pela FDA dos EUA (Prescribing Information) para Dexamethasone Phosphate (tradução não oficial): “Demonstrou-se que a dexametasona, um corticosteroide, suprime a inflamação ao inibir múltiplas citocinas inflamatórias, resultando em diminuição do edema, da deposição de fibrina, do extravasamento capilar e da migração de células inflamatórias.” Texto original em inglês: "Dexamethasone, a corticosteroid, has been shown to suppress inflammation by inhibiting multiple inflammatory cytokines resulting in decreased edema, fibrin deposition, capillary leakage and migration of inflammatory cells." ([DailyMed: Ozurdex (dexamethasone) prescribing information, Allergan, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=4b204f44-6e8a-4d17-803c-268f0b04679f), versão de 2026-03-11; acessado em 2026-12-21). Segundo conhecimento geral da classe, a dexametasona é um glicocorticoide que modula a inflamação e a atividade imune.

A alopecia mucinosa (mucinose folicular) é uma condição inflamatória do folículo piloso. Por isso, é plausível, em teoria, que um corticosteroide reduza a inflamação local. Trata-se, porém, de uma hipótese: o modelo atribui pontuação muito alta (0,9999), mas nenhum ensaio clínico ou publicação foi reunido para sustentá-la, e o mecanismo não pôde ser conferido com dados do fármaco.

## Evidências de Ensaios Clínicos

Atualmente não há ensaios clínicos relacionados registrados.

## Evidências da Literatura

Atualmente não há literatura relacionada.

## Informações de Comercialização no Brasil

Há pelo menos 20 registros nos dados compilados, e a lista pode estar incompleta. Entre os registros listados, 15 estão válidos e 5 cancelados. Principais registros:

<!-- licenses:begin -->

| Registro | Produto | Situação |
|------|------|------|
| 100681097 | MAXIDEX | Ativo |
| 102350515 | DEXAMETASONA | Ativo |
| 102350702 | DEXAMETASONA | Ativo |
| 102980486 | MAXIFLOX D | Ativo |
| 103700284 | DEXAMETASONA | Ativo |
| 103700552 | DEXAMETASONA | Ativo |
| 105730303 | DECADRON | Ativo |
| 105830987 | BIANCORT | Ativo |
| 110850035 | DEXAMETASONA | Ativo |
| 125680056 | DEXAMETASONA | Ativo |
| 154230073 | DEXAMETASONA | Ativo |
| 154230156 | BEXETON | Ativo |
| 154230312 | DUODEX | Ativo |
| 167730518 | DEXAMETASONA | Ativo |
| 198600020 | OZURDEX | Ativo |
| 100431384 | KOIDEXA | Cancelado |
| 105830879 | DEXAMETASONA | Cancelado |
| 115600100 | DEXADEN | Cancelado |
| 135690708 | PROFLOX D | Cancelado |
| 170420030 | CLORIDRATO DE CIPROFLOXACINA + DEXAMETASONA | Cancelado |

Os dados contêm apenas parte dos registros; a lista pode estar incompleta.

<!-- licenses:end -->

## Considerações de Segurança

Consulte a bula para informações de segurança.

## Conclusão e Próximos Passos

**Decisão: Hold**

**Justificativa:**
A previsão para alopecia mucinosa tem pontuação alta, mas nenhum ensaio clínico ou publicação a respalda (nível L5), e faltam dados de mecanismo e de segurança.

**Para prosseguir, é necessário:**
- Obter dados do mecanismo de ação (por exemplo, via DrugBank)
- Obter e analisar a bula da ANVISA (advertências e contraindicações)
- Realizar busca dirigida de literatura e de ensaios sobre corticosteroides na mucinose folicular
- Avaliar a compatibilidade da via de administração (sistêmica, tópica ou intralesional) com a doença-alvo

<!-- review:begin log -->

## Registro de verificação

Abaixo, o registro de verificação desta página. A frase que dizia não haver dados sobre o mecanismo de ação foi substituída por um trecho da bula oficial ou da base de dados citada (com tradução não oficial); as previsões do modelo, os níveis de evidência e as conclusões não foram reescritos.

| Data da verificação | Item | Ação | Fonte |
|------|------|------|------|
| 2026-12-21 | Frase “não há dados sobre o mecanismo de ação” substituída por trecho da bula dos EUA | Frase sobre a falta de dados do mecanismo de ação substituída por um trecho com fonte | [DailyMed: Ozurdex (dexamethasone) prescribing information, Allergan, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=4b204f44-6e8a-4d17-803c-268f0b04679f) |

<!-- review:end log -->

## Aviso de isenção de responsabilidade

Este conteúdo é apenas para fins de pesquisa e não constitui aconselhamento médico.
É necessária validação clínica antes de qualquer aplicação clínica.

---


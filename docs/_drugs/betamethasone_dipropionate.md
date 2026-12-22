---
layout: default
title: Betamethasone Dipropionate
parent: Apenas Predição do Modelo (L5)
nav_order: 128
evidence_level: L5
indication_count: 7
drugbank_id: DB00443
monitor_inn: "Betamethasone"
predicted_indications: ["alopecia mucinosa", "telogen effluvium", "Quinquaud's folliculitis decalvans", "alopecia antibody deficiency", "hereditary hypotrichosis with recurrent skin vesicles", "alopecia-intellectual disability-hypergonadotropic hypogonadism syndrome", "atrichia with papular lesions"]
last_modified_at: 2026-12-22
description: "Betamethasone Dipropionate: nova indicação prevista, Alopecia mucinosa (nível de evidência L5). Indicação original: GLICOCORTICOIDES TOP. SIMP. EXC. USO OFTALM"
---

# Betamethasone Dipropionate
{: .fs-9 }

Nível de evidência: **L5** | Indicações previstas: **7** 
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

## Betamethasone Dipropionate: Alopecia mucinosa
{: .text-alpha }

---

## Resumo

Betamethasone dipropionate é um corticosteroide sintético de alta potência, classicamente utilizado no tratamento de condições inflamatórias da pele, como dermatites, eczemas e psoríase.
O modelo TxGNN **não gerou nenhuma previsão de reposicionamento** para este fármaco nesta rodada de análise, impossibilitando a avaliação de novas indicações.
A ausência de dados regulatórios, de segurança e de mecanismo de ação no sistema impede a condução de uma avaliação completa neste momento.

---

## Visão Geral Rápida

| Item | Conteúdo |
|------|------|
| Indicação Original | GLICOCORTICOIDES TOP. SIMP. EXC. USO OFTALM.; CORTICOSTEROIDES TOPICOS; GLICOCORTICOIDES SISTEMICOS; ANTI-HISTAMINICOS SISTEMICOS; GLICOCORTICOIDES TOPICOS - ASSOCIACAO MEDICAMENTOSA; GLICOCORTICOIDES SISTEMICOS-ASSOCIACOES MEDICAMENTOSAS |
| Nova Indicação Prevista | Alopecia mucinosa |
| Pontuação de Previsão TxGNN | 0.9997 |
| Nível de Evidência | N/A (abaixo de L5 — sem previsão do modelo) |
| Situação no Mercado Brasileiro | Comercializado (registros ativos: pelo menos 19) |
| Número de Registros | pelo menos 20 |
| Decisão Recomendada | Hold |

---

## Por que Esta Avaliação Está Incompleta?

A consulta à base regulatória brasileira para "BETAMETHASONE DIPROPIONATE" não retornou nenhum registro ativo. Isso pode decorrer de variação de nomenclatura no sistema (ex.: "Betametasona Dipropionato"), de limitação técnica na consulta, ou de ausência efetiva de registros vigentes. Nota-se que a consulta ao DrugBank retornou 1 resultado, sugerindo que o fármaco existe na base global, mas os dados estruturados ainda não foram integrados ao Evidence Pack.

Segundo a seção “Mechanism of Action” da bula aprovada pela FDA dos EUA (Prescribing Information) para Betamethasone Dipropionate (tradução não oficial): “Os corticosteroides desempenham um papel na sinalização celular, na função imunológica, na inflamação e na regulação de proteínas; no entanto, o mecanismo de ação preciso de SERNIVO Spray no tratamento de adultos com psoríase em placas leve a moderada é desconhecido.” Texto original em inglês: "Corticosteroids play a role in cellular signaling, immune function, inflammation, and protein regulation; however, the precise mechanism of action of SERNIVO Spray in the treatment of adults with mild to moderate plaque psoriasis is unknown." ([DailyMed: Sernivo (betamethasone dipropionate) prescribing information, Primus Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b1b3d1b0-da9b-11eb-ad76-0800200c9a66), versão de 2026-12-11; acessado em 2026-12-21). Sem esses elementos, não é possível avaliar a plausibilidade mecanística nem o perfil de risco do fármaco.

Por fim, sem previsões do modelo TxGNN, não há indicação candidata para analisar. O pipeline de predição precisará ser re-executado após a resolução das lacunas de dados para que uma avaliação de reposicionamento possa ser conduzida.

---

## Informações de Comercialização no Brasil

<!-- licenses:begin -->

| Registro | Produto | Situação |
|------|------|------|
| 101070233 | BETNOVATE | Ativo |
| 102350570 | BETAMETASONA | Ativo |
| 102350607 | CELERGIN | Ativo |
| 102350652 | DIPROPIONATO DE BETAMETASONA + ÁCIDO SALICÍLICO | Ativo |
| 102350711 | DIPROPIONATO DE BETAMETASONA | Ativo |
| 103700183 | BENEVAT | Ativo |
| 103850110 | CORTIFAR | Ativo |
| 104970188 | BETAPROSPAN | Ativo |
| 105830359 | VALERATO BETAMETASONA | Ativo |
| 125680060 | BETAMETASONA | Ativo |
| 125680105 | VALERATO DE BETAMETASONA | Ativo |
| 125680110 | DIPROPIONATO DE BETAMETASONA + ÁCIDO SALICÍLICO | Ativo |
| 141070019 | DERMOVAT | Ativo |
| 141070101 | VALERATO DE BETAMETASONA | Ativo |
| 155840156 | VALERATO DE BETAMETASONA | Ativo |
| 155840178 | VALERATO DE BETAMETASONA | Ativo |
| 155840704 | DIPROPIONATO DE BETAMETASONA | Ativo |
| 178170799 | DIPROSONE | Ativo |
| 183260239 | VALERATO DE BETAMETASONA | Ativo |
| 101070216 | BETNOVATE N | Cancelado |

Os dados contêm apenas parte dos registros; a lista pode estar incompleta.

<!-- licenses:end -->

## Considerações de Segurança

Consulte a bula para informações de segurança.

---

## Conclusão e Próximos Passos

**Decisão: Hold**

**Justificativa:**
O Evidence Pack não contém previsões de reposicionamento nem dados regulatórios ou de segurança suficientes para emitir qualquer recomendação. A avaliação está bloqueada por lacunas de dados estruturais que precisam ser resolvidas antes de qualquer análise.

**Para prosseguir, é necessário:**
- Verificar nomenclatura do fármaco no sistema ANVISA (possíveis variantes: "Betametasona Dipropionato", "Betamethasone 17,21-dipropionate")
- Extrair dados de MOA via DrugBank API (a consulta retornou 1 resultado — recuperar e estruturar)
- Baixar e analisar a bula oficial (PDF) para extrair advertências, contraindicações e interações
- Resolver as lacunas DG001 (Bloqueante) e DG002 (Alta) listadas no meta do Evidence Pack
- Re-executar o pipeline TxGNN para obter previsões de reposicionamento com os dados completos

<!-- review:begin log -->

## Registro de verificação

Abaixo, o registro de verificação desta página. A frase que dizia não haver dados sobre o mecanismo de ação foi substituída por um trecho da bula oficial ou da base de dados citada (com tradução não oficial); as previsões do modelo, os níveis de evidência e as conclusões não foram reescritos.

| Data da verificação | Item | Ação | Fonte |
|------|------|------|------|
| 2026-12-21 | Frase “não há dados sobre o mecanismo de ação” substituída por trecho da bula dos EUA | Frase sobre a falta de dados do mecanismo de ação substituída por um trecho com fonte | [DailyMed: Sernivo (betamethasone dipropionate) prescribing information, Primus Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b1b3d1b0-da9b-11eb-ad76-0800200c9a66) |

<!-- review:end log -->

## Aviso de isenção de responsabilidade

Este conteúdo é apenas para fins de pesquisa e não constitui aconselhamento médico.
É necessária validação clínica antes de qualquer aplicação clínica.

---


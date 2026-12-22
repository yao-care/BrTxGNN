---
layout: default
title: Betamethasone Valerate
parent: Apenas Predição do Modelo (L5)
nav_order: 129
evidence_level: L5
indication_count: 7
drugbank_id: DB00443
monitor_inn: "Betamethasone"
predicted_indications: ["alopecia mucinosa", "telogen effluvium", "Quinquaud's folliculitis decalvans", "alopecia antibody deficiency", "hereditary hypotrichosis with recurrent skin vesicles", "alopecia-intellectual disability-hypergonadotropic hypogonadism syndrome", "atrichia with papular lesions"]
last_modified_at: 2026-12-22
description: "Betamethasone Valerate: nova indicação prevista, Alopecia mucinosa (nível de evidência L5). Indicação original: GLICOCORTICOIDES TOP. SIMP. EXC. USO OFTALM"
---

# Betamethasone Valerate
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

## Betamethasone Valerate: Alopecia mucinosa
{: .text-alpha }

## Resumo

Betamethasone Valerate é um corticosteroide tópico de potência média a alta, classicamente utilizado no tratamento de condições inflamatórias da pele, como eczema, psoríase e dermatites.
O modelo TxGNN **não gerou previsões de reposicionamento** para este fármaco no ciclo de análise atual, possivelmente por ausência do identificador DrugBank ID no grafo de conhecimento.
Os dados de segurança apresentam lacunas críticas.

<!-- review:begin br-lic-20261106-betamethasone_valerate-1 -->

> **Correção de verificação (2026-11-06)**: Texto original: “O medicamento **não possui registros ativos** no mercado brasileiro, e os dados de segurança apresentam lacunas críticas.” Removido: a afirmação de que os registros estariam cancelados, vencidos ou inválidos não correspondia aos dados de registro (dados abertos de medicamentos da ANVISA, em 2026-11-06). Fonte: [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv).

<!-- review:end br-lic-20261106-betamethasone_valerate-1 -->

---

## Visão Geral Rápida

| Item | Conteúdo |
|------|----------|
| Indicação Original | GLICOCORTICOIDES TOP. SIMP. EXC. USO OFTALM.; CORTICOSTEROIDES TOPICOS; GLICOCORTICOIDES SISTEMICOS; ANTI-HISTAMINICOS SISTEMICOS; GLICOCORTICOIDES TOPICOS - ASSOCIACAO MEDICAMENTOSA; GLICOCORTICOIDES SISTEMICOS-ASSOCIACOES MEDICAMENTOSAS |
| Nova Indicação Prevista | Alopecia mucinosa |
| Pontuação de Previsão TxGNN | 0.9997 |
| Nível de Evidência | N/A |
| Situação no Mercado Brasileiro | Comercializado (registros ativos: pelo menos 19) |
| Número de Registros ANVISA | pelo menos 20 |
| Decisão Recomendada | **Hold** |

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

Os dados de advertências e contraindicações não estão disponíveis neste Evidence Pack. Consulte a bula ou referência farmacológica oficial para informações de segurança.

---

## Conclusão e Próximos Passos

**Decisão: Hold**

**Justificativa:**
O modelo TxGNN não produziu previsões de reposicionamento para este fármaco — o que, aliado à ausência de DrugBank ID e à falta de registro ANVISA, torna inviável qualquer análise de reposicionamento neste ciclo.

**Para prosseguir, é necessário:**
- **Resolver o DrugBank ID ausente**: o log de consulta registrou 1 resultado no DrugBank, mas o identificador não foi capturado no objeto `drug` — verificar e corrigir o pipeline de extração
- **Re-executar a predição TxGNN** com o DrugBank ID correto para gerar candidatos de reposicionamento
- **Verificar o status ANVISA**: confirmar se há registros com denominação alternativa (ex.: Betametasona Valerato, Betamethasone 17-valerate)
- **Coletar dados de MOA**: utilizar o DrugBank ID recuperado para consultar mecanismo de ação via API
- **Obter advertências e contraindicações**: baixar bula de referência (ANVISA, EMA ou FDA) para completar o perfil de segurança

<!-- review:begin log -->

## Registro de verificação

Abaixo está o registro de verificação desta página: afirmações conferidas com os dados oficiais de registro (dados abertos de medicamentos da ANVISA). As correções se limitam a fatos básicos; as previsões do modelo, os níveis de evidência e as conclusões não foram reescritos.

| Data da verificação | Item | Ação | Fonte |
|------|------|------|------|
| 2026-11-06 | Removido: “medicamento **não possui registros ativos** no mercado brasileiro, e o” | Corrigido | [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |

<!-- review:end log -->

## Aviso de isenção de responsabilidade

Este conteúdo é apenas para fins de pesquisa e não constitui aconselhamento médico.
É necessária validação clínica antes de qualquer aplicação clínica.

---


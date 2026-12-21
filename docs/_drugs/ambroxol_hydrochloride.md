---
layout: default
title: Ambroxol Hydrochloride
parent: Apenas Predição do Modelo (L5)
nav_order: 49
evidence_level: L5
indication_count: 4
drugbank_id: DB06742
monitor_inn: "Ambroxol"
predicted_indications: ["nasal cavity disease", "vulvovaginal candidiasis", "faucial diphtheria", "cervical disc degenerative disorder"]
last_modified_at: 2026-12-22
description: "Ambroxol Hydrochloride: nova indicação prevista, Nasal cavity disease (nível de evidência L5). Indicação original: EXPECTORANTES BALSAMICOS E MUCOLITICO"
---

# Ambroxol Hydrochloride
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

## Ambroxol Hydrochloride: Nasal cavity disease
{: .text-alpha }

## Resumo em Uma Frase

Ambroxol Hydrochloride é um agente mucolítico e secretolítico amplamente utilizado no tratamento de doenças respiratórias em todo o mundo.
Sem previsões disponíveis, não é possível realizar a análise de evidências padrão.

---

## Visão Geral Rápida

| Item | Conteúdo |
|------|------|
| Indicação Original | EXPECTORANTES BALSAMICOS E MUCOLITICO; EXPECTORANTES; EXPECTORANTES SIMPLES |
| Nova Indicação Prevista | Nasal cavity disease |
| Pontuação de Previsão TxGNN | 0.9991 |
| Nível de Evidência | L5 — sem resultados de predição |
| Situação no Mercado Brasileiro | Comercializado (registros ativos: pelo menos 20) |
| Número de Registros | pelo menos 20 |
| Decisão Recomendada | Hold |

---

## Por que Não Há Previsão Disponível?

O Evidence Pack retornou `predicted_indications: []` — ou seja, o pipeline TxGNN não produziu nenhuma candidatura de reposicionamento para este fármaco neste ciclo. Há duas causas prováveis:

**1. Falha de mapeamento no grafo de conhecimento:** O campo `drugbank_id` está ausente (`null`). O pipeline depende do DrugBank ID para localizar o nó do fármaco no grafo. Embora a consulta ao DrugBank tenha retornado 1 resultado (`result_status: success`), o ID não foi propagado para os campos do Evidence Pack — bloqueando as etapas de predição KG e DL.

**2. A normalização do nome precisa mapear a forma de sal para o INN base antes da predição.

> Ambroxol é o metabólito ativo da bromexina. Fora deste Evidence Pack, a literatura científica reporta potencial terapêutico em condições como Doença de Gaucher (variante GBA), síndromes de dor neuropática e distúrbios lisossomais — mas essas observações **não integram o Evidence Pack atual** e não devem fundamentar decisões formais de reposicionamento sem dados estruturados.

---

## Informações de Comercialização no Brasil

<!-- licenses:begin -->

| Registro | Produto | Situação |
|------|------|------|
| 100580039 | FLUIBRON | Ativo |
| 102350481 | CLORIDRATO DE AMBROXOL | Ativo |
| 103700220 | MUCOXOLAN | Ativo |
| 105350132 | SPECTOFLUX | Ativo |
| 105710171 | CLORIDRATO DE AMBROXOL | Ativo |
| 105830885 | CLORIDRATO DE AMBROXOL | Ativo |
| 110850039 | CLORIDRATO DE AMBROXOL | Ativo |
| 118190362 | MULKSIN | Ativo |
| 125680039 | CLORIDRATO DE AMBROXOL | Ativo |
| 125680348 | ESPECBAC | Ativo |
| 125680371 | ESPECBAC | Ativo |
| 138410084 | CLORIDRATO DE AMBROXOL | Ativo |
| 143810087 | AMBROXMEL | Ativo |
| 143810089 | CLORIDRATO DE AMBROXOL | Ativo |
| 147610014 | CLORIDRATO DE AMBROXOL | Ativo |
| 154230067 | CLORIDRATO DE AMBROXOL | Ativo |
| 154230090 | FLUISOLVAN | Ativo |
| 155840313 | CLORIDRATO DE AMBROXOL | Ativo |
| 155840349 | NEOSSOLVAN | Ativo |
| 196240003 | BEXMUCO | Ativo |

Os dados contêm apenas parte dos registros; a lista pode estar incompleta.

<!-- licenses:end -->

Nenhum registro encontrado na base de dados regulatória consultada (0 licenças).

> **Nota importante:** Ambroxol Hydrochloride é amplamente comercializado em países da América Latina sob marcas como Mucosolvan, Ambroxil e outras. A ausência de registros pode refletir uma falha na consulta ou uma incompatibilidade de nomenclatura com a base ANVISA. Recomenda-se verificação direta em [consulta.anvisa.gov.br](https://consulta.anvisa.gov.br/).

---

## Considerações de Segurança

Consulte a bula para informações de segurança.

---

## Conclusão e Próximos Passos

**Decisão: Hold**

**Justificativa:**
O Evidence Pack não contém previsões de reposicionamento, dados de segurança estruturados ou registros regulatórios verificáveis, tornando inviável qualquer avaliação de viabilidade clínica neste momento.

**Para prosseguir, é necessário:**
- 🔴 **[DG001 — Bloqueante]** Obter advertências e contraindicações via bula ANVISA: baixar PDF do produto e extrair seções de segurança
- 🟠 **[DG002 — Alta]** Resolver DrugBank ID via API DrugBank (a consulta já retornou 1 resultado — propagar o ID para o campo `drug.drugbank_id`)
- ✅ **Verificar status ANVISA** diretamente para confirmar se o fármaco está comercializado no Brasil com outra denominação ou como componente de associação
## Aviso de isenção de responsabilidade

Este conteúdo é apenas para fins de pesquisa e não constitui aconselhamento médico.
É necessária validação clínica antes de qualquer aplicação clínica.

---


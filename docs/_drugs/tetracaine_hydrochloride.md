---
layout: default
title: Tetracaine Hydrochloride
parent: Apenas Predição do Modelo (L5)
nav_order: 919
evidence_level: L5
indication_count: 9
drugbank_id: DB09085
monitor_inn: "Tetracaine"
predicted_indications: ["acrodermatitis chronica atrophicans", "neonatal dermatomyositis", "bronchitis", "secondary interstitial lung disease specific to childhood associated with a connective tissue disease", "acne keloid", "hydroa vacciniforme, familial", "amyopathic dermatomyositis", "cauda equina syndrome", "irritable bowel syndrome"]
last_modified_at: 2026-12-22
description: "Tetracaine Hydrochloride: nova indicação prevista, Acrodermatitis chronica atrophicans (nível de evidência L5). Indicação original: ANESTESICOS LOCAIS"
---

# Tetracaine Hydrochloride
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

## Tetracaine Hydrochloride: Acrodermatitis chronica atrophicans
{: .text-alpha }

---

## Resumo em Uma Frase

Tetracaine Hydrochloride é um anestésico local da classe éster, utilizado classicamente em anestesia oftalmológica, raquianestesia e anestesia tópica de mucosas.
Nesta versão do pipeline, o modelo TxGNN **não gerou previsões de reposicionamento** para este fármaco, e **nenhum registro ativo foi localizado na ANVISA**.
A ausência de dados preditivos, evidências clínicas e registro regulatório resulta em avaliação **Hold**.

---

## Visão Geral Rápida

| Item | Conteúdo |
|------|------|
| Indicação Original | ANESTESICOS LOCAIS; ANTINFECCIOSOS E ANTISSEPTICOS TOPICOS PARA OROFARINGE; GLICOCORTICOIDES TOPICOS - ASSOCIACAO MEDICAMENTOSA |
| Nova Indicação Prevista | Acrodermatitis chronica atrophicans |
| Pontuação de Previsão TxGNN | 0.9993 |
| Nível de Evidência | L5 (sem estudos reais associados) |
| Situação no Mercado Brasileiro | Comercializado (registros ativos: 5 de 5) |
| Número de Registros | 5 (ativos: 5) |
| Decisão Recomendada | Hold |

---

## Informações de Comercialização no Brasil

<!-- licenses:begin -->

| Registro | Produto | Situação |
|------|------|------|
| 101430075 | PLIAGLIS | Ativo |
| 102980552 | LIDOCAÍNA + TETRACAÍNA | Ativo |
| 102980565 | SKINCAINE | Ativo |
| 103900162 | OTO BETNOVATE | Ativo |
| 178170933 | HEXOMEDINE | Ativo |

<!-- licenses:end -->

## Considerações de Segurança

Consulte a bula para informações de segurança.

---

## Conclusão e Próximos Passos

**Decisão: Hold**

**Justificativa:**
O pipeline TxGNN não gerou previsões de reposicionamento para Tetracaine Hydrochloride nesta execução, e o fármaco não possui registros ativos na ANVISA. Sem dados preditivos nem base regulatória brasileira estabelecida, não há substrato suficiente para avançar à avaliação clínica.

**Para prosseguir, é necessário:**
- Obter o **DrugBank ID** correspondente para viabilizar o enriquecimento de MOA, categorias farmacológicas e dados de segurança estruturados
- Investigar registros na ANVISA sob sinônimos: **Tetracaína**, **Cloridrato de Tetracaína**, **Amethocaine Hydrochloride**
- Baixar a bula disponível no portal da ANVISA (caso exista produto registrado sob outro nome) para preencher advertências, contraindicações e interações medicamentosas
- Considerar re-execução do pipeline após correção do identificador do fármaco, pois a consulta ao DrugBank retornou 1 resultado (ver `query_log` id=3), indicando que o mapeamento pode ser recuperável
## Aviso de isenção de responsabilidade

Este conteúdo é apenas para fins de pesquisa e não constitui aconselhamento médico.
É necessária validação clínica antes de qualquer aplicação clínica.

---


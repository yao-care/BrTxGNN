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
last_modified_at: 2026-12-23
description: "Avibactam Sodium: nova indicação prevista, Tuberculose do ureter (ureter tuberculosis) (nível de evidência L5). Indicação original: ANTIBACTERIANOS PARA USO SISTÊMICO"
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

## Avibactam Sodium: Tuberculose do ureter (ureter tuberculosis)
{: .text-alpha }

## Resumo em Uma Frase

Avibactam sódico é um inibidor de beta-lactamases, usado apenas em associação com um antibacteriano (ceftazidima) no tratamento de infecções bacterianas.
O modelo TxGNN prevê que pode ser eficaz para **tuberculose do ureter (ureter tuberculosis)**, mas atualmente há **0 ensaios clínicos** e **0 publicações** nos dados compilados para este relatório apoiando esta direção.

## Visão Geral Rápida

| Item | Conteúdo |
|------|------|
| Indicação Original | ANTIBACTERIANOS PARA USO SISTÊMICO |
| Nova Indicação Prevista | Tuberculose do ureter (ureter tuberculosis) |
| Pontuação de Previsão TxGNN | 0.9911 |
| Nível de Evidência | L5 |
| Situação no Mercado Brasileiro | Comercializado (registros ativos: 2 de 2) |
| Número de Registros | 2 (ativos: 2) |
| Decisão Recomendada | Hold |

## Por que Esta Previsão é Razoável?

Segundo o ChEMBL (EMBL-EBI), o mecanismo de ação registrado para Avibactam Sodium é (tradução não oficial): “Inibidor da beta-lactamase bacteriana TEM”. Texto original em inglês: "Bacterial beta-lactamase TEM inhibitor" ([ChEMBL CHEMBL2107817 (avibactam sodium): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL2107817), CC BY-SA 3.0; acessado em 2026-12-22). Pelo conhecimento geral, o avibactam é um inibidor de beta-lactamases não beta-lactâmico, ativo contra enzimas das classes A, C e algumas da classe D, e é utilizado apenas em combinação com a ceftazidima.

O *Mycobacterium tuberculosis* possui uma beta-lactamase de classe A codificada no cromossomo (BlaC), que o avibactam consegue inibir in vitro. Isso oferece uma justificativa mecanística plausível, porém fraca.

Por outro lado, o avibactam não tem atividade antimicobacteriana isolada, a combinação ceftazidima-avibactam não é um esquema estabelecido contra tuberculose, e a penetração no trato urinário para uma indicação de tuberculose geniturinária não foi estabelecida. A previsão (pontuação 0,9911) é uma inferência do modelo, sem respaldo clínico ou pré-clínico nos dados disponíveis.

## Informações de Comercialização no Brasil

<!-- licenses:begin -->

| Registro | Produto | Situação |
|------|------|------|
| 121100443 | TORGENA | Ativo |
| 121100486 | RYAMBIC | Ativo |

<!-- licenses:end -->

## Conclusão e Próximos Passos

**Decisão: Hold**

**Justificativa:**
A previsão baseia-se exclusivamente no modelo, sem ensaios clínicos nem literatura que estudem diretamente a tuberculose do ureter (nível L5). O avibactam não tem atividade antimicobacteriana isolada e a justificativa mecanística é fraca.

**Para prosseguir, é necessário:**
- Estudos in vitro de atividade da combinação ceftazidima-avibactam contra *M. tuberculosis* e dados de penetração no trato urinário
- Dados de mecanismo de ação (MOA) detalhados
- Bula da ANVISA com advertências e contraindicações, para a triagem de segurança, e dados de interações medicamentosas

<!-- review:begin log -->

## Registro de verificação

Abaixo, o registro de verificação desta página. A frase que dizia não haver dados sobre o mecanismo de ação foi substituída por um trecho da bula oficial ou da base de dados citada (com tradução não oficial); as previsões do modelo, os níveis de evidência e as conclusões não foram reescritos.

| Data da verificação | Item | Ação | Fonte |
|------|------|------|------|
| 2026-12-22 | Frase “não há dados sobre o mecanismo de ação” substituída por trecho da base de dados ChEMBL | Frase sobre a falta de dados do mecanismo de ação substituída por um trecho com fonte | [ChEMBL CHEMBL2107817 (avibactam sodium): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL2107817) |
| 2026-12-22 | Frase “não há dados sobre o mecanismo de ação” substituída por trecho da base de dados ChEMBL | Frase sobre a falta de dados do mecanismo de ação substituída por um trecho com fonte | [ChEMBL CHEMBL2107817 (avibactam sodium): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL2107817) |

<!-- review:end log -->

## Aviso de isenção de responsabilidade

Este conteúdo é apenas para fins de pesquisa e não constitui aconselhamento médico.
É necessária validação clínica antes de qualquer aplicação clínica.

---


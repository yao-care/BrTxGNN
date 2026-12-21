---
layout: default
title: Amiodarone Hydrochloride
parent: Apenas Predição do Modelo (L5)
nav_order: 57
evidence_level: L5
indication_count: 9
drugbank_id: DB01118
monitor_inn: "Amiodarone"
predicted_indications: ["catecholaminergic polymorphic ventricular tachycardia", "incessant infant ventricular tachycardia", "obsolete bundle branch block", "rheumatoid arthritis", "brachydactyly-syndactyly syndrome", "heparin cofactor 2 deficiency", "trichotillomania", "colobomatous microphthalmia-rhizomelic dysplasia syndrome", "gout"]
last_modified_at: 2026-12-22
description: "Amiodarone Hydrochloride: nova indicação prevista, Catecholaminergic polymorphic ventricular tachycardia (nível de evidência L5). Indicação original: ANTIARRITMICOS"
---

# Amiodarone Hydrochloride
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

## Amiodarone Hydrochloride: Catecholaminergic polymorphic ventricular tachycardia
{: .text-alpha }

---

## Resumo

O Cloridrato de Amiodarona é um antiarrítmico da Classe III amplamente consolidado na prática clínica, reconhecido pelo tratamento de arritmias ventriculares e supraventriculares graves refratárias. Neste ciclo de execução, **o modelo TxGNN não gerou nenhuma previsão de nova indicação** para este fármaco, inviabilizando a análise de reposicionamento. A ausência do `drugbank_id` no Evidence Pack é o provável fator limitante, pois impede o mapeamento correto do fármaco no grafo de conhecimento.

---

## Visão Geral Rápida

| Item | Conteúdo |
|------|------|
| Indicação Original | ANTIARRITMICOS |
| Nova Indicação Prevista | Catecholaminergic polymorphic ventricular tachycardia |
| Pontuação de Previsão TxGNN | 0.9978 |
| Nível de Evidência | L5 (sem previsão de modelo disponível) |
| Situação no Mercado Brasileiro | Comercializado (registros ativos: 12 de 13) |
| Número de Registros | 13 (ativos: 12) |
| Decisão Recomendada | **Hold** |

---

## Por que Esta Previsão é Razoável?

Esta seção não se aplica ao presente ciclo, pois **nenhuma nova indicação foi prevista pelo modelo TxGNN**.

Como contexto, o Cloridrato de Amiodarona atua principalmente por bloqueio de canais de potássio (efeito Classe III), com bloqueio adicional de canais de sódio, cálcio e atividade betabloqueadora não competitiva. Esse perfil multicanal confere ampla atividade antiarrítmica, mas também é responsável por seu extenso perfil de efeitos adversos (toxicidade tireoidiana, pulmonar, hepática e ocular).

Sem esse vínculo, o modelo não consegue processar o candidato.

---

## Informações de Comercialização no Brasil

<!-- licenses:begin -->

| Registro | Produto | Situação |
|------|------|------|
| 100330001 | ANCORON | Ativo |
| 100330162 | ANCORON | Ativo |
| 101460069 | AMIOBAL | Ativo |
| 105730565 | MIODARON | Ativo |
| 110110024 | CLORIDRATO DE AMIODARONA | Ativo |
| 113430122 | CLORIDRATO DE AMIODARONA | Ativo |
| 123520189 | CLORIDRATO DE AMIODARONA | Ativo |
| 154230002 | AMIORON | Ativo |
| 154230277 | CLORIDRATO DE AMIODARONA | Ativo |
| 156510070 | CLORIDRATO DE AMIODARONA | Ativo |
| 183260294 | CLORIDRATO DE AMIODARONA | Ativo |
| 183260423 | ATLANSIL | Ativo |
| 100410206 | CLORIDRATO DE AMIODARONA | Cancelado |

<!-- licenses:end -->

## Considerações de Segurança

Consulte a bula para informações de segurança.

---

## Conclusão e Próximos Passos

**Decisão: Hold**

**Justificativa:**
Nenhuma previsão de reposicionamento foi gerada pelo TxGNN neste ciclo. A ausência de `drugbank_id`, de indicações originais cadastradas e de dados de MOA impede a execução do pipeline de análise de forma completa.

**Para prosseguir, é necessário:**
- **Mapear o DrugBank ID**: O ID canônico da amiodarona no DrugBank é `DB01118` — incluí-lo no Evidence Pack e re-executar o pipeline TxGNN
- **Recuperar MOA estruturado**: Consultar a API do DrugBank com `DB01118` para obter mecanismo de ação, categorias farmacológicas e alvos moleculares
- **Obter dados regulatórios brasileiros**: Verificar registros na ANVISA (o fármaco é amplamente comercializado no Brasil sob nomes como Ancoron® e Atlansil®, mas não constou na consulta TFDA)
- **Baixar e analisar a bula (PDF)**: Para recuperar advertências, contraindicações e interações medicamentosas relevantes, especialmente dado o perfil de toxicidade conhecido da amiodarona
- **Re-executar o pipeline completo** após sanadas as lacunas acima (DG001 e DG002 identificadas no `meta.data_gaps`)
## Aviso de isenção de responsabilidade

Este conteúdo é apenas para fins de pesquisa e não constitui aconselhamento médico.
É necessária validação clínica antes de qualquer aplicação clínica.

---


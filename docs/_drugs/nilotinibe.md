---
layout: default
title: Nilotinibe
parent: Apenas Predição do Modelo (L5)
nav_order: 658
evidence_level: L5
indication_count: 1
drugbank_id: DB04868
monitor_inn: "Nilotinib"
predicted_indications: ["dermatofibrosarcoma protuberans"]
last_modified_at: 2026-12-22
description: "Nilotinibe: nova indicação prevista, dermatofibrossarcoma protuberante (dermatofibrosarcoma protuberans) (nível de evidência L5). No Brasil, registros na ANVISA: 1 (ativos: 1)"
---

# Nilotinibe
{: .fs-9 }

Nível de evidência: **L5** | Indicações previstas: **1** 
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

## Nilotinibe: dermatofibrossarcoma protuberante (dermatofibrosarcoma protuberans)
{: .text-alpha }

## Resumo em Uma Frase

Nilotinibe é um medicamento comercializado no Brasil sob o nome Tasigna. O modelo TxGNN prevê que ele pode ser eficaz para **dermatofibrossarcoma protuberante (dermatofibrosarcoma protuberans)**. Até o momento, há **nenhum ensaio clínico** e **1 publicação** (uma revisão sobre inibidores de PDGFR) associados a esta direção.

## Visão Geral Rápida

| Item | Conteúdo |
|------|------|
| Indicação Original | Não consta nos dados locais |
| Nova Indicação Prevista | dermatofibrossarcoma protuberante (dermatofibrosarcoma protuberans) |
| Pontuação de Previsão TxGNN | 0.9931 |
| Nível de Evidência | L5 |
| Situação no Mercado Brasileiro | Comercializado (registros ativos: 1 de 1) |
| Número de Registros | 1 (ativos: 1) |
| Decisão Recomendada | Hold |

## Por que Esta Previsão é Razoável?

Segundo a seção “Mechanism of Action” da bula aprovada pela FDA dos EUA (Prescribing Information) para Nilotinibe (tradução não oficial): “O nilotinibe é um inibidor da quinase BCR::ABL1. O nilotinibe liga-se à conformação inativa do domínio quinase da proteína ABL e a estabiliza. In vitro, o nilotinibe inibiu a proliferação mediada por BCR::ABL1 de linhagens celulares leucêmicas murinas e de linhagens celulares humanas derivadas de pacientes com LMC Ph+.” Texto original em inglês: "Nilotinib is an inhibitor of the BCR::ABL1 kinase. Nilotinib binds to and stabilizes the inactive conformation of the kinase domain of ABL protein. In vitro, nilotinib inhibited BCR::ABL1 mediated proliferation of murine leukemic cell lines and human cell lines derived from patients with Ph+ CML." ([DailyMed: Tasigna (nilotinib) prescribing information, Novartis Pharmaceuticals Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=6093952a-5248-45cb-ad17-33716a411146), versão de 2026-12-03; acessado em 2026-12-21). Segundo conhecimento farmacológico geral, o nilotinibe é um inibidor de tirosina quinase com atividade contra BCR-ABL, KIT e PDGFR.

O dermatofibrossarcoma protuberante (DFSP) é caracterizado pela translocação COL1A1-PDGFB, que leva à ativação constitutiva da sinalização do PDGFRB. Assim, a inibição desse receptor oferece uma justificativa biologicamente plausível para a previsão. O imatinibe, inibidor relacionado de PDGFR, é o agente-alvo estabelecido nesse cenário; um eventual papel do nilotinibe seria, provavelmente, como alternativa após resistência ou intolerância ao imatinibe.

A pontuação elevada (0,9931) é coerente com esse raciocínio, mas é uma previsão computacional e não substitui evidência clínica. Essa argumentação vem de conhecimento geral de farmacologia, não dos dados compilados.

## Evidências da Literatura

| PMID | Ano | Tipo | Periódico | Principais Achados |
|------|-----|------|------|---------|
| [29408302](https://pubmed.ncbi.nlm.nih.gov/29408302/) | 2018 | Revisão | Pharmacological Research | Revisão do papel dos inibidores de pequenas moléculas do receptor do fator de crescimento derivado de plaquetas (PDGFR) no tratamento de doenças neoplásicas. É uma revisão geral da classe, e não um estudo específico de nilotinibe em DFSP. |

## Informações de Comercialização no Brasil

<!-- licenses:begin -->

| Registro | Produto | Empresa detentora | Situação |
|------|------|------|------|
| 100681060 | TASIGNA | NOVARTIS BIOCIENCIAS S.A | Ativo |

<!-- licenses:end -->

## Citotoxicidade

| Item | Conteúdo |
|------|------|
| Classificação de Citotoxicidade | Terapia alvo (inibidor de tirosina quinase) |
| Risco de Mielossupressão | Consulte as advertências e precauções na bula |
| Classificação de Emetogenicidade | Consulte as advertências e precauções na bula |
| Itens de Monitoramento | Consulte as advertências e precauções na bula |
| Proteção no Manuseio | Consulte as advertências e precauções na bula |

## Considerações de Segurança

Consulte a bula para informações de segurança.

## Conclusão e Próximos Passos

**Decisão: Hold**

**Justificativa:**
A previsão tem plausibilidade biológica, mas não há ensaios clínicos nem estudos que avaliem diretamente o nilotinibe no dermatofibrossarcoma protuberante; a única publicação disponível é uma revisão geral da classe. Os dados de segurança da bula também não foram obtidos.

**Para prosseguir, é necessário:**
- Obter e analisar a bula da ANVISA (advertências e contraindicações)
- Obter dados detalhados do mecanismo de ação (MOA)
- Levantar estudos clínicos ou de série de casos de nilotinibe em DFSP, especialmente após falha do imatinibe
- Comparar o nilotinibe com o imatinibe, o padrão atual, em eficácia e segurança

<!-- review:begin log -->

## Registro de verificação

Abaixo, o registro de verificação desta página. A frase que dizia não haver dados sobre o mecanismo de ação foi substituída por um trecho da bula oficial ou da base de dados citada (com tradução não oficial); as previsões do modelo, os níveis de evidência e as conclusões não foram reescritos.

| Data da verificação | Item | Ação | Fonte |
|------|------|------|------|
| 2026-12-21 | Frase “não há dados sobre o mecanismo de ação” substituída por trecho da bula dos EUA | Frase sobre a falta de dados do mecanismo de ação substituída por um trecho com fonte | [DailyMed: Tasigna (nilotinib) prescribing information, Novartis Pharmaceuticals Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=6093952a-5248-45cb-ad17-33716a411146) |

<!-- review:end log -->

## Aviso de isenção de responsabilidade

Este conteúdo é apenas para fins de pesquisa e não constitui aconselhamento médico.
É necessária validação clínica antes de qualquer aplicação clínica.

---


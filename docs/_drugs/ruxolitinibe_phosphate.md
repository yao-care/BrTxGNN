---
layout: default
title: Ruxolitinibe Phosphate
parent: Apenas Predição do Modelo (L5)
nav_order: 843
evidence_level: L5
indication_count: 10
drugbank_id: DB08877
monitor_inn: "Ruxolitinib"
predicted_indications: ["uterine corpus perivascular epithelioid cell tumor", "benign PEComa", "lymphangiomyoma", "lymphangioleiomyomatosis", "liposarcoma", "familial rhabdoid tumor", "lung PEComa", "ovarian myxoid liposarcoma", "hemophagocytic syndrome associated with an infection", "acquired hemophagocytic lymphohistiocytosis associated with malignant disease"]
last_modified_at: 2026-12-22
description: "Ruxolitinibe Phosphate: nova indicação prevista, Tumor de células epitelioides perivasculares do corpo uterino (uterine corpus perivascular epithelioid cell tumor) (nível de evidência L5)."
---

# Ruxolitinibe Phosphate
{: .fs-9 }

Nível de evidência: **L5** | Indicações previstas: **10** 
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

## Ruxolitinibe Phosphate: Tumor de células epitelioides perivasculares do corpo uterino (uterine corpus perivascular epithelioid cell tumor)
{: .text-alpha }

## Resumo em Uma Frase

Ruxolitinibe fosfato é um medicamento registrado no Brasil com a marca JAKAVI.
O modelo TxGNN prevê que ele pode ser eficaz para o **tumor de células epitelioides perivasculares do corpo uterino (uterine corpus perivascular epithelioid cell tumor)**, mas atualmente há **0 ensaios clínicos** e **0 publicações** apoiando esta direção. Trata-se de um sinal apenas do modelo.

## Visão Geral Rápida

| Item | Conteúdo |
|------|------|
| Indicação Original | ANTINEOPLASICO |
| Nova Indicação Prevista | Tumor de células epitelioides perivasculares do corpo uterino (uterine corpus perivascular epithelioid cell tumor) |
| Pontuação de Previsão TxGNN | 0.9973 |
| Nível de Evidência | L5 |
| Situação no Mercado Brasileiro | Comercializado (registros ativos: 1 de 1) |
| Número de Registros | 1 (ativos: 1) |
| Decisão Recomendada | Hold |

## Por que Esta Previsão é Razoável?

Segundo a seção “Mechanism of Action” da bula aprovada pela FDA dos EUA (Prescribing Information) para Ruxolitinibe Phosphate (tradução não oficial): “O ruxolitinibe, um inibidor de quinase, inibe as quinases associadas a Janus (JAKs) JAK1 e JAK2, que medeiam a sinalização de diversas citocinas e fatores de crescimento que são importantes para a hematopoiese e a função imunológica. A sinalização de JAK envolve o recrutamento de STATs (transdutores de sinal e ativadores da transcrição) para os receptores de citocinas, a ativação e a subsequente localização das STATs no núcleo, levando à modulação da expressão gênica.” Texto original em inglês: "Ruxolitinib, a kinase inhibitor, inhibits Janus Associated Kinases (JAKs), JAK1 and JAK2, which mediate the signaling of a number of cytokines and growth factors that are important for hematopoiesis and immune function. JAK signaling involves recruitment of STATs (signal transducers and activators of transcription) to cytokine receptors, activation, and subsequent localization of STATs to the nucleus leading to modulation of gene expression." ([DailyMed: Jakafi (ruxolitinib) prescribing information, Incyte Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=f1c82580-87ae-11e0-bc84-0002a5d5c51b), versão de 2026-07-20; acessado em 2026-12-21). Sabe-se que o ruxolitinibe é um inibidor das quinases JAK1 e JAK2, ou seja, atua na via JAK-STAT, mas esse dado não consta nas informações compiladas e deve ser confirmado em fonte oficial.

A biologia dos tumores de células epitelioides perivasculares (PEComa) é dirigida principalmente pela ativação da via mTOR (perda de TSC1/TSC2). Nos dados compilados, não há um vínculo estabelecido entre esse tumor e a inibição de JAK1/2.

A pontuação alta provavelmente reflete proximidade no modelo com outros termos da família PEComa, e não uma base biológica demonstrada. A previsão deve ser tratada como hipótese a ser testada, não como achado.

## Evidências de Ensaios Clínicos

Atualmente não há ensaios clínicos relacionados registrados.

## Evidências da Literatura

Atualmente não há literatura relacionada.

## Informações de Comercialização no Brasil

<!-- licenses:begin -->

| Registro | Produto | Situação |
|------|------|------|
| 100681121 | JAKAVI | Ativo |

<!-- licenses:end -->

## Citotoxicidade

| Item | Conteúdo |
|------|------|
| Classificação de Citotoxicidade | Terapia alvo (inibidor de quinase) |
| Risco de Mielossupressão | Consulte as advertências e precauções na bula |
| Classificação de Emetogenicidade | Consulte as advertências e precauções na bula |
| Itens de Monitoramento | Hemograma completo (CBC) com diferencial; consulte a bula para demais parâmetros |
| Proteção no Manuseio | Consulte as advertências e precauções na bula |

<!-- review:begin br-lf-20261225-ruxolitinibe_phosphate-1 -->

## Resumo dos fatos dos registros no Brasil

Esta tabela é gerada pelo programa a partir dos dados abertos de medicamentos da ANVISA usados neste relatório. Os dados de Ruxolitinibe Phosphate têm 1 registros: 1 vigentes e 0 cancelados. Os números da tabela contam apenas os registros vigentes, e o texto da coluna de itens é transcrito da ANVISA, sem tradução.

| Categoria | Item (como consta na ANVISA) | Registros vigentes |
|------|------|------|
| Classe terapêutica | ANTINEOPLASICO | 1 |

Fonte: dados abertos de medicamentos da ANVISA, conforme os dados usados neste relatório; contagem sobre os 1 registros vigentes. O programa recalcula esta tabela sempre que os dados de registro mudam. Consultado em 2026-12-25.

<!-- review:end br-lf-20261225-ruxolitinibe_phosphate-1 -->

## Considerações de Segurança

Consulte a bula para informações de segurança.

## Conclusão e Próximos Passos

**Decisão: Hold**

**Justificativa:**
A previsão principal baseia-se apenas na pontuação do modelo, sem ensaios clínicos nem publicações. A biologia conhecida do tumor é centrada em mTOR, sem vínculo documentado com a inibição de JAK.

**Para prosseguir, é necessário:**
- Dados de mecanismo de ação confirmados em fonte oficial
- Revisão da bula aprovada pela ANVISA (advertências e contraindicações)
- Estudos pré-clínicos que testem a hipótese de dependência de JAK-STAT neste tumor
- Revisão da literatura sobre PEComa e vias de sinalização, para verificar se existe justificativa biológica

<!-- review:begin log -->

## Registro de verificação

Abaixo está o registro de verificação desta página: afirmações conferidas com os dados oficiais de registro (dados abertos de medicamentos da ANVISA). As correções se limitam a fatos básicos; as previsões do modelo, os níveis de evidência e as conclusões não foram reescritos. A frase que dizia não haver dados sobre o mecanismo de ação foi substituída por um trecho da bula oficial ou da base de dados citada (com tradução não oficial).

| Data da verificação | Item | Ação | Fonte |
|------|------|------|------|
| 2026-12-21 | Frase “não há dados sobre o mecanismo de ação” substituída por trecho da bula dos EUA | Frase sobre a falta de dados do mecanismo de ação substituída por um trecho com fonte | [DailyMed: Jakafi (ruxolitinib) prescribing information, Incyte Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=f1c82580-87ae-11e0-bc84-0002a5d5c51b) |
| 2026-12-25 | Resumo dos fatos dos registros da ANVISA no Brasil (contagem sobre 1 registros vigentes) | Seção com fontes acrescentada | [ANVISA — dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |

<!-- review:end log -->

## Aviso de isenção de responsabilidade

Este conteúdo é apenas para fins de pesquisa e não constitui aconselhamento médico.
É necessária validação clínica antes de qualquer aplicação clínica.

---


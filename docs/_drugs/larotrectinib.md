---
layout: default
title: Larotrectinib
parent: Apenas Predição do Modelo (L5)
nav_order: 392
evidence_level: L5
indication_count: 2
last_modified_at: 2026-11-24
description: "Larotrectinib: nova indicação prevista, Neoplasia Endócrina Múltipla (Multiple Endocrine Neoplasia) (nível de evidência L5). Indicação original: Agentes antineoplásicos"
monitor_inn: "larotrectinib"
predicted_indications: ["multiple endocrine neoplasia", "HER2 positive breast carcinoma"]
---

# Larotrectinib
{: .fs-9 }

Nível de evidência: **L5** | Indicações previstas: **2** 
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

## Larotrectinibe: De antineoplásico (agente antineoplásico) para Neoplasia Endócrina Múltipla
{: .text-alpha }

## Resumo em Uma Frase

Larotrectinibe (VITRAKVI) é um agente antineoplásico, inibidor seletivo de TRK (NTRK1/2/3), registrado na ANVISA na classe de "agentes antineoplásicos".
O modelo TxGNN prevê que pode ser eficaz para **Neoplasia Endócrina Múltipla (Multiple Endocrine Neoplasia)**,
porém há apenas **1 ensaio clínico** (basket trial tumor-agnóstico, relevância indireta) e **2 publicações** (uma revisão e um estudo mecanístico) apoiando esta direção.

## Visão Geral Rápida

| Item | Conteúdo |
|------|------|
| Indicação Original | Agentes antineoplásicos |
| Nova Indicação Prevista | Neoplasia Endócrina Múltipla (Multiple Endocrine Neoplasia) |
| Pontuação de Previsão TxGNN | 0,9924 |
| Nível de Evidência | L5 |
| Situação no Mercado Brasileiro | Comercializado (registros ativos: 2 de 2) |
| Número de Registros | 2 (ativos: 2) |
| Decisão Recomendada | Hold |

## Por que Esta Previsão é Razoável?

Segundo a seção “Mechanism of Action” da bula aprovada pela FDA dos EUA (Prescribing Information) para Larotrectinib (tradução não oficial): “O larotrectinibe é um inibidor das quinases do receptor de tropomiosina (TRK), TRKA, TRKB e TRKC. Em um amplo painel de ensaios com enzimas purificadas, o larotrectinibe inibiu TRKA, TRKB e TRKC com valores de IC 50 entre 5-11 nM. Uma outra quinase, a TNK2, foi inibida em uma concentração aproximadamente 100 vezes maior.” Texto original em inglês: "Larotrectinib is an inhibitor of the tropomyosin receptor kinases (TRK), TRKA, TRKB, and TRKC. In a broad panel of purified enzyme assays, larotrectinib inhibited TRKA, TRKB, and TRKC with IC 50 values between 5-11 nM. One other kinase TNK2 was inhibited at approximately 100-fold higher concentration." ([DailyMed: Vitrakvi (larotrectinib) prescribing information, Bayer HealthCare Pharmaceuticals Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=0c8ca614-58b2-4aa4-83d3-0387a8f782fd), versão de 2026-05-22; acessado em 2026-11-19). Segundo informações conhecidas, o larotrectinibe é um inibidor altamente seletivo de TRK (NTRK1/2/3), usado em tumores com fusão de NTRK.

A Neoplasia Endócrina Múltipla tipo 2 (MEN2) é causada principalmente por mutações germinativas ativadoras do gene RET, e não por alterações em NTRK. Portanto, **não há sobreposição direta de alvo**. A ligação é indireta: a literatura aborda terapias com inibidores de quinase no câncer de tireoide avançado (incluindo o carcinoma medular de tireoide, tumor característico da MEN2), e tumores dependentes de RET podem apresentar resistência por vias paralelas de quinases.

Os inibidores seletivos de RET (selpercatinibe e pralsetinibe) são a opção direcionada estabelecida. O larotrectinibe seria relevante apenas em tumores raros com fusão de NTRK. A pontuação alta do TxGNN (0,9924) é uma previsão computacional do modelo de aprendizado profundo, que pode refletir semelhanças aprendidas entre doenças relacionadas, e não evidência biológica. Por si só, não demonstra benefício clínico.

## Evidências de Ensaios Clínicos

| Número do Ensaio | Fase | Status | Participantes | Principais Achados |
|---------|------|------|------|---------|
| [NCT02465060](https://clinicaltrials.gov/study/NCT02465060) | Phase 2 | Ativo, sem recrutamento | 6452 | NCI-MATCH: ensaio basket que direciona o tratamento conforme alterações moleculares do tumor, com braço para fusão de NTRK. Sinal tumor-agnóstico; sem evidência direta para esta indicação (relevância B). |

## Evidências da Literatura

| PMID | Ano | Tipo | Periódico | Principais Achados |
|------|-----|------|------|---------|
| [31322645](https://pubmed.ncbi.nlm.nih.gov/31322645/) | 2019 | Review | Endocrine Reviews | Terapia direcionada com inibidores de quinase no câncer de tireoide avançado, incluindo aprovações específicas por mutação. |
| [38438731](https://pubmed.ncbi.nlm.nih.gov/38438731/) | 2024 | Estudo pré-clínico/mecanístico | NPJ Precision Oncology | Mecanismos de resistência off-target à inibição seletiva de RET (selpercatinibe) em carcinoma medular de tireoide com mutação de RET. |

<!-- review:begin br-lt-20261225-larotrectinib-1 -->

## Ensaios clínicos registrados no Brasil

Esta tabela lista os ensaios clínicos intervencionais registrados no ClinicalTrials.gov que indicam Larotrectinib como intervenção estudada e que têm pelo menos um centro de pesquisa no Brasil. Ela não é a mesma coisa que a seção “Evidências de Ensaios Clínicos” desta página: aquela seção trata dos ensaios das indicações previstas pelo modelo, sem filtro de país, enquanto esta tabela responde se o medicamento tem ensaios registrados no Brasil. Os títulos dos ensaios e os nomes dos centros são transcritos do registro e não foram traduzidos. O registro de um ensaio não é evidência de que o medicamento funcione para aquela indicação e não altera o nível de evidência nem a recomendação desta página.

| Número de registro | Título do ensaio | Fase | Situação | Participantes | Centro de pesquisa no Brasil | Período |
|------|------|------|------|------|------|------|
| [NCT02576431](https://clinicaltrials.gov/study/NCT02576431) | A Study to Test the Effect of the Drug Larotrectinib in Adults and Children With NTRK-fusion Positive Solid Tumors | Phase 2 | Completed | 215 | Hosp. Araujo Jorge da Associação de Combate ao Câncer · Cenantron Centro Avançado de Tratamento Oncológico, Ltda. · Instituto Nacional do Câncer - INCA - HC II e mais 7 | 2015-09-30 – 2025-09-29 |

Fonte: ClinicalTrials.gov (filtro AREA[LocationCountry]Brazil AND AREA[StudyType]INTERVENTIONAL); 1 registro encontrado, 1 exibido, em ordem de fase e número de participantes. Consultado em 2026-12-25.

<!-- review:end br-lt-20261225-larotrectinib-1 -->

## Informações de Comercialização no Brasil

<!-- licenses:begin -->

| Registro | Produto | Empresa detentora | Situação |
|------|------|------|------|
| 170560116 | VITRAKVI | BAYER S.A. | Ativo |
| 170560117 | VITRAKVI | BAYER S.A. | Ativo |

<!-- licenses:end -->

## Citotoxicidade

| Item | Conteúdo |
|------|------|
| Classificação de Citotoxicidade | Terapia alvo (inibidor de quinase TRK) |
| Risco de Mielossupressão | Consulte as advertências e precauções na bula |
| Classificação de Emetogenicidade | Consulte as advertências e precauções na bula |
| Itens de Monitoramento | Consulte as advertências e precauções na bula |
| Proteção no Manuseio | Consulte as advertências e precauções na bula |

<!-- review:begin br-lf-20261225-larotrectinib-1 -->

## Resumo dos fatos dos registros no Brasil

Esta tabela é gerada pelo programa a partir dos dados abertos de medicamentos da ANVISA usados neste relatório. Os dados de Larotrectinib têm 2 registros: 2 vigente(s) e 0 cancelado(s). Os números da tabela contam apenas os registros vigentes, e o texto da coluna de itens é transcrito da ANVISA, sem tradução.

| Categoria | Item (como consta na ANVISA) | Registros vigentes |
|------|------|------|
| Classe terapêutica | AGENTES ANTINEOPLÁSICOS | 2 |
| Categoria regulatória | Novo | 2 |
| Composição | Monofármaco | 2 |
| Empresa detentora | 18459628000115 - BAYER S.A. | 2 |

Fonte: dados abertos de medicamentos da ANVISA, conforme os dados usados neste relatório; contagem sobre 2 registros vigentes. O programa recalcula esta tabela sempre que os dados de registro mudam. Consultado em 2026-12-25.

<!-- review:end br-lf-20261225-larotrectinib-1 -->

## Considerações de Segurança

- **Interações Medicamentosas**: foram identificadas 427 interações no total. Entre as principais listadas:
  - **Grave (Major)**: claritromicina.
  - **Moderada**: hidrocortisona, dexametasona, betametasona, triamcinolona, budesonida, pioglitazona, aprepitanto, omeprazol, cimetidina, saxagliptina, dolasetrona, dronabinol, eliglustate, naldemedina, naltrexona, cisaprida, clotrimazol.
  - **Leve (Minor)**: naloxegol.

Para advertências e contraindicações, consulte a bula.

## Conclusão e Próximos Passos

**Decisão: Hold**

**Justificativa:**
Não há alvo em comum entre o larotrectinibe (TRK) e o principal motor da MEN2 (RET), e as evidências são apenas indiretas (um ensaio basket tumor-agnóstico e literatura sobre outros inibidores).

<!-- review:begin br-lic-20261106-larotrectinib-1 -->

> **Correção de verificação (2026-11-06)**: Texto original: “Não há alvo em comum entre o larotrectinibe (TRK) e o principal motor da MEN2 (RET), e as evidências são apenas indiretas (um ensaio basket tumor-agnóstico e literatura sobre outros inibidores). Além disso, os registros do produto no Brasil estão cancelados e faltam dados de segurança da bula.” Removido: a afirmação de que os registros estariam cancelados, vencidos ou inválidos não correspondia aos dados de registro (dados abertos de medicamentos da ANVISA, em 2026-11-06). Os números atualizados de registros estão no resumo rápido e nas informações de comercialização. Fonte: [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv).

<!-- review:end br-lic-20261106-larotrectinib-1 -->

**Para prosseguir, é necessário:**
- Obter e analisar a bula na ANVISA (advertências e contraindicações), etapa que bloqueia a triagem de segurança
- Complementar os dados de mecanismo de ação (por exemplo, via DrugBank)
- Identificar evidências específicas de tumores relacionados à MEN com fusão de NTRK, ou dados pré-clínicos diretos
- Esclarecer a situação regulatória e a disponibilidade do produto no Brasil, dado o cancelamento dos registros

<!-- review:begin log -->

## Registro de verificação

Abaixo está o registro de verificação desta página: afirmações conferidas com os dados oficiais de registro (dados abertos de medicamentos da ANVISA). As correções se limitam a fatos básicos; as previsões do modelo, os níveis de evidência e as conclusões não foram reescritos. A frase que dizia não haver dados sobre o mecanismo de ação foi substituída por um trecho da bula oficial ou da base de dados citada (com tradução não oficial).

| Data da verificação | Item | Ação | Fonte |
|------|------|------|------|
| 2026-11-06 | Removido: “Além disso, os registros do produto no Brasil estão cancelados e faltam dados de segurança da bula” | Corrigido (revisado em 2026-11-24; versão anterior guardada no registro) | [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-11-19 | Frase “não há dados sobre o mecanismo de ação” substituída por trecho da bula dos EUA | Frase sobre a falta de dados do mecanismo de ação substituída por um trecho com fonte | [DailyMed: Vitrakvi (larotrectinib) prescribing information, Bayer HealthCare Pharmaceuticals Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=0c8ca614-58b2-4aa4-83d3-0387a8f782fd) |
| 2026-12-25 | Resumo dos fatos dos registros da ANVISA no Brasil (contagem sobre 2 registros vigentes) | Seção com fontes acrescentada | [ANVISA — dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-12-25 | Ensaios registrados no Brasil: 1 (selecionados no ClinicalTrials.gov pelo país do centro de pesquisa) | Seção com fontes acrescentada | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Aviso de isenção de responsabilidade

Este conteúdo é apenas para fins de pesquisa e não constitui aconselhamento médico.
É necessária validação clínica antes de qualquer aplicação clínica.

---


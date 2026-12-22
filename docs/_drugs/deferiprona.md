---
layout: default
title: Deferiprona
parent: Apenas Predição do Modelo (L5)
nav_order: 291
evidence_level: L5
indication_count: 8
drugbank_id: DB08826
monitor_inn: "Deferiprone"
predicted_indications: ["hepatic porphyria", "hepatopulmonary syndrome", "early-onset familial noncirrhotic portal hypertension", "idiopathic copper-associated cirrhosis", "hepatoportal sclerosis", "primitive portal vein thrombosis", "pyruvate kinase deficiency of red cells", "pyropoikilocytosis, hereditary"]
last_modified_at: 2026-12-22
description: "Deferiprona: nova indicação prevista, porfiria hepática (hepatic porphyria) (nível de evidência L5). No Brasil, registros na ANVISA: 2 (ativos: 2)"
---

# Deferiprona
{: .fs-9 }

Nível de evidência: **L5** | Indicações previstas: **8** 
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

## Deferiprona: porfiria hepática (hepatic porphyria)
{: .text-alpha }

## Resumo em Uma Frase

Deferiprona é um quelante oral de ferro, comercializado no Brasil com os nomes Ferriprox e Ferriprox BD.
O modelo TxGNN prevê que pode ser eficaz para **porfiria hepática (hepatic porphyria)**,
mas atualmente há **0 ensaios clínicos** e apenas **2 publicações pré-clínicas** relacionadas a esta direção.

## Visão Geral Rápida

| Item | Conteúdo |
|------|------|
| Indicação Original | Não consta nos dados locais |
| Nova Indicação Prevista | porfiria hepática (hepatic porphyria) |
| Pontuação de Previsão TxGNN | 0.9920 |
| Nível de Evidência | L5 |
| Situação no Mercado Brasileiro | Comercializado (registros ativos: 2 de 2) |
| Número de Registros | 2 (ativos: 2) |
| Decisão Recomendada | Hold |

## Por que Esta Previsão é Razoável?

Segundo a seção “Mechanism of Action” da bula aprovada pela FDA dos EUA (Prescribing Information) para Deferiprona (tradução não oficial): “A deferiprona é um agente quelante com afinidade por íons férricos (ferro III). A deferiprona liga-se a íons férricos para formar complexos neutros 3:1 (deferiprona:ferro) que são estáveis em pH fisiológico.” Texto original em inglês: "Deferiprone is a chelating agent with an affinity for ferric ions (iron III). Deferiprone binds with ferric ions to form neutral 3:1 (deferiprone:iron) complexes that are stable at physiological pH." ([DailyMed: Ferriprox (deferiprone) prescribing information, Chiesi USA, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=946718ff-df43-1baa-74d1-e5bcfbe8ad86), versão de 2026-01-28; acessado em 2026-12-21). Sabe-se, porém, que a deferiprona é um quelante oral de ferro. Nas porfirias, a sobrecarga de ferro e o estresse oxidativo catalisado pelo ferro podem agravar a doença.

Em um modelo murino de uroporfiria do tipo porfiria cutânea tardia, a depleção de ferro reduziu o acúmulo de uroporfirina. Em um estudo sobre porfiria eritropoética congênita, a quelação de ferro melhorou a anemia hemolítica e a fotossensibilidade. Por isso, a lógica mecanística é plausível.

No entanto, as evidências são pré-clínicas e vêm em boa parte de outro subtipo de porfiria (a forma eritropoética congênita, não hepática). Para a porfiria hepática, portanto, a evidência é indireta. Nenhum estudo em humanos está registrado.

## Evidências da Literatura

| PMID | Ano | Tipo | Periódico | Principais Achados |
|------|-----|------|------|---------|
| [17854053](https://pubmed.ncbi.nlm.nih.gov/17854053/) | 2007 | Pré-clínico (modelo murino) | Hepatology | Em camundongos Hfe-/- com uroporfiria do tipo porfiria cutânea tardia, comparou-se a quelação de ferro com deferiprona e dietas deficientes em ferro para reduzir o acúmulo hepático de uroporfirina |
| [32678895](https://pubmed.ncbi.nlm.nih.gov/32678895/) | 2020 | Pré-clínico (modelo animal) | Blood | A quelação de ferro corrigiu a anemia hemolítica e a fotossensibilidade na porfiria eritropoética congênita (forma não hepática) |

## Informações de Comercialização no Brasil

<!-- licenses:begin -->

| Registro | Produto | Empresa detentora | Situação |
|------|------|------|------|
| 100580101 | FERRIPROX | CHIESI FARMACÊUTICA LTDA | Ativo |
| 100580125 | FERRIPROX BD | CHIESI FARMACÊUTICA LTDA | Ativo |

<!-- licenses:end -->

## Considerações de Segurança

Consulte a bula para informações de segurança.

## Conclusão e Próximos Passos

**Decisão: Hold**

**Justificativa:**
- A previsão baseia-se em um modelo computacional e em dois estudos pré-clínicos, nenhum dos quais estuda diretamente a porfiria hepática como a doença prevista em humanos. Não há ensaios clínicos registrados, e o nível de evidência permanece L5.

**Para prosseguir, é necessário:**
- Obter da bula da ANVISA as advertências e contraindicações (lacuna que impede a triagem de segurança)
- Obter dados do mecanismo de ação a partir de fontes como o DrugBank
- Gerar evidência pré-clínica ou clínica específica em porfiria hepática (por exemplo, porfiria cutânea tardia com sobrecarga de ferro)
- Avaliar o perfil de segurança hematológico, em especial o risco de neutropenia, antes de qualquer estudo em humanos

<!-- review:begin log -->

## Registro de verificação

Abaixo, o registro de verificação desta página. A frase que dizia não haver dados sobre o mecanismo de ação foi substituída por um trecho da bula oficial ou da base de dados citada (com tradução não oficial); as previsões do modelo, os níveis de evidência e as conclusões não foram reescritos.

| Data da verificação | Item | Ação | Fonte |
|------|------|------|------|
| 2026-12-21 | Frase “não há dados sobre o mecanismo de ação” substituída por trecho da bula dos EUA | Frase sobre a falta de dados do mecanismo de ação substituída por um trecho com fonte | [DailyMed: Ferriprox (deferiprone) prescribing information, Chiesi USA, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=946718ff-df43-1baa-74d1-e5bcfbe8ad86) |

<!-- review:end log -->

## Aviso de isenção de responsabilidade

Este conteúdo é apenas para fins de pesquisa e não constitui aconselhamento médico.
É necessária validação clínica antes de qualquer aplicação clínica.

---


---
layout: default
title: Fenofibrato
parent: Apenas Predição do Modelo (L5)
nav_order: 396
evidence_level: L5
indication_count: 1
drugbank_id: DB01039
monitor_inn: "Fenofibrate"
predicted_indications: ["cholesterol-ester transfer protein deficiency"]
last_modified_at: 2026-12-22
description: "Fenofibrato: nova indicação prevista, Deficiência da proteína de transferência de ésteres de colesterol (cholesterol-ester transfer protein deficiency) (nível de evidência L5)."
---

# Fenofibrato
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

## Fenofibrato: Deficiência da proteína de transferência de ésteres de colesterol (cholesterol-ester transfer protein deficiency)
{: .text-alpha }

## Resumo em Uma Frase

Fenofibrato é um medicamento da classe dos fibratos, agonista do receptor PPARα, comercializado no Brasil.
O modelo TxGNN prevê que pode ser útil para a **deficiência da proteína de transferência de ésteres de colesterol (cholesterol-ester transfer protein deficiency)**.
Atualmente há **0 ensaios clínicos** e **3 publicações** (todas pré-clínicas ou mecanísticas) ligadas a esta direção, nenhuma delas estudando diretamente a doença prevista.

## Visão Geral Rápida

| Item | Conteúdo |
|------|------|
| Indicação Original | Não consta nos dados locais |
| Nova Indicação Prevista | Deficiência da proteína de transferência de ésteres de colesterol (cholesterol-ester transfer protein deficiency) |
| Pontuação de Previsão TxGNN | 0.9961 |
| Nível de Evidência | L5 |
| Situação no Mercado Brasileiro | Comercializado (registros ativos: 17 de 27) |
| Número de Registros | 27 (ativos: 17) |
| Decisão Recomendada | Hold |

## Por que Esta Previsão é Razoável?

Segundo a seção “Mechanism of Action” da bula aprovada pela FDA dos EUA (Prescribing Information) para Fenofibrato (tradução não oficial): “A porção ativa de LIPOFEN é o ácido fenofíbrico. Os efeitos farmacológicos do ácido fenofíbrico em animais e em humanos foram estudados por meio da administração oral de fenofibrato. Os efeitos modificadores de lipídios do ácido fenofíbrico observados na prática clínica foram explicados in vivo em camundongos transgênicos e in vitro em culturas de hepatócitos humanos pela ativação do receptor PPAR alfa.” Texto original em inglês: "The active moiety of LIPOFEN is fenofibric acid. The pharmacological effects of fenofibric acid in both animals and humans have been studied through oral administration of fenofibrate. The lipid-modifying effects of fenofibric acid seen in clinical practice have been explained in vivo in transgenic mice and in vitro in human hepatocyte cultures by the activation of PPAR alpha receptor." ([DailyMed: Lipofen (fenofibrate) prescribing information, ANI Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=78b789b9-854f-46b9-97f3-a48759a6ff89), versão de 2026-11-03; acessado em 2026-12-21). Sabe-se, porém, que o fenofibrato é um agonista de PPARα, que reduz triglicérides e modula o metabolismo de HDL, por exemplo por meio da regulação de APOA1/APOA2 e da indução da proteína de transferência de fosfolipídios (estudo em camundongos, PMID 11342537).

A deficiência de CETP é uma condição genética caracterizada por HDL-colesterol muito elevado. A ligação com o fenofibrato é indireta: tanto o agonismo de PPARα quanto a inibição de CETP alteram os perfis de HDL e LDL, e um estudo em camundongos transgênicos (PMID 20332533) avaliou a combinação dos dois mecanismos. Esses trabalhos, porém, não estudam a deficiência de CETP em si.

É preciso cautela: como a deficiência de CETP já cursa com HDL elevado, não está claro que o fenofibrato traga benefício terapêutico. A pontuação alta do modelo é apenas uma previsão computacional e pode refletir a proximidade na rede do metabolismo lipídico, e não uma justificativa real de tratamento. Também não há evidência de necessidade clínica não atendida, já que a condição é sobretudo um fenótipo lipídico.

## Evidências de Ensaios Clínicos

Atualmente não há ensaios clínicos relacionados registrados.

## Evidências da Literatura

| PMID | Ano | Tipo | Periódico | Principais Achados |
|------|-----|------|------|---------|
| [30271349](https://pubmed.ncbi.nlm.nih.gov/30271349/) | 2018 | Pré-clínico/mecanístico | Frontiers in Physiology | Investigou a correlação entre HDL-C, função do HDL, excreção fecal de colesterol e efluxo de colesterol; sugere que a funcionalidade do HDL, e não apenas seu nível, é importante na atenuação da aterosclerose |
| [20332533](https://pubmed.ncbi.nlm.nih.gov/20332533/) | 2010 | Pré-clínico (camundongos) | J Cardiovasc Pharmacol Ther | Em camundongos transgênicos para ApoB100/CETP humanas, a inibição seletiva de CETP e o agonismo de PPARα (fenofibrato) aumentaram o HDL-C e reduziram o LDL-C |
| [11342537](https://pubmed.ncbi.nlm.nih.gov/11342537/) | 2001 | Pré-clínico (camundongos) | J Biol Chem | A indução do gene da proteína de transferência de fosfolipídios explica o aumento de tamanho do HDL em camundongos tratados com fenofibrato |

<!-- review:begin br-lt-20261225-fenofibrato-1 -->

## Ensaios clínicos registrados no Brasil

Esta tabela lista os ensaios clínicos intervencionais registrados no ClinicalTrials.gov que indicam Fenofibrato como intervenção estudada e que têm pelo menos um centro de pesquisa no Brasil. Ela não é a mesma coisa que a seção “Evidências de Ensaios Clínicos” desta página: aquela seção trata dos ensaios das indicações previstas pelo modelo, sem filtro de país, enquanto esta tabela responde se o medicamento tem ensaios registrados no Brasil. Os títulos dos ensaios e os nomes dos centros são transcritos do registro e não foram traduzidos. O registro de um ensaio não é evidência de que o medicamento funcione para aquela indicação e não altera o nível de evidência nem a recomendação desta página.

| Número de registro | Título do ensaio | Fase | Situação | Participantes | Centro de pesquisa no Brasil | Período |
|------|------|------|------|------|------|------|
| [NCT02642159](https://clinicaltrials.gov/study/NCT02642159) | Efficacy and Safety of Alirocumab Versus Usual Care on Top of Maximally Tolerated Statin Therapy in Patients With Type 2 Diabetes and Mixed Dyslipidem… | Phase 4 | Completed | 413 | Investigational Site Number 076103 · Investigational Site Number 076104 · Investigational Site Number 076105 e mais 3 | 2016-03-15 – 2017-05-15 |
| [NCT00261352](https://clinicaltrials.gov/study/NCT00261352) | GALLANT 14 Tesaglitazar vs. Metformin and Fenofibrate | Phase 3 | Terminated | 1000 | Research Site | 2005-03 – 2006-12 |
| [NCT03510884](https://clinicaltrials.gov/study/NCT03510884) | An Efficacy and Safety Study of Alirocumab in Children and Adolescents With Heterozygous Familial Hypercholesterolemia | Phase 3 | Completed | 153 | Investigational Site Number :0760004 · Investigational Site Number :0760001 | 2018-05-31 – 2022-08-05 |
| [NCT03510715](https://clinicaltrials.gov/study/NCT03510715) | An Efficacy and Safety Study of Alirocumab in Children and Adolescents With Homozygous Familial Hypercholesterolemia | Phase 3 | Completed | 18 | Investigational Site Number 0760001 | 2018-08-31 – 2020-02-17 |

Fonte: ClinicalTrials.gov (filtro AREA[LocationCountry]Brazil AND AREA[StudyType]INTERVENTIONAL); 4 registros encontrados, 4 exibidos, em ordem de fase e número de participantes. Consultado em 2026-12-25.

<!-- review:end br-lt-20261225-fenofibrato-1 -->

## Informações de Comercialização no Brasil

<!-- licenses:begin -->

| Registro | Produto | Empresa detentora | Situação |
|------|------|------|------|
| 102350942 | FENOFIBRATO | EMS S/A | Ativo |
| 104810161 | FENOFIBRATO | 1FARMA INDUSTRIA FARMACEUTICA LTDA | Ativo |
| 105250107 | RIDUZI | TORRENT DO BRASIL LTDA | Ativo |
| 105250112 | FENOFIBRATO | TORRENT DO BRASIL LTDA | Ativo |
| 105530358 | LIPIDIL | ABBOTT LABORATÓRIOS DO BRASIL LTDA | Ativo |
| 105530393 | LANPEXIO | ABBOTT LABORATÓRIOS DO BRASIL LTDA | Ativo |
| 105830637 | FENOFIBRATO MICRONIZADO | GERMED FARMACEUTICA LTDA | Ativo |
| 110390173 | FENOFIBRATO | FUNDAÇÃO PARA O REMÉDIO POPULAR - FURP | Ativo |
| 123520296 | FENOFIBRATO | RANBAXY FARMACÊUTICA LTDA | Ativo |
| 135690528 | FENOFIBRATO MICRONIZADO | EMS SIGMA PHARMA LTDA | Ativo |
| 143810262 | FENOFIBRATO | CIMED INDUSTRIA S.A | Ativo |
| 143810268 | SOLOMIA | CIMED INDUSTRIA S.A | Ativo |
| 146820118 | FENOFIBRATO | SUN FARMACÊUTICA DO BRASIL LTDA | Ativo |
| 155840581 | FENOFIBRATO | BRAINFARMA INDÚSTRIA QUÍMICA E FARMACÊUTICA S.A | Ativo |
| 167730086 | FENOFIBRATO MICRONIZADO | LEGRAND PHARMA INDÚSTRIA FARMACÊUTICA LTDA | Ativo |
| 167730337 | FENOBRATY | LEGRAND PHARMA INDÚSTRIA FARMACÊUTICA LTDA | Ativo |
| 178170883 | LIPANON | COSMED INDUSTRIA DE COSMETICOS E MEDICAMENTOS S.A. | Ativo |
| 100580102 | LIPIDIL | CHIESI FARMACÊUTICA LTDA | Cancelado |
| 100580113 | LIPIDIL | CHIESI FARMACÊUTICA LTDA | Cancelado |
| 102351009 | HIPOFITHY | EMS S/A | Cancelado |
| 105530365 | FENOFIBRATO | ABBOTT LABORATÓRIOS DO BRASIL LTDA | Cancelado |
| 105530377 | LANPEXIO | ABBOTT LABORATÓRIOS DO BRASIL LTDA | Cancelado |
| 105830670 | REDUCOFEN | GERMED FARMACEUTICA LTDA | Cancelado |
| 118190395 | REDUCOFEN | MULTILAB INDUSTRIA E COMERCIO DE PRODUTOS FARMACEU | Cancelado |
| 126750137 | REDUCOFEN | NOVA QUIMICA FARMACÊUTICA S/A | Cancelado |
| 135690554 | LIPOBRATO | EMS SIGMA PHARMA LTDA | Cancelado |
| 146680047 | FENOFIBRATO | APOTEX DO BRASIL LTDA | Cancelado |

<!-- licenses:end -->

Exibidos 5 dos 27 registros (17 válidos e 10 cancelados).

## Citotoxicidade

Esta seção não se aplica, pois o fenofibrato não é um antineoplásico.

<!-- review:begin br-lf-20261225-fenofibrato-1 -->

## Resumo dos fatos dos registros no Brasil

Esta tabela é gerada pelo programa a partir dos dados abertos de medicamentos da ANVISA usados neste relatório. Os dados de Fenofibrato têm 27 registros: 17 vigente(s) e 10 cancelado(s). Os números da tabela contam apenas os registros vigentes, e o texto da coluna de itens é transcrito da ANVISA, sem tradução.

| Categoria | Item (como consta na ANVISA) | Registros vigentes |
|------|------|------|
| Classe terapêutica | ANTILIPEMICOS | 17 |
| Categoria regulatória | Genérico | 11 |
| Categoria regulatória | Similar | 5 |
| Categoria regulatória | Novo | 1 |
| Composição | Monofármaco | 17 |
| Empresa detentora | 33078528000132 - TORRENT DO BRASIL LTDA | 2 |
| Empresa detentora | 56998701000116 - ABBOTT LABORATÓRIOS DO BRASIL LTDA | 2 |
| Empresa detentora | 02814497000107 - CIMED INDUSTRIA S.A | 2 |
| Empresa detentora | 05044984000126 - LEGRAND PHARMA INDÚSTRIA FARMACÊUTICA LTDA | 2 |
| Empresa detentora | 57507378000365 - EMS S/A | 1 |
| Empresa detentora | mais 8 itens | 8 |

Fonte: dados abertos de medicamentos da ANVISA, conforme os dados usados neste relatório; contagem sobre 17 registros vigentes. O programa recalcula esta tabela sempre que os dados de registro mudam. Consultado em 2026-12-25.

<!-- review:end br-lf-20261225-fenofibrato-1 -->

## Considerações de Segurança

Consulte a bula para informações de segurança.

## Conclusão e Próximos Passos

**Decisão: Hold**

**Justificativa:**
- Não há ensaios clínicos nem estudos que avaliem diretamente a deficiência de CETP; as três publicações são pré-clínicas e mecanísticas, de modo que o nível de evidência é L5. A pontuação alta do modelo (0,9961) não basta, e a plausibilidade biológica e a necessidade clínica são incertas.

**Para prosseguir, é necessário:**
- Dados detalhados do mecanismo de ação e análise da relação mecanística com a deficiência de CETP
- Estudos que avaliem diretamente o fenofibrato em pessoas com deficiência de CETP
- Demonstração de necessidade clínica real e de benefício terapêutico em uma condição já marcada por HDL elevado
- Advertências e contraindicações extraídas das bulas da ANVISA para a triagem de segurança

<!-- review:begin log -->

## Registro de verificação

Abaixo está o registro de verificação desta página: afirmações conferidas com os dados oficiais de registro (dados abertos de medicamentos da ANVISA). As correções se limitam a fatos básicos; as previsões do modelo, os níveis de evidência e as conclusões não foram reescritos. A frase que dizia não haver dados sobre o mecanismo de ação foi substituída por um trecho da bula oficial ou da base de dados citada (com tradução não oficial).

| Data da verificação | Item | Ação | Fonte |
|------|------|------|------|
| 2026-12-21 | Frase “não há dados sobre o mecanismo de ação” substituída por trecho da bula dos EUA | Frase sobre a falta de dados do mecanismo de ação substituída por um trecho com fonte | [DailyMed: Lipofen (fenofibrate) prescribing information, ANI Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=78b789b9-854f-46b9-97f3-a48759a6ff89) |
| 2026-12-25 | Resumo dos fatos dos registros da ANVISA no Brasil (contagem sobre 17 registros vigentes) | Seção com fontes acrescentada | [ANVISA — dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-12-25 | Ensaios registrados no Brasil: 4 (selecionados no ClinicalTrials.gov pelo país do centro de pesquisa) | Seção com fontes acrescentada | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Aviso de isenção de responsabilidade

Este conteúdo é apenas para fins de pesquisa e não constitui aconselhamento médico.
É necessária validação clínica antes de qualquer aplicação clínica.

---


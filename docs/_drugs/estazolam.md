---
layout: default
title: Estazolam
parent: Apenas Predição do Modelo (L5)
nav_order: 299
evidence_level: L5
indication_count: 9
monitor_inn: "Estazolam"
predicted_indications: ["visual epilepsy", "alcohol withdrawal delirium", "restless legs syndrome", "myofascial pain syndrome", "audiogenic seizures", "startle epilepsy", "thinking seizures", "micturation-induced seizures", "eating seizures"]
last_modified_at: 2026-11-24
description: "Estazolam: nova indicação prevista, Epilepsia visual (nível de evidência L5). Indicação original: Não informada nos registros compilados"
---

# Estazolam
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

## Estazolam: De indicação não especificada em registro para epilepsia visual
{: .text-alpha }

## Resumo em Uma Frase

Estazolam é um benzodiazepínico de ação hipnótica. Os registros da ANVISA compilados para este relatório não trazem o texto da indicação aprovada.
O modelo TxGNN prevê que pode ser eficaz para **epilepsia visual (visual epilepsy)**, mas atualmente há **0 ensaios clínicos** e **nenhuma publicação que estude diretamente essa doença**. Os 6 artigos encontrados são estudos em animais ou de química medicinal sobre benzodiazepínicos.

## Visão Geral Rápida

| Item | Conteúdo |
|------|------|
| Indicação Original | Não informada nos registros compilados |
| Nova Indicação Prevista | Epilepsia visual |
| Pontuação de Previsão TxGNN | 0,9947 |
| Nível de Evidência | L5 |
| Situação no Mercado Brasileiro | Comercializado (registros ativos: 1 de 7) |
| Número de Registros | 7 (ativos: 1) |
| Decisão Recomendada | Hold |

## Por que Esta Previsão é Razoável?

Segundo o ChEMBL (EMBL-EBI), o mecanismo de ação registrado para Estazolam é (tradução não oficial): “Receptor GABA-A; modulador alostérico positivo de canal aniônico”. Texto original em inglês: "GABA-A receptor; anion channel positive allosteric modulator" ([ChEMBL CHEMBL285674 (estazolam): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL285674), CC BY-SA 3.0; acessado em 2026-11-19). Segundo informações conhecidas, o estazolam é um benzodiazepínico que atua como modulador alostérico positivo do receptor GABA-A. Isso lhe confere um efeito anticonvulsivante plausível, em nível de classe.

A literatura recuperada consiste em estudos em animais (eletrochoque máximo e ECoG em ratos, testes de benzodiazepínicos relacionados como o brotizolam) e em artigos de química medicinal sobre ligantes do receptor de benzodiazepínicos. Nenhum desses trabalhos examina epilepsia fotossensível ou visual em humanos.

A pontuação alta do TxGNN provavelmente reflete o mecanismo GABAérgico do fármaco e sua semelhança com outros antiepilépticos, e não dados específicos da doença. Como nenhum estudo cobre diretamente a epilepsia visual, o nível de evidência é L5.

## Evidências de Ensaios Clínicos

Atualmente não há ensaios clínicos relacionados registrados.

## Evidências da Literatura

Os artigos abaixo são indiretos: nenhum estuda a epilepsia visual em si.

| PMID | Ano | Tipo | Periódico | Principais Achados |
|------|-----|------|------|---------|
| [9112681](https://pubmed.ncbi.nlm.nih.gov/9112681/) | 1996 | Estudo animal | Polish Journal of Pharmacology | Naloxona e naltrexona reduziram o efeito anticonvulsivante do estazolam e do diazepam no choque elétrico em camundongos |
| [6134422](https://pubmed.ncbi.nlm.nih.gov/6134422/) | 1983 | Estudo animal | Activitas Nervosa Superior | Efeitos do estazolam no padrão de ECoG e no eletrochoque máximo em ratos (sem resumo disponível) |
| [2872899](https://pubmed.ncbi.nlm.nih.gov/2872899/) | 1986 | Estudo animal (brotizolam) | Arzneimittel-Forschung | Outro benzodiazepínico, o brotizolam, preveniu convulsões audiogênicas e por eletrochoque |
| [12538007](https://pubmed.ncbi.nlm.nih.gov/12538007/) | 2003 | Química medicinal | Bioorg Med Chem | Derivados triazólicos desenhados com base no estazolam como agonistas do receptor de benzodiazepínicos |
| [15876530](https://pubmed.ncbi.nlm.nih.gov/15876530/) | 2005 | Química medicinal | Bioorg Med Chem Lett | Derivados oxadiazólicos desenhados com base no estazolam, testados contra convulsões |
| [35587996](https://pubmed.ncbi.nlm.nih.gov/35587996/) | 2022 | Estudo animal (extrato vegetal) | Pharmaceutical Biology | Extrato de Moringa potencializou o sono induzido por pentobarbital via mecanismo GABAérgico; não é específico do estazolam |

## Informações de Comercialização no Brasil

Os registros abaixo não trazem texto de indicação aprovada nem forma farmacêutica. Vários nomes comerciais indicam produtos à base de diazepam, o que deve ser verificado na fonte regulatória.

<!-- licenses:begin -->

| Registro | Produto | Empresa detentora | Situação |
|------|------|------|------|
| 105530045 | NOCTAL | ABBOTT LABORATÓRIOS DO BRASIL LTDA | Ativo |
| 101860029 | DIAZEPAM COMPOSTO INJETÁVEL | SANTISA LABORATÓRIO FARMACÊUTICO S/A | Cancelado |
| 103080010 | DIAZEPAN | PETROLABOR IND FTCA LTDA | Cancelado |
| 104920087 | MENOSTRESS | BIOLAB FARMA GENERICOS LTDA | Cancelado |
| 110390007 | FURP-DIAZEPAM | FUNDAÇÃO PARA O REMÉDIO POPULAR - FURP | Cancelado |
| 112060008 | NUPLAM-DIAZEPAM | UNIVERSIDADE FEDERAL DO RIO GRANDE DO NORTE | Cancelado |
| 113430086 | DIAZEPAMIL | HIPOLABOR FARMACEUTICA LTDA | Cancelado |

<!-- licenses:end -->

<!-- review:begin br-lic-20261124b-estazolam-1 -->

> **Correção de verificação (2026-11-24)**: Texto original: “Há ainda 2 registros cancelados (Diazepamil e Diazepam Composto Injetável), totalizando 7.” Removido: a frase descrevia quantos registros a tabela antiga mostrava; a tabela de registros desta seção agora é gerada por programa a partir dos dados abertos de medicamentos da ANVISA (os ativos primeiro), e os números atualizados estão no resumo rápido. Fonte: [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv).

<!-- review:end br-lic-20261124b-estazolam-1 -->

<!-- review:begin br-lf-20261225-estazolam-1 -->

## Resumo dos fatos dos registros no Brasil

Esta tabela é gerada pelo programa a partir dos dados abertos de medicamentos da ANVISA usados neste relatório. Os dados de Estazolam têm 7 registros: 1 vigentes e 6 cancelados. Os números da tabela contam apenas os registros vigentes, e o texto da coluna de itens é transcrito da ANVISA, sem tradução.

| Categoria | Item (como consta na ANVISA) | Registros vigentes |
|------|------|------|
| Classe terapêutica | ANSIOLITICOS SIMPLES | 1 |
| Categoria regulatória | Novo | 1 |
| Composição | Monofármaco | 1 |
| Empresa detentora | 56998701000116 - ABBOTT LABORATÓRIOS DO BRASIL LTDA | 1 |

Fonte: dados abertos de medicamentos da ANVISA, conforme os dados usados neste relatório; contagem sobre os 1 registros vigentes. O programa recalcula esta tabela sempre que os dados de registro mudam. Consultado em 2026-12-25.

<!-- review:end br-lf-20261225-estazolam-1 -->

## Considerações de Segurança

- **Relações de contraindicação registradas no grafo de conhecimento** (não são texto de bula): transtorno de ansiedade, transtorno neurótico, transtorno distímico, doença renal, doença hepática, doença da vesícula biliar, transtornos psicóticos e esquizoafetivos, transtorno mental, apneia obstrutiva do sono e síndromes de apneia, síndrome de hipoventilação central congênita, miastenia gravis, doenças da junção neuromuscular, transtornos relacionados a substâncias e dependência/abuso de substâncias.
- **Interações medicamentosas** (100 registradas; principais):
  - **Maior gravidade:** morfina e morfina lipossomal (risco de depressão do sistema nervoso central e respiratória).
  - **Gravidade moderada:** bupropiona, aprepitanto, omeprazol, cimetidina, claritromicina, dronabinol, nabilona, metoclopramida, teduglutida, ópio e sibutramina.
  - **Gravidade menor:** antiácidos como óxido, hidróxido e carbonato de magnésio, hidróxido de alumínio, carbonato de cálcio e magaldrato.

As advertências e contraindicações da bula da ANVISA não estavam disponíveis; consulte a bula para informações de segurança completas.

## Conclusão e Próximos Passos

**Decisão: Hold**

**Justificativa:**
A previsão se apoia apenas no mecanismo de classe dos benzodiazepínicos e em estudos pré-clínicos indiretos, sem nenhum ensaio ou estudo que trate da epilepsia visual. Faltam também os dados de bula, o que impede a triagem de segurança.

**Para prosseguir, é necessário:**
- Obter e analisar as bulas na ANVISA (indicação aprovada, advertências e contraindicações), confirmando também o ingrediente ativo de cada registro
- Complementar os dados de mecanismo de ação (por exemplo, pelo DrugBank)
- Buscar estudos específicos de estazolam em epilepsias fotossensíveis ou reflexas, em modelos animais e em humanos
- Comparar com antiepilépticos benzodiazepínicos já estabelecidos, como o clonazepam, antes de qualquer investimento clínico

<!-- review:begin log -->

## Registro de verificação

Abaixo está o registro de verificação desta página: afirmações conferidas com os dados oficiais de registro (dados abertos de medicamentos da ANVISA). As correções se limitam a fatos básicos; as previsões do modelo, os níveis de evidência e as conclusões não foram reescritos. A frase que dizia não haver dados sobre o mecanismo de ação foi substituída por um trecho da bula oficial ou da base de dados citada (com tradução não oficial).

| Data da verificação | Item | Ação | Fonte |
|------|------|------|------|
| 2026-11-19 | Frase “não há dados sobre o mecanismo de ação” substituída por trecho da base de dados ChEMBL | Frase sobre a falta de dados do mecanismo de ação substituída por um trecho com fonte (revisado em 2026-11-20; versão anterior guardada no registro) | [ChEMBL CHEMBL285674 (estazolam): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL285674) |
| 2026-11-24 | Removido: “Há ainda 2 registros cancelados (Diazepamil e Diazepam Composto Injetável), totalizando 7.” | Corrigido | [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-12-25 | Resumo dos fatos dos registros da ANVISA no Brasil (contagem sobre 1 registros vigentes) | Seção com fontes acrescentada | [ANVISA — dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |

<!-- review:end log -->

## Aviso de isenção de responsabilidade

Este conteúdo é apenas para fins de pesquisa e não constitui aconselhamento médico.
É necessária validação clínica antes de qualquer aplicação clínica.

---


---
layout: default
title: Ritonavir
parent: Apenas Predição do Modelo (L5)
nav_order: 570
evidence_level: L5
indication_count: 3
monitor_inn: "RITONAVIR"
predicted_indications: ["simian immunodeficiency virus infection", "feline acquired immunodeficiency syndrome", "neurodevelopmental disorder with ataxic gait, absent speech, and decreased cortical white matter"]
last_modified_at: 2026-11-24
description: "Ritonavir: nova indicação prevista, Infecção pelo vírus da imunodeficiência símia (simian immunodeficiency virus infection) (nível de evidência L5). No Brasil, registros na ANVISA: 15 (ativos: 5)"
---

# Ritonavir
{: .fs-9 }

Nível de evidência: **L5** | Indicações previstas: **3** 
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

## Ritonavir: Infecção pelo vírus da imunodeficiência símia (simian immunodeficiency virus infection)
{: .text-alpha }

## Resumo em Uma Frase

Ritonavir é um inibidor da protease do HIV, originalmente usado no tratamento da infecção por HIV/AIDS e da infecção pelo vírus da hepatite C (relações registradas no grafo de conhecimento do modelo).
O modelo TxGNN prevê que pode ser eficaz para **infecção pelo vírus da imunodeficiência símia (SIV)**, atualmente com **nenhum ensaio clínico** e **10 publicações** (todas pré-clínicas, in vitro ou de comentário) associadas a esta direção.

## Visão Geral Rápida

| Item | Conteúdo |
|------|------|
| Indicação Original | Não consta nos dados locais |
| Nova Indicação Prevista | Infecção pelo vírus da imunodeficiência símia (simian immunodeficiency virus infection) |
| Pontuação de Previsão TxGNN | 0.9992 |
| Nível de Evidência | L5 |
| Situação no Mercado Brasileiro | Comercializado (registros ativos: 5 de 15) |
| Número de Registros | 15 (ativos: 5) |
| Decisão Recomendada | Hold |

Observação sobre o nível de evidência: as publicações disponíveis estudam o SIV em macacos e em cultura de células, ou sobre outros temas. Como não há ensaio clínico nem estudo que avalie diretamente o ritonavir como tratamento desta doença em contexto de indicação, o nível é limitado a L5, conforme a regra de teto de evidência.

## Por que Esta Previsão é Razoável?

Segundo as seções “Mechanism of Action” e “Microbiology” da bula aprovada pela FDA dos EUA (Prescribing Information) para Ritonavir (tradução não oficial): “O ritonavir é um fármaco antirretroviral. […] O ritonavir é um inibidor peptidomimético da protease do HIV-1. A inibição da protease do HIV torna a enzima incapaz de processar o precursor poliproteico Gag-Pol, o que leva à produção de partículas imaturas não infecciosas do HIV.” Texto original em inglês: "Ritonavir is an antiretroviral drug. […] Ritonavir is a peptidomimetic inhibitor of the HIV-1 protease. Inhibition of HIV protease renders the enzyme incapable of processing the Gag-Pol polyprotein precursor which leads to production of non-infectious immature HIV particles." ([DailyMed: Norvir (ritonavir) prescribing information, AbbVie Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=2849298e-de6e-47bb-8194-56e075b33fc3), versão de 2026-07-23; acessado em 2026-11-19). Segundo informações conhecidas, o ritonavir é um inibidor da protease do HIV (e também um potente inibidor da enzima CYP3A4, usado para "reforçar" outros antirretrovirais). Sua eficácia em HIV está registrada no grafo de conhecimento, e mecanisticamente pode ser aplicável a lentivírus aparentados.

O SIV é um lentivírus muito próximo do HIV, com protease semelhante. Um estudo in vitro (PMID 12709355) mostrou que o SIVmac239 foi inibido pelo ritonavir com concentração efetiva de 50% de cerca de 13 nM, comparável à observada para o HIV-1 (cerca de 25 nM). Isso sustenta a plausibilidade biológica.

Porém, a pontuação alta do modelo provavelmente reflete a semelhança entre HIV e SIV, e não um novo sinal de reposicionamento. Trata-se essencialmente de um modelo animal da doença humana já tratada, com pouco valor clínico novo para humanos.

## Evidências de Ensaios Clínicos

Atualmente não há ensaios clínicos relacionados registrados.

## Evidências da Literatura

Nenhuma das publicações é ensaio clínico randomizado; a maioria é pré-clínica em macacos ou in vitro.

| PMID | Ano | Tipo | Periódico | Principais Achados |
|------|-----|------|------|---------|
| [12709355](https://pubmed.ncbi.nlm.nih.gov/12709355/) | 2003 | In vitro | Antimicrob Agents Chemother | SIVmac239 foi inibido por indinavir, saquinavir e ritonavir (ritonavir ≈ 13 nM vs. ≈ 25 nM para HIV-1) |
| [15040537](https://pubmed.ncbi.nlm.nih.gov/15040537/) | 2004 | In vitro | Antiviral Therapy | Avaliação da atividade de 16 antirretrovirais aprovados contra HIV-2, SIV e SHIV, com implicações para tratamento e profilaxia pós-exposição |
| [34903055](https://pubmed.ncbi.nlm.nih.gov/34903055/) | 2021 | Pré-clínico (modelo animal) | mBio | Infecções por lentivírus persistem no cérebro apesar de terapia antirretroviral eficaz |
| [22737073](https://pubmed.ncbi.nlm.nih.gov/22737073/) | 2012 | Pré-clínico (modelo animal) | PLoS Pathogens | Regime antirretroviral muito intensificado induziu supressão viral prolongada e restrição do reservatório em macacos com AIDS símia |
| [25033210](https://pubmed.ncbi.nlm.nih.gov/25033210/) | 2014 | Pré-clínico (modelo animal) | PLoS One | Terapia antirretroviral supressiva combinada com SAHA em macacos rhesus chineses infectados por SIV |
| [16973590](https://pubmed.ncbi.nlm.nih.gov/16973590/) | 2006 | Pré-clínico (modelo animal) | Journal of Virology | Queda viral rápida em macacos infectados por SIV com terapia antirretroviral quádrupla |
| [12951220](https://pubmed.ncbi.nlm.nih.gov/12951220/) | 2003 | Pré-clínico (modelo animal) | J Virol Methods | Efeito da terapia oral (AZT, 3TC e lopinavir/ritonavir) sobre o subconjunto CD8 em macacos com SHIV |
| [17350308](https://pubmed.ncbi.nlm.nih.gov/17350308/) | 2007 | Não classificado | Microbes and Infection | SHIV com protease derivada do HIV-1 como ferramenta para testar inibidores de protease em macacos |
| [9875393](https://pubmed.ncbi.nlm.nih.gov/9875393/) | 1998 | In vitro | Antivir Chem Chemother | Derivado de fluoroquinolona K-12 com atividade de amplo espectro, inclusive contra cepas de HIV-1 resistentes ao ritonavir |
| [12186895](https://pubmed.ncbi.nlm.nih.gov/12186895/) | 2002 | In vitro | J Virol | Processamento da proteína Vif do HIV-1 pela protease viral |

## Informações de Comercialização no Brasil

Os registros não trazem texto de indicação aprovada nem forma farmacêutica nos dados compilados. Na tabela abaixo, o registro de Kaletra e o de lopinavir + ritonavir são produtos de associação, e o de Paxlovid é uma associação com nirmatrelvir, portanto não descrevem a aprovação do ritonavir isolado.

<!-- review:begin br-lic-20261111-ritonavir-1 -->

> **Correção de verificação (2026-11-11)**: Texto original: “Há 20 registros no total, dos quais 5 válidos e 15 cancelados. Os registros não trazem texto de indicação aprovada nem forma farmacêutica nos dados compilados.” Removido: a afirmação de que os registros estariam cancelados, vencidos ou inválidos não correspondia aos dados de registro (dados abertos de medicamentos da ANVISA, em 2026-11-11). Os números atualizados de registros estão no resumo rápido e nas informações de comercialização. Fonte: [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv).

<!-- review:end br-lic-20261111-ritonavir-1 -->

<!-- review:begin br-lic-20261124b-ritonavir-1 -->

> **Correção de verificação (2026-11-24)**: Texto original: “Abaixo, os registros válidos de ritonavir isolado; o registro” Corrigido conforme os dados abertos de medicamentos da ANVISA: a tabela desta seção inclui todos os registros do medicamento (de princípio ativo único e em associação, válidos e cancelados), e não só os descritos na frase. Fonte: [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv).

<!-- review:end br-lic-20261124b-ritonavir-1 -->

<!-- licenses:begin -->

| Registro | Produto | Empresa detentora | Situação |
|------|------|------|------|
| 101830153 | RITONAVIR | LABORATORIO FARMACEUTICO DO ESTADO DE PERNAMBUCO G | Ativo |
| 102980436 | LOPINAVIR + RITONAVIR | CRISTÁLIA PRODUTOS QUÍMICOS FARMACÊUTICOS LTDA. | Ativo |
| 102980437 | RITONAVIR | CRISTÁLIA PRODUTOS QUÍMICOS FARMACÊUTICOS LTDA. | Ativo |
| 121100496 | PAXLOVID | PFIZER BRASIL LTDA | Ativo |
| 198600010 | KALETRA | ABBVIE FARMACÊUTICA LTDA. | Ativo |
| 100890261 | RITONAVIR (PORT 344/98 LISTA C4) | MERCK S/A | Cancelado |
| 101830130 | LAFEPE-RITONAVIR | LABORATORIO FARMACEUTICO DO ESTADO DE PERNAMBUCO G | Cancelado |
| 102980244 | RITOVIR | CRISTÁLIA PRODUTOS QUÍMICOS FARMACÊUTICOS LTDA. | Cancelado |
| 104650035 | NEOTONAVIR | LABORATÓRIO NEO QUÍMICA COMÉRCIO E INDÚSTRIA LTDA | Cancelado |
| 105530204 | NORVIR | ABBOTT LABORATÓRIOS DO BRASIL LTDA | Cancelado |
| 105530242 | KALETRA | ABBOTT LABORATÓRIOS DO BRASIL LTDA | Cancelado |
| 110390223 | LOPINAVIR + RITONAVIR | FUNDAÇÃO PARA O REMÉDIO POPULAR - FURP | Cancelado |
| 198600009 | NORVIR | ABBVIE FARMACÊUTICA LTDA. | Cancelado |
| 198600012 | VIEKIRA | ABBVIE FARMACÊUTICA LTDA. | Cancelado |
| 198600015 | NORVIR | ABBVIE FARMACÊUTICA LTDA. | Cancelado |

<!-- licenses:end -->

Registros válidos de produtos em associação (apenas para referência): Kaletra (198600010), Lopinavir + Ritonavir (102980436) e Paxlovid (121100496).

<!-- review:begin br-lf-20261225-ritonavir-1 -->

## Resumo dos fatos dos registros no Brasil

Esta tabela é gerada pelo programa a partir dos dados abertos de medicamentos da ANVISA usados neste relatório. Os dados de Ritonavir têm 15 registros: 5 vigentes e 10 cancelados. Os números da tabela contam apenas os registros vigentes, e o texto da coluna de itens é transcrito da ANVISA, sem tradução.

| Categoria | Item (como consta na ANVISA) | Registros vigentes |
|------|------|------|
| Classe terapêutica | ANTIVIROTICOS (INIBE REPLICACAO VIROTICA) | 4 |
| Classe terapêutica | ANTIVIROTICOS | 1 |
| Categoria regulatória | Genérico | 3 |
| Categoria regulatória | Novo | 2 |
| Composição | Associação | 3 |
| Composição | Monofármaco | 2 |
| Empresa detentora | 44734671000151 - CRISTÁLIA PRODUTOS QUÍMICOS FARMACÊUTICOS LTDA. | 2 |
| Empresa detentora | 10877926000113 - LABORATORIO FARMACEUTICO DO ESTADO DE PERNAMBUCO GOVERNADOR MIG | 1 |
| Empresa detentora | 61072393000133 - PFIZER BRASIL LTDA | 1 |
| Empresa detentora | 15800545000150 - ABBVIE FARMACÊUTICA LTDA. | 1 |

Fonte: dados abertos de medicamentos da ANVISA, conforme os dados usados neste relatório; contagem sobre os 5 registros vigentes. O programa recalcula esta tabela sempre que os dados de registro mudam. Consultado em 2026-12-25.

<!-- review:end br-lf-20261225-ritonavir-1 -->

## Considerações de Segurança

- **Contraindicações registradas no grafo de conhecimento** (relações do grafo, não texto de bula): síndrome do QT longo (inclusive familiar), torsades de pointes, parada cardíaca súbita, doenças de condução cardíaca e bloqueio atrioventricular, cardiomiopatias, isquemia miocárdica e doença arterial coronariana, pancreatite, doença hepática e cirrose, doença da vesícula biliar, hiperglicemia, diabetes mellitus e cetoacidose diabética, deficiência de potássio, hepatite B crônica, hiperuricemia e gota, hipertrigliceridemia e hiperlipidemias familiares, hiperbilirrubinemia (inclusive síndrome de Gilbert) e hemofilia.
- **Interações medicamentosas**: foram identificadas 100 interações; entre as principais listadas estão as de nível **maior** com loperamida, triancinolona e budesonida. Há interações de nível moderado com, por exemplo, metformina, acarbose, alogliptina, dexametasona, hidrocortisona, betametasona, claritromicina, metronidazol, bupropiona, aprepitanto, canagliflozina e clorpropamida. O ritonavir é um forte inibidor da CYP3A4, o que explica boa parte dessas interações.

As advertências e contraindicações da bula brasileira não estavam disponíveis nos dados compilados; consulte a bula para informações de segurança completas.

## Conclusão e Próximos Passos

**Decisão: Hold**

**Justificativa:**
- A previsão se refere a uma infecção de primatas não humanos, essencialmente um modelo animal do HIV, que o ritonavir já trata no contexto humano. Não há ensaios clínicos, e as evidências são pré-clínicas, o que resulta em nível L5 e oferece pouco valor novo de reposicionamento para humanos.

**Para prosseguir, é necessário:**
- Definir se há interesse real (por exemplo, uso do SIV como modelo de pesquisa) que justifique avançar
- Dados do mecanismo de ação do fármaco
- Texto de bula da ANVISA com advertências e contraindicações
- Estudos que avaliem diretamente o ritonavir na doença prevista

<!-- review:begin log -->

## Registro de verificação

Abaixo está o registro de verificação desta página: afirmações conferidas com os dados oficiais de registro (dados abertos de medicamentos da ANVISA). As correções se limitam a fatos básicos; as previsões do modelo, os níveis de evidência e as conclusões não foram reescritos. A frase que dizia não haver dados sobre o mecanismo de ação foi substituída por um trecho da bula oficial ou da base de dados citada (com tradução não oficial).

| Data da verificação | Item | Ação | Fonte |
|------|------|------|------|
| 2026-11-11 | Removido: “Há 20 registros no total, dos quais 5 válidos e 15 cancelados” | Corrigido (revisado em 2026-11-24; versão anterior guardada no registro) | [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-11-19 | Frase “não há dados sobre o mecanismo de ação” substituída por trecho da bula dos EUA | Frase sobre a falta de dados do mecanismo de ação substituída por um trecho com fonte | [DailyMed: Norvir (ritonavir) prescribing information, AbbVie Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=2849298e-de6e-47bb-8194-56e075b33fc3) |
| 2026-11-24 | “Abaixo, os registros válidos de ritonavir isolado; o registro” → “Na tabela abaixo, o registro” | Corrigido | [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-12-25 | Resumo dos fatos dos registros da ANVISA no Brasil (contagem sobre 5 registros vigentes) | Seção com fontes acrescentada | [ANVISA — dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |

<!-- review:end log -->

## Aviso de isenção de responsabilidade

Este conteúdo é apenas para fins de pesquisa e não constitui aconselhamento médico.
É necessária validação clínica antes de qualquer aplicação clínica.

---


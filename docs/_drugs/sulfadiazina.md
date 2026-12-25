---
layout: default
title: Sulfadiazina
parent: Apenas Predição do Modelo (L5)
nav_order: 882
evidence_level: L5
indication_count: 2
drugbank_id: DB00359
monitor_inn: "Sulfadiazine"
predicted_indications: ["pneumocystosis", "punctate epithelial keratoconjunctivitis"]
last_modified_at: 2026-12-22
description: "Sulfadiazina: nova indicação prevista, pneumocistose (pneumocystosis) (nível de evidência L5). No Brasil, registros na ANVISA: 33 (ativos: 10)"
---

# Sulfadiazina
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

## Sulfadiazina: pneumocistose (pneumocystosis)
{: .text-alpha }

## Resumo em Uma Frase

Sulfadiazina é uma sulfonamida antibacteriana que atua na via de síntese do folato.
O modelo TxGNN prevê que pode ser eficaz para **pneumocistose (pneumocystosis)**, mas atualmente há **0 ensaios clínicos** e **18 publicações** relacionadas ao tema, nenhuma delas avaliando diretamente a sulfadiazina isolada nesta doença em humanos.

## Visão Geral Rápida

| Item | Conteúdo |
|------|------|
| Indicação Original | Não consta nos dados locais |
| Nova Indicação Prevista | pneumocistose (pneumocystosis) |
| Pontuação de Previsão TxGNN | 0.9939 |
| Nível de Evidência | L5 |
| Situação no Mercado Brasileiro | Comercializado (registros ativos: 10 de 33) |
| Número de Registros | 33 (ativos: 10) |
| Decisão Recomendada | Hold |

## Por que Esta Previsão é Razoável?

Os dados compilados para este relatório não trazem o mecanismo de ação da sulfadiazina. Segundo conhecimento geral de farmacologia (e não do registro fornecido), as sulfonamidas inibem a di-hidropteroato sintase, uma enzima da síntese de folato. O *Pneumocystis jirovecii* é suscetível a sulfonamidas por esse mecanismo, como ocorre com a combinação sulfametoxazol-trimetoprima, tratamento padrão da pneumocistose.

Isso torna a previsão biologicamente plausível. Porém, a pontuação alta do TxGNN provavelmente reflete a similaridade de classe com o sulfametoxazol, e não evidência independente para a sulfadiazina usada sozinha.

A literatura reunida trata sobretudo de toxoplasmose e de infecções oportunistas em pacientes com HIV/AIDS, em que a sulfadiazina tem papel estabelecido (com pirimetamina). Há um estudo em ratos imunossuprimidos em que sulfonamidas, incluindo a sulfadiazina, foram muito ativas contra *Pneumocystis carinii*. Esse achado é pré-clínico e sustenta o nível L4.

## Evidências de Ensaios Clínicos

Atualmente não há ensaios clínicos relacionados registrados.

## Evidências da Literatura

Foram selecionadas as publicações mais relevantes para a pneumocistose. A maioria é revisão ou estudo sem classificação definida.

| PMID | Ano | Tipo | Periódico | Principais Achados |
|------|-----|------|------|---------|
| [3258144](https://pubmed.ncbi.nlm.nih.gov/3258144/) | 1988 | Estudo experimental (ratos) | Antimicrob Agents Chemother | Sulfonamidas (sulfametoxazol, sulfadiazina, sulfadoxina) e dapsona isoladas foram muito ativas contra *P. carinii* em ratos imunossuprimidos; associar inibidor de di-hidrofolato redutase não melhorou a eficácia |
| [7355683](https://pubmed.ncbi.nlm.nih.gov/7355683/) | 1980 | Review | Am Fam Physician | Sulfametoxazol-trimetoprima é o fármaco de escolha para pneumonia por Pneumocystis; sulfadiazina é citada em outro contexto (malária) |
| [2121456](https://pubmed.ncbi.nlm.nih.gov/2121456/) | 1990 | Review | Drugs | Resume terapia e profilaxia de infecções protozoárias sistêmicas, incluindo *P. carinii* e *Toxoplasma* |
| [2011633](https://pubmed.ncbi.nlm.nih.gov/2011633/) | 1991 | Review | Primary Care | Pneumonia por *P. carinii* é a infecção oportunista mais comum na AIDS |
| [2996829](https://pubmed.ncbi.nlm.nih.gov/2996829/) | 1985 | Review | Clin Pharm | Revisão do tratamento de complicações infecciosas da AIDS, com a pneumonia por *P. carinii* como a mais frequente |
| [7909657](https://pubmed.ncbi.nlm.nih.gov/7909657/) | 1994 | Review | Ann Intern Med | Avanços no manejo de infecções oportunistas relacionadas à AIDS |
| [21273373](https://pubmed.ncbi.nlm.nih.gov/21273373/) | 2011 | Estudo retrospectivo | J Med Microbiol | Epidemiologia de 2.351 casos de pneumonia por Pneumocystis na China continental (1959–2009) |
| [4537021](https://pubmed.ncbi.nlm.nih.gov/4537021/) | 1972 | Série de casos | California Medicine | Problemas de diagnóstico e tratamento em 24 casos de pneumonia por *P. carinii* |
| [2958710](https://pubmed.ncbi.nlm.nih.gov/2958710/) | 1987 | Estudo clínico | N Engl J Med | Trimetrexato com leucovorina em 49 pacientes com AIDS e pneumonia por Pneumocystis (outro fármaco, não a sulfadiazina) |
| [7598298](https://pubmed.ncbi.nlm.nih.gov/7598298/) | 1995 | Estudo clínico | Ann Intern Med | Sulfadiazina-pirimetamina como manutenção contra encefalite toxoplásmica em AIDS (outra doença) |

<!-- review:begin br-lt-20261225-sulfadiazina-1 -->

## Ensaios clínicos registrados no Brasil

Esta tabela lista os ensaios clínicos intervencionais registrados no ClinicalTrials.gov que indicam Sulfadiazina como intervenção estudada e que têm pelo menos um centro de pesquisa no Brasil. Ela não é a mesma coisa que a seção “Evidências de Ensaios Clínicos” desta página: aquela seção trata dos ensaios das indicações previstas pelo modelo, sem filtro de país, enquanto esta tabela responde se o medicamento tem ensaios registrados no Brasil. Os títulos dos ensaios e os nomes dos centros são transcritos do registro e não foram traduzidos. O registro de um ensaio não é evidência de que o medicamento funcione para aquela indicação e não altera o nível de evidência nem a recomendação desta página.

| Número de registro | Título do ensaio | Fase | Situação | Participantes | Centro de pesquisa no Brasil | Período |
|------|------|------|------|------|------|------|
| [NCT02108535](https://clinicaltrials.gov/study/NCT02108535) | Comparative Analysis of Cost-effectiveness of Silver Dressing in Burns | Phase 4 | Completed | 100 | Clinic of the Burn Treatment of Sorocaba's Hospital Complex | 2013-11 – 2014-10 |
| [NCT04202289](https://clinicaltrials.gov/study/NCT04202289) | Use of Nile Tilapia Fish Skin as a Xenograft for Burn Treatment: Phase III Study | Phase 3 | Completed | 115 | Burn Treatment Center, Dr. José Frota Institute · Drug Research and Development Center (NPDM), Federal University of Ceará (UFC) | 2017-04-03 – 2018-10-24 |
| [NCT04391582](https://clinicaltrials.gov/study/NCT04391582) | Pediatric Burn Treatment Using Tilapia Skin as a Xenograft for Superficial-Partial Thickness Wounds | Phase 2 | Completed | 30 | Burn Treatment Center, Dr. José Frota Institute | 2017-05-01 – 2018-04-12 |

Fonte: ClinicalTrials.gov (filtro AREA[LocationCountry]Brazil AND AREA[StudyType]INTERVENTIONAL); 3 registros encontrados, 3 exibidos, em ordem de fase e número de participantes. Consultado em 2026-12-25.

<!-- review:end br-lt-20261225-sulfadiazina-1 -->

## Informações de Comercialização no Brasil

<!-- licenses:begin -->

| Registro | Produto | Empresa detentora | Situação |
|------|------|------|------|
| 100630305 | SULFADIAZINA DE PRATA | INSTITUTO BIOCHIMICO INDÚSTRIA FARMACÊUTICA LTDA | Ativo |
| 102980559 | DERMAZINE | CRISTÁLIA PRODUTOS QUÍMICOS FARMACÊUTICOS LTDA. | Ativo |
| 102980560 | DERMACERIUM | CRISTÁLIA PRODUTOS QUÍMICOS FARMACÊUTICOS LTDA. | Ativo |
| 104971202 | SILGLÓS | UNIÃO QUÍMICA FARMACÊUTICA NACIONAL S/A | Ativo |
| 104971345 | SULFADIAZINA DE PRATA | UNIÃO QUÍMICA FARMACÊUTICA NACIONAL S/A | Ativo |
| 109630033 | SULFAZINA | THEODORO F SOBRAL & CIA LTDA | Ativo |
| 110390055 | FURP - SULFADIAZINA | FUNDAÇÃO PARA O REMÉDIO POPULAR - FURP | Ativo |
| 125680334 | SULPH | PRATI DONADUZZI & CIA LTDA | Ativo |
| 125680343 | SULFADIAZINA DE PRATA | PRATI DONADUZZI & CIA LTDA | Ativo |
| 147610023 | SULFADIAZINA DE PRATA | NATIVITA IND. COM. LTDA. | Ativo |
| 100020068 | PRATAZINE | LABORATORIO SEDABEL LTDA | Cancelado |
| 100660046 | SULADRIN | LABORATORIO CATARINENSE LTDA | Cancelado |
| 100930254 | ATADERM | MANTECORP INDÚSTRIA QUÍMICA E FARMACÊUTICA S.A. | Cancelado |
| 105280002 | SULFASEDAR | LABORATORIO SEDAR LTDA | Cancelado |
| 105820007 | SULFAROCHA | LABORATÓRIO INDUSTRIAL FARMACÊUTICO ROCHA LTDA | Cancelado |
| 106240086 | PRATACERIUM | INDÚSTRIA FARMACÊUTICA MILIAN LTDA | Cancelado |
| 109680056 | SULFADERM | LABORATÓRIO KINDER LTDA | Cancelado |
| 110130252 | SULFADIAZINA DE PRATA | GLENMARK FARMACÊUTICA LTDA | Cancelado |
| 110500003 | LIFAL -SULFADIAZINA | LAB INDL FTCO ALAGOAS SA - LIFAL | Cancelado |
| 110630053 | FAR -MANGUINHOS SULFADIAZINA | FUNDAÇÃO OSWALDO CRUZ | Cancelado |
| 112350020 | PRATAZINE | JOSPER FARMACÊUTICA LTDA | Cancelado |
| 118360001 | DERMAZINE | SILVESTRE LABS QUÍMICA E FARMACÊUTICA LTDA | Cancelado |
| 118360006 | DERMACERIUM | SILVESTRE LABS QUÍMICA E FARMACÊUTICA LTDA | Cancelado |
| 121130001 | SULFADIAZINA ARGENTICA | LABORATÓRIO O ARTIFICE LTDA | Cancelado |
| 125680037 | SULFADIAZINA DE PRATA | PRATI DONADUZZI & CIA LTDA | Cancelado |
| 125680142 | SULFADIAZINA DE PRATA | PRATI DONADUZZI & CIA LTDA | Cancelado |
| 126250038 | SULFADIAZINA | LABORATÓRIO FARMACÊUTICO DA MARINHA | Cancelado |
| 127580066 | ALIVIDERM | LABORATÓRIO FARMACÊUTICO CARESSE LTDA ME | Cancelado |
| 133820001 | AZIPRATA | VIC PHARMA INDUSTRIA E COMERCIO LTDA | Cancelado |
| 133820002 | AZICERIO | VIC PHARMA INDUSTRIA E COMERCIO LTDA | Cancelado |

A tabela mostra até 30 registros (os ativos primeiro), de 33 registros nos dados. A lista completa está na consulta de medicamentos da ANVISA (https://consultas.anvisa.gov.br/#/medicamentos/).

<!-- licenses:end -->

A lista acima mostra 5 dos 33 registros; há 10 registros válidos (9 de produto isolado e 1 de associação) e 23 cancelados. Vários registros válidos têm nomes que sugerem sulfadiazina de prata, de uso tópico, o que é diferente da sulfadiazina sistêmica avaliada nesta previsão.

<!-- review:begin br-lf-20261225-sulfadiazina-1 -->

## Resumo dos fatos dos registros no Brasil

Esta tabela é gerada pelo programa a partir dos dados abertos de medicamentos da ANVISA usados neste relatório. Os dados de Sulfadiazina têm 33 registros: 10 vigente(s) e 23 cancelado(s). Os números da tabela contam apenas os registros vigentes, e o texto da coluna de itens é transcrito da ANVISA, sem tradução.

| Categoria | Item (como consta na ANVISA) | Registros vigentes |
|------|------|------|
| Classe terapêutica | OUTROS PRODUTOS COM ACAO NA PELE E MUCOSAS | 5 |
| Classe terapêutica | ANTINFECCIOSOS TOPICOS | 2 |
| Classe terapêutica | ANTINFECCIOSOS TOPICOS-ASSOCIACOES MEDICAMENTOSAS | 1 |
| Classe terapêutica | SULFAS | 1 |
| Classe terapêutica | SULFAS SIMPLES | 1 |
| Categoria regulatória | Similar | 5 |
| Categoria regulatória | Genérico | 4 |
| Categoria regulatória | Novo | 1 |
| Composição | Monofármaco | 9 |
| Composição | Associação | 1 |
| Empresa detentora | 44734671000151 - CRISTÁLIA PRODUTOS QUÍMICOS FARMACÊUTICOS LTDA. | 2 |
| Empresa detentora | 60665981000118 - UNIÃO QUÍMICA FARMACÊUTICA NACIONAL S/A | 2 |
| Empresa detentora | 73856593000166 - PRATI DONADUZZI & CIA LTDA | 2 |
| Empresa detentora | 33258401000103 - INSTITUTO BIOCHIMICO INDÚSTRIA FARMACÊUTICA LTDA | 1 |
| Empresa detentora | 06597801000162 - THEODORO F SOBRAL & CIA LTDA | 1 |
| Empresa detentora | mais 2 itens | 2 |

Fonte: dados abertos de medicamentos da ANVISA, conforme os dados usados neste relatório; contagem sobre 10 registros vigentes. O programa recalcula esta tabela sempre que os dados de registro mudam. Consultado em 2026-12-25.

<!-- review:end br-lf-20261225-sulfadiazina-1 -->

## Considerações de Segurança

Consulte a bula para informações de segurança. Não foram encontradas interações medicamentosas nos dados compilados.

## Conclusão e Próximos Passos

**Decisão: Hold**

**Justificativa:**
- A previsão é biologicamente plausível, mas não há ensaios clínicos e a literatura não estuda diretamente a sulfadiazina isolada contra a pneumocistose. Já existe tratamento padrão (sulfametoxazol-trimetoprima).

**Para prosseguir, é necessário:**
- Dados de mecanismo de ação confirmados em fonte oficial (por exemplo, DrugBank).
- Bula da ANVISA com advertências e contraindicações, hoje ausentes e que bloqueiam a triagem de segurança.
- Estudos que avaliem a sulfadiazina isolada contra *Pneumocystis*, com comparação à terapia padrão.
- Verificação da compatibilidade da via de administração, pois os registros válidos parecem ser de uso tópico.

<!-- review:begin log -->

## Registro de verificação

Abaixo está o registro de verificação desta página: afirmações conferidas com os dados oficiais de registro (dados abertos de medicamentos da ANVISA). As correções se limitam a fatos básicos; as previsões do modelo, os níveis de evidência e as conclusões não foram reescritos.

| Data da verificação | Item | Ação | Fonte |
|------|------|------|------|
| 2026-12-25 | Resumo dos fatos dos registros da ANVISA no Brasil (contagem sobre 10 registros vigentes) | Seção com fontes acrescentada | [ANVISA — dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-12-25 | Ensaios registrados no Brasil: 3 (selecionados no ClinicalTrials.gov pelo país do centro de pesquisa) | Seção com fontes acrescentada | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Aviso de isenção de responsabilidade

Este conteúdo é apenas para fins de pesquisa e não constitui aconselhamento médico.
É necessária validação clínica antes de qualquer aplicação clínica.

---


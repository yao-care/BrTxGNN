---
layout: default
title: Procaine
parent: Evidência Moderada (L3-L4)
nav_order: 551
drugbank_id: DB00721
evidence_level: L4
indication_count: 10
last_modified_at: 2026-11-24
monitor_inn: "Procaine"
predicted_indications: ["methemoglobinemia", "methemoglobinemia, alpha type", "Tourette syndrome", "anaphylaxis", "methemoglobin reductase deficiency", "hyperthyroidism", "fibromyalgia", "tendinitis", "myositis fibrosa", "idiopathic granulomatous myositis"]
description: "Procaine: nova indicação prevista, Metemoglobinemia (methemoglobinemia) (nível de evidência L4). Indicação original: ANESTESICOS LOCAIS"
---

# Procaine
{: .fs-9 }

Nível de evidência: **L4** | Indicações previstas: **10** 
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

## Procaine: Metemoglobinemia (methemoglobinemia)
{: .text-alpha }

## Resumo em Uma Frase

A procaína é um anestésico local do tipo éster, registrado no Brasil para usos como anestesia local e produtos odontológicos e de orofaringe.
O modelo TxGNN prevê, como principal candidata, a **metemoglobinemia (methemoglobinemia)**. Porém, a literatura compilada descreve a procaína como **causa** dessa condição, e não como tratamento. Há **0 ensaios clínicos** e **5 publicações** (relatos de caso, revisão e estudos antigos) ligadas a essa previsão.

## Visão Geral Rápida

| Item | Conteúdo |
|------|------|
| Indicação Original | ANESTESICOS LOCAIS; ANTINFECCIOSOS E ANTISSEPTICOS TOPICOS PARA OROFARINGE; PRODUTOS ODONTOLOGICOS; PRODUTOS PARA OROFARINGE |
| Nova Indicação Prevista | Metemoglobinemia (methemoglobinemia) |
| Pontuação de Previsão TxGNN | 0.9950 |
| Nível de Evidência | L4 |
| Situação no Mercado Brasileiro | Comercializado (registros ativos: 7 de 40) |
| Número de Registros | 40 (ativos: 7) |
| Decisão Recomendada | Hold |

## Por que Esta Previsão é Razoável?

Segundo o ChEMBL (EMBL-EBI), o mecanismo de ação registrado para Procaine é (tradução não oficial): “Bloqueador da subunidade alfa do canal de sódio”. Texto original em inglês: "Sodium channel alpha subunit blocker" ([ChEMBL CHEMBL1200841 (procaine hydrochloride): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1200841), CC BY-SA 3.0; acessado em 2026-12-01). Segundo informações conhecidas, ela é um anestésico local que bloqueia canais de sódio. Os dados farmacológicos associam o composto aos receptores de rianodina RyR1 e RyR2, mas sem dados de bioatividade que confirmem um alvo principal.

**A previsão não parece ser razoável do ponto de vista terapêutico.** A literatura indica que a procaína e outros anestésicos locais (como a lidocaína) podem provocar metemoglobinemia, provavelmente porque metabólitos de aminas aromáticas oxidam a hemoglobina. A pontuação alta do TxGNN (modelo de deep learning) provavelmente reflete semelhanças que o modelo aprendeu entre doenças relacionadas, e não evidência biológica nem benefício terapêutico. Trata-se de um **sinal de segurança (evento adverso)**, não de uma oportunidade de reposicionamento.

Entre as demais previsões do modelo, a **fibromialgia** (0.9923) e a **tendinite** (0.9920) têm plausibilidade mecanística melhor, pelo uso de infiltração de anestésico local para alívio sintomático de dor. Mesmo assim, as evidências são frágeis (ver abaixo).

## Evidências de Ensaios Clínicos

Atualmente não há ensaios clínicos relacionados registrados.

## Evidências da Literatura

| PMID | Ano | Tipo | Periódico | Principais Achados |
|------|-----|------|------|---------|
| [5529388](https://pubmed.ncbi.nlm.nih.gov/5529388/) | 1970 | Relato de caso | Acta Physiol Latino Am | Metemoglobinemia causada por procaína intravenosa |
| [14246695](https://pubmed.ncbi.nlm.nih.gov/14246695/) | 1965 | Relato de caso | Lancet | Metemoglobinemia após lidocaína (mesma classe de anestésicos) |
| [3691245](https://pubmed.ncbi.nlm.nih.gov/3691245/) | 1987 | Estudo clínico | Zhonghua Wai Ke Za Zhi | Efeito da anestesia intravenosa com procaína sobre os níveis de metemoglobina |
| [6705717](https://pubmed.ncbi.nlm.nih.gov/6705717/) | 1984 | Revisão | Drugs | Uso racional de anestésicos locais; revisão geral, sem foco em tratamento |
| [5644303](https://pubmed.ncbi.nlm.nih.gov/5644303/) | 1968 | Estudo de transferência placentária | Am J Obstet Gynecol | Passagem de procaína e ácido para-aminobenzoico pela placenta humana |

Nenhum desses trabalhos demonstra benefício da procaína no tratamento da metemoglobinemia.

### Outras previsões do modelo (resumo)

| Doença prevista | Pontuação | Nível | Observação |
|------|------|------|------|
| Metemoglobinemia, tipo alfa | 0,9943 | L5 | Sem evidências; associação provavelmente adversa |
| Síndrome de Tourette | 0,9934 | L5 | Sem evidências; ligação meramente especulativa |
| Anafilaxia | 0,9929 | L4 | Literatura descreve reações causadas por procaína/penicilina procaína (síndrome de Hoigné), não tratamento |
| Deficiência de metemoglobina redutase | 0,9927 | L5 | Sem evidências; preocupação de segurança |
| Hipertireoidismo | 0,9925 | L4 | Relatos históricos (1940–1960), de baixa qualidade |
| Fibromialgia | 0,9923 | L4 | Séries de casos antigas (1951–1963) com infiltração de procaína; melhor plausibilidade, exige ECRs modernos |
| Tendinite | 0,9920 | L3 | Estudo de 2022 sobre terapia neural com procaína 1% em tendinopatia do supraespinhal e ensaio de 2013 sobre anestésico local vs. corticoide; aplicabilidade a verificar |
| Miosite fibrosa | 0,9918 | L5 | Sem evidências |
| Miosite granulomatosa idiopática | 0,9918 | L5 | Sem evidências; sem papel plausível |

## Informações de Comercialização no Brasil

O medicamento é comercializado: há registros com licença válida e registros cancelados (números atualizados no resumo rápido).

<!-- review:begin br-lic-20261112-procaine-1 -->

> **Correção de verificação (2026-11-24)**: Texto original: “dos 4 registros encontrados, 4 têm licença válida” Corrigido conforme os dados abertos de medicamentos da ANVISA: o número ou a situação dos registros informado não correspondia aos dados; o texto não traz mais números fixos, e os números atualizados estão no resumo rápido e na tabela de registros desta página. Fonte: [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv).

<!-- review:end br-lic-20261112-procaine-1 -->

<!-- licenses:begin -->

| Registro | Produto | Empresa detentora | Situação |
|------|------|------|------|
| 103420050 | PASSAJÁ | FARMABRAZ BETA ATALAIA FARMACEUTICA LTDA. | Ativo |
| 103700158 | BENZAPEN G | LABORATÓRIO TEUTO BRASILEIRO S/A | Ativo |
| 105700050 | DORDENTE | HEARST LABORATÓRIOS DO BRASIL LTDA | Ativo |
| 110390113 | FURP-BENZILPENICILINA PROCAINA + BENZILPENICILINA POTASSICA | FUNDAÇÃO PARA O REMÉDIO POPULAR - FURP | Ativo |
| 115600080 | AFTINE | CIFARMA CIENTÍFICA FARMACÊUTICA LTDA | Ativo |
| 116370115 | PENKARON | BLAU FARMACÊUTICA S.A. | Ativo |
| 167730344 | BISMU-JET | LEGRAND PHARMA INDÚSTRIA FARMACÊUTICA LTDA | Ativo |
| 100140016 | DRENOVAC | QUIMICA FARMACEUTICA NIKKHO DO BRASIL LTDA | Cancelado |
| 100140030 | GINUROVAC | QUIMICA FARMACEUTICA NIKKHO DO BRASIL LTDA | Cancelado |
| 100410191 | WONILIN | FRESENIUS KABI BRASIL LTDA | Cancelado |
| 100430684 | WYCILLIN R | EUROFARMA LABORATORIOS S.A. | Cancelado |
| 100470122 | TIMPANOL | SANDOZ DO BRASIL INDÚSTRIA FARMACÊUTICA LTDA | Cancelado |
| 100810092 | LINFOCILIN | LABORATORIO CLIMAX SA | Cancelado |
| 101310028 | CIBRAMICINA | COMPANHIA BRASILEIRA DE ANTIBIOTICOS-CIBRAN | Cancelado |
| 101550092 | DEXAGIL | MARJAN INDÚSTRIA E COMÉRCIO LTDA | Cancelado |
| 101800015 | DESPACILINA | BRISTOL-MYERS SQUIBB FARMACÊUTICA LTDA | Cancelado |
| 102700060 | PENKARON | ARISTON INDS QUIMS FTCAS LTDA | Cancelado |
| 102870033 | PASSAJÁ | SA FTCA BRASILEIRA FARMABRAZ | Cancelado |
| 103940492 | FONERGIN | LABORATÓRIO AMERICANO DE FARMACOTERAPIA S/A | Cancelado |
| 104540006 | TROMBOPLASTINA + ASSOC. | DAIICHI SANKYO BRASIL FARMACÊUTICA LTDA | Cancelado |
| 104810061 | NETACIL | 1FARMA INDUSTRIA FARMACEUTICA LTDA | Cancelado |
| 104970216 | PENI PROC | UNIÃO QUÍMICA FARMACÊUTICA NACIONAL S/A | Cancelado |
| 105530209 | CLORIDRATO DE PROCAINA INJETÁVEL ABBOTT | ABBOTT LABORATÓRIOS DO BRASIL LTDA | Cancelado |
| 105830102 | BISMU-JET | GERMED FARMACEUTICA LTDA | Cancelado |
| 105830169 | DEXANEURIN | GERMED FARMACEUTICA LTDA | Cancelado |
| 108580247 | PENCIL 400 | PRODOTTI LABORATÓRIO FARMACÊUTICO LTDA. | Cancelado |
| 108930002 | ANESTESIOL | NUTRACOM INDUSTRIA E COMERCIO LTDA | Cancelado |
| 109740018 | BENAPEN | BIOLAB SANUS FARMACÊUTICA LTDA | Cancelado |
| 110110031 | WONILIN | NEWCOM FARMACEUTICA LTDA. | Cancelado |
| 112350019 | JOSFENOL | JOSPER FARMACÊUTICA LTDA | Cancelado |

A tabela mostra até 30 registros (os ativos primeiro), de 40 registros nos dados. A lista completa está na consulta de medicamentos da ANVISA (https://consultas.anvisa.gov.br/#/medicamentos/).

<!-- licenses:end -->

<!-- review:begin br-lf-20261225-procaine-1 -->

## Resumo dos fatos dos registros no Brasil

Esta tabela é gerada pelo programa a partir dos dados abertos de medicamentos da ANVISA usados neste relatório. Os dados de Procaine têm 40 registros: 7 vigente(s) e 33 cancelado(s). Os números da tabela contam apenas os registros vigentes, e o texto da coluna de itens é transcrito da ANVISA, sem tradução.

| Categoria | Item (como consta na ANVISA) | Registros vigentes |
|------|------|------|
| Classe terapêutica | PENICILINA G E DERIVADOS (BENZILPENICILINAS) | 2 |
| Classe terapêutica | PRODUTOS ODONTOLOGICOS | 1 |
| Classe terapêutica | ANESTESICOS LOCAIS | 1 |
| Classe terapêutica | PRODUTOS PARA OROFARINGE | 1 |
| Classe terapêutica | PENICILINA DE AMPLO ESPECTRO | 1 |
| Classe terapêutica | ANTINFECCIOSOS E ANTISSEPTICOS TOPICOS PARA OROFARINGE | 1 |
| Categoria regulatória | Similar | 6 |
| Categoria regulatória | Novo | 1 |
| Composição | Associação | 6 |
| Composição | Monofármaco | 1 |
| Empresa detentora | 33474289000130 - FARMABRAZ BETA ATALAIA FARMACEUTICA LTDA. | 1 |
| Empresa detentora | 17159229000176 - LABORATÓRIO TEUTO BRASILEIRO S/A | 1 |
| Empresa detentora | 28634665000176 - HEARST LABORATÓRIOS DO BRASIL LTDA | 1 |
| Empresa detentora | 43640754000119 - FUNDAÇÃO PARA O REMÉDIO POPULAR - FURP | 1 |
| Empresa detentora | 17562075000169 - CIFARMA CIENTÍFICA FARMACÊUTICA LTDA | 1 |
| Empresa detentora | mais 2 itens | 2 |

Fonte: dados abertos de medicamentos da ANVISA, conforme os dados usados neste relatório; contagem sobre 7 registros vigentes. O programa recalcula esta tabela sempre que os dados de registro mudam. Consultado em 2026-12-25.

<!-- review:end br-lf-20261225-procaine-1 -->

## Considerações de Segurança

- **Contraindicações (base de conhecimento TxGNN/PrimeKG, não texto de bula):** síndrome do QT longo (inclusive familiar), torsades de pointes, doença renal, doença hepática, doença da vesícula biliar, trombocitopenia, lúpus eritematoso sistêmico, deficiência de potássio, distúrbios hipotensivos, colite por *Clostridium difficile*, enterocolite necrosante perinatal, miastenia gravis e doenças da junção neuromuscular, deficiência de butirilcolinesterase, doença cardiovascular e cardíaca, bloqueio atrioventricular, agranulocitose, neutropenia e síndromes de neutropenia congênita (incluindo síndrome de Kostmann).
- **Interações medicamentosas (17 registros):**
  - **Maior gravidade:** ácido nitroso (Major).
  - **Moderadas:** sulfassalazina e outros anestésicos locais (lidocaína tópica e oftálmica, benzocaína, cocaína tópica e nasal, tetracaína tópica e oftálmica, oxibuprocaína, cinchocaína).
  - **Menores:** laronidase, hialuronidase, doxorrubicina e doxorrubicina lipossomal.
- **Sinais de segurança da literatura:** metemoglobinemia, reações anafiláticas e não alérgicas (síndrome de Hoigné, com penicilina procaína) e dermatite alérgica de contato.
- As advertências e contraindicações da bula da ANVISA não estavam disponíveis; consulte a bula para informações de segurança completas.

## Conclusão e Próximos Passos

**Decisão: Hold**

**Justificativa:**
- A indicação com maior pontuação (metemoglobinemia) é, segundo a literatura, um efeito adverso da procaína, e não uma oportunidade terapêutica. Não há ensaios clínicos para nenhuma das indicações previstas.
- Apenas fibromialgia e tendinite merecem investigação como questões de pesquisa, para alívio sintomático da dor.

<!-- review:begin br-lic-20261106-procaine-1 -->

> **Correção de verificação (2026-11-06)**: Texto original: “Não há ensaios clínicos para nenhuma das indicações previstas, e os registros no Brasil estão todos cancelados.” Removido: a afirmação de que os registros estariam cancelados, vencidos ou inválidos não correspondia aos dados de registro (dados abertos de medicamentos da ANVISA, em 2026-11-06). Os números atualizados de registros estão no resumo rápido e nas informações de comercialização. Fonte: [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv).

<!-- review:end br-lic-20261106-procaine-1 -->

**Para prosseguir, é necessário:**
- Obter e analisar as advertências e contraindicações da bula na ANVISA (lacuna bloqueante para a triagem de segurança).
- Complementar os dados de mecanismo de ação (por exemplo, via DrugBank).
- Descartar formalmente a metemoglobinemia e indicações correlatas como alvos terapêuticos e tratá-las como alerta de segurança.
- Se houver interesse em dor musculoesquelética, revisar sistematicamente as evidências de infiltração de procaína e planejar ensaios randomizados modernos (injeção em pontos-gatilho ou anestésicos intravenosos), verificando o desenho do estudo de terapia neural de 2022.
- Avaliar a viabilidade regulatória.

<!-- review:begin br-lic-20261106-procaine-2 -->

> **Correção de verificação (2026-11-06)**: Texto original: “Avaliar a viabilidade regulatória, já que não há registro vigente no Brasil.” Removido: a afirmação de que os registros estariam cancelados, vencidos ou inválidos não correspondia aos dados de registro (dados abertos de medicamentos da ANVISA, em 2026-11-06). Os números atualizados de registros estão no resumo rápido e nas informações de comercialização. Fonte: [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv).

<!-- review:end br-lic-20261106-procaine-2 -->

<!-- review:begin log -->

## Registro de verificação

Abaixo está o registro de verificação desta página: afirmações conferidas com os dados oficiais de registro (dados abertos de medicamentos da ANVISA). As correções se limitam a fatos básicos; as previsões do modelo, os níveis de evidência e as conclusões não foram reescritos. A frase que dizia não haver dados sobre o mecanismo de ação foi substituída por um trecho da bula oficial ou da base de dados citada (com tradução não oficial).

| Data da verificação | Item | Ação | Fonte |
|------|------|------|------|
| 2026-11-06 | Removido: “e os registros no Brasil estão todos cancelados” | Corrigido (revisado em 2026-11-24; versão anterior guardada no registro) | [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-11-06 | Removido: “já que não há registro vigente no Brasil” | Corrigido (revisado em 2026-11-24; versão anterior guardada no registro) | [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-11-24 | “dos 4 registros encontrados, 4 têm licença válida” → “há registros com licença válida e registros cancelados (números atualizados no resumo rápido)” | Corrigido (revisado em 2026-11-24; versão anterior guardada no registro) | [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-12-01 | Frase “não há dados sobre o mecanismo de ação” substituída por trecho da base de dados ChEMBL | Frase sobre a falta de dados do mecanismo de ação substituída por um trecho com fonte | [ChEMBL CHEMBL1200841 (procaine hydrochloride): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1200841) |
| 2026-12-25 | Resumo dos fatos dos registros da ANVISA no Brasil (contagem sobre 7 registros vigentes) | Seção com fontes acrescentada | [ANVISA — dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |

<!-- review:end log -->

## Aviso de isenção de responsabilidade

Este conteúdo é apenas para fins de pesquisa e não constitui aconselhamento médico.
É necessária validação clínica antes de qualquer aplicação clínica.

---


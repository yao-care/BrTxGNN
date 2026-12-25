---
layout: default
title: Hidroxiureia
parent: Apenas Predição do Modelo (L5)
nav_order: 456
evidence_level: L5
indication_count: 6
drugbank_id: DB01005
monitor_inn: "Hydroxyurea"
predicted_indications: ["female breast carcinoma", "sickle cell-hemoglobin E disease syndrome", "cervical adenosarcoma", "colon mucinous adenocarcinoma", "rectum mucinous adenocarcinoma", "gallbladder mucinous adenocarcinoma"]
last_modified_at: 2026-12-22
description: "Hidroxiureia: nova indicação prevista, carcinoma de mama feminino (female breast carcinoma) (nível de evidência L5). No Brasil, registros na ANVISA: 16 (ativos: 8)"
---

# Hidroxiureia
{: .fs-9 }

Nível de evidência: **L5** | Indicações previstas: **6** 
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

## Hidroxiureia: carcinoma de mama feminino (female breast carcinoma)
{: .text-alpha }

## Resumo em Uma Frase

Hidroxiureia é um inibidor da ribonucleotídeo redutase, usado como antineoplásico e em doenças hematológicas.
O modelo TxGNN prevê que pode ser eficaz para **carcinoma de mama feminino (female breast carcinoma)**, mas atualmente **não há ensaios clínicos registrados** e as **18 publicações** reunidas são, em sua maioria, estudos pré-clínicos, mecanísticos ou indiretos.

## Visão Geral Rápida

| Item | Conteúdo |
|------|------|
| Indicação Original | Não consta nos dados locais |
| Nova Indicação Prevista | carcinoma de mama feminino (female breast carcinoma) |
| Pontuação de Previsão TxGNN | 0.9997 |
| Nível de Evidência | L5 |
| Situação no Mercado Brasileiro | Comercializado (registros ativos: 8 de 16) |
| Número de Registros | 16 (ativos: 8) |
| Decisão Recomendada | Hold |

## Por que Esta Previsão é Razoável?

Segundo a seção “Mechanism of Action” da bula aprovada pela FDA dos EUA (Prescribing Information) para Hidroxiureia (tradução não oficial): “O mecanismo preciso pelo qual a hidroxiureia produz seus efeitos citotóxicos e citorredutores não é conhecido. No entanto, vários estudos apoiam a hipótese de que a hidroxiureia causa uma inibição imediata da síntese de DNA ao atuar como inibidor da ribonucleotídeo redutase, sem interferir na síntese do ácido ribonucleico ou de proteínas.” Texto original em inglês: "The precise mechanism by which hydroxyurea produces its cytotoxic and cytoreductive effects is not known. However, various studies support the hypothesis that hydroxyurea causes an immediate inhibition of DNA synthesis by acting as a ribonucleotide reductase inhibitor, without interfering with the synthesis of ribonucleic acid or of protein." ([DailyMed: Xromi (hydroxyurea) prescribing information, Nova Laboratories, Ltd.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=4b37d336-86da-4363-aef1-34a7d3ba973b), versão de 2026-02-02; acessado em 2026-12-21). Segundo o conhecimento farmacológico geral, a hidroxiureia inibe a ribonucleotídeo redutase, reduz os estoques de desoxirribonucleotídeos (dNTPs) e induz estresse de replicação em células que estão se dividindo, especialmente na fase S.

No câncer de mama, o estresse de replicação e a dependência de vias de reparo do DNA são temas descritos na literatura (por exemplo, mutagênese por APOBEC3, via Chk1 e doença triplo-negativa). Isso torna a previsão mecanisticamente plausível, mas se trata de uma hipótese: os estudos disponíveis usam a hidroxiureia sobretudo como ferramenta experimental ou em combinações, não como tratamento testado de forma direta e isolada no câncer de mama.

## Evidências de Ensaios Clínicos

Atualmente não há ensaios clínicos relacionados registrados.

## Evidências da Literatura

Seleção dos itens mais próximos da hidroxiureia e do câncer de mama. Nenhum é um ensaio randomizado.

| PMID | Ano | Tipo | Periódico | Principais Achados |
|------|-----|------|------|---------|
| [7914447](https://pubmed.ncbi.nlm.nih.gov/7914447/) | 1994 | Estudo clínico de fase I/II | Bone Marrow Transplant | 26 mulheres com câncer de mama metastático em resposta receberam hidroxiureia (18 g/m²) somada a ciclofosfamida e tiotepa, com resgate de células-tronco autólogas, como quimioterapia de consolidação |
| [38211596](https://pubmed.ncbi.nlm.nih.gov/38211596/) | 2024 | Desenho in silico | Drug Research | Conjugados lipídicos de hidroxiureia propostos para aumentar a captação celular, com alvo na via PI3K/AKT/mTOR |
| [28837865](https://pubmed.ncbi.nlm.nih.gov/28837865/) | 2017 | Pré-clínico | DNA Repair | O ácido valproico sensibiliza células de câncer de mama à hidroxiureia ao inibir a via de reparo do DNA mediada por RPA2 |
| [30159181](https://pubmed.ncbi.nlm.nih.gov/30159181/) | 2018 | Relato de caso | Case Reports in Hematology | Paciente com câncer de mama e trombocitemia essencial, com desafios terapêuticos descritos |
| [7682153](https://pubmed.ncbi.nlm.nih.gov/7682153/) | 1993 | Fase I | Cancer | Infusões intravenosas prolongadas de hidroxiureia em cânceres avançados variados, para definir a duração máxima tolerável (não específico de mama) |
| [15064746](https://pubmed.ncbi.nlm.nih.gov/15064746/) | 2004 | Pré-clínico | Oncogene | O estresse genotóxico induzido por hidroxiureia levou à amplificação de centrossomos em linhagens de câncer de mama com checkpoint G1/S inativo |
| [25814515](https://pubmed.ncbi.nlm.nih.gov/25814515/) | 2015 | Pré-clínico | Molecular Pharmacology | Inibidor de ribonucleotídeo redutase COH29 inibe o reparo do DNA em células de mama com BRCA1 defeituoso; a hidroxiureia é citada como referência da classe |
| [28042876](https://pubmed.ncbi.nlm.nih.gov/28042876/) | 2017 | Pré-clínico | Acta Pharmacol Sin | Inibidor de Chk1 aumenta a radiossensibilidade do câncer de mama triplo-negativo; hidroxiureia não é o agente principal |
| [27634334](https://pubmed.ncbi.nlm.nih.gov/27634334/) | 2016 | Pré-clínico/mecanístico | Genome Biology | Estresse de replicação do DNA medeia a mutagênese por APOBEC3 no câncer de mama |
| [33631478](https://pubmed.ncbi.nlm.nih.gov/33631478/) | 2021 | Revisão | Pathol Res Pract | Papel de RNAs longos não codificantes no câncer de mama (sem foco no fármaco) |

<!-- review:begin br-lt-20261225-hidroxiureia-1 -->

## Ensaios clínicos registrados no Brasil

Esta tabela lista os ensaios clínicos intervencionais registrados no ClinicalTrials.gov que indicam Hidroxiureia como intervenção estudada e que têm pelo menos um centro de pesquisa no Brasil. Ela não é a mesma coisa que a seção “Evidências de Ensaios Clínicos” desta página: aquela seção trata dos ensaios das indicações previstas pelo modelo, sem filtro de país, enquanto esta tabela responde se o medicamento tem ensaios registrados no Brasil. Os títulos dos ensaios e os nomes dos centros são transcritos do registro e não foram traduzidos. O registro de um ensaio não é evidência de que o medicamento funcione para aquela indicação e não altera o nível de evidência nem a recomendação desta página.

| Número de registro | Título do ensaio | Fase | Situação | Participantes | Centro de pesquisa no Brasil | Período |
|------|------|------|------|------|------|------|
| [NCT01531387](https://clinicaltrials.gov/study/NCT01531387) | Sparing Conversion to Abnormal TCD (Transcranial Doppler) Elevation (SCATE) | Phase 3 | Terminated | 38 | Instituto Estadual de Hematologia Arthur de Siqueira Cavalcanti (HEMORIO) | 2012-05 – 2014-01 |
| [NCT03860844](https://clinicaltrials.gov/study/NCT03860844) | Isatuximab in Combination With Chemotherapy in Pediatric Patients With Relapsed/Refractory Acute Lymphoblastic Leukemia or Acute Myeloid Leukemia | Phase 2 | Terminated | 67 | Investigational Site Number :0760013 · Investigational Site Number :0760006 · Investigational Site Number :0760007 e mais 4 | 2019-08-06 – 2023-05-26 |
| [NCT03062501](https://clinicaltrials.gov/study/NCT03062501) | Hydroxyurea in the Emergency Room to Lessen Pain in Sickle Cell Crisis | Phase 2 | Unknown | 30 | Hemorio | 2016-11 – 2017-07 |

Fonte: ClinicalTrials.gov (filtro AREA[LocationCountry]Brazil AND AREA[StudyType]INTERVENTIONAL); 3 registros encontrados, 3 exibidos, em ordem de fase e número de participantes. Consultado em 2026-12-25.

<!-- review:end br-lt-20261225-hidroxiureia-1 -->

## Informações de Comercialização no Brasil

<!-- licenses:begin -->

| Registro | Produto | Empresa detentora | Situação |
|------|------|------|------|
| 102351214 | TEPEV | EMS S/A | Ativo |
| 102351219 | HIDROXIUREIA | EMS S/A | Ativo |
| 102351415 | TEPEV FF | EMS S/A | Ativo |
| 102980573 | LEUX | CRISTÁLIA PRODUTOS QUÍMICOS FARMACÊUTICOS LTDA. | Ativo |
| 104070105 | HIDROXIURÉIA | INSTITUTO VITAL BRAZIL S/A | Ativo |
| 116370190 | HIDROXIUREIA | BLAU FARMACÊUTICA S.A. | Ativo |
| 116370229 | HIXU | BLAU FARMACÊUTICA S.A. | Ativo |
| 194530001 | SIKLOS | MASTERS SPECIALITY PHARMA LTDA | Ativo |
| 101800093 | HYDREA | BRISTOL-MYERS SQUIBB FARMACÊUTICA LTDA | Cancelado |
| 103700189 | HIDROXIUREIA | LABORATÓRIO TEUTO BRASILEIRO S/A | Cancelado |
| 112330054 | HIDROXIURÉIA | LABORATORIO QUIMICO FARMACEUTICO DA AERONAUTICA | Cancelado |
| 121170126 | ASTADREX | ASTA MÉDICA LTDA | Cancelado |
| 122050018 | DROXIUREIA | LABORATORIO ENILA IND. E COM. DE PROD. QUIM. E FAR | Cancelado |
| 123610031 | HYDRINE | UCB BIOPHARMA LTDA. | Cancelado |
| 126030039 | OXERON | ÍTACA LABORATÓRIOS LTDA | Cancelado |
| 150820031 | ASTADREX | ASTA MÉDICA-ONCOLOGIA LTDA | Cancelado |

<!-- licenses:end -->

Há 16 registros no total, dos quais 8 válidos e 8 cancelados; a tabela mostra apenas 5 dos registros válidos.

## Citotoxicidade

| Item | Conteúdo |
|------|------|
| Classificação de Citotoxicidade | Citotóxico convencional (antimetabólito, inibidor da ribonucleotídeo redutase) |
| Risco de Mielossupressão | Alto (a mielossupressão é a toxicidade limitante de dose conhecida da classe) |
| Classificação de Emetogenicidade | Baixa |
| Itens de Monitoramento | Hemograma completo com diferencial, função hepática e renal |
| Proteção no Manuseio | Seguir os regulamentos de manuseio de citotóxicos |

Consulte as advertências e precauções na bula para confirmação desses dados.

<!-- review:begin br-lf-20261225-hidroxiureia-1 -->

## Resumo dos fatos dos registros no Brasil

Esta tabela é gerada pelo programa a partir dos dados abertos de medicamentos da ANVISA usados neste relatório. Os dados de Hidroxiureia têm 16 registros: 8 vigente(s) e 8 cancelado(s). Os números da tabela contam apenas os registros vigentes, e o texto da coluna de itens é transcrito da ANVISA, sem tradução.

| Categoria | Item (como consta na ANVISA) | Registros vigentes |
|------|------|------|
| Classe terapêutica | ANTINEOPLASICO | 3 |
| Classe terapêutica | OUTROS ANTINEOPLASICOS | 3 |
| Classe terapêutica | ANTIANEMICOS | 1 |
| Classe terapêutica | AGENTES ANTINEOPLÁSICOS | 1 |
| Categoria regulatória | Similar | 3 |
| Categoria regulatória | Genérico | 3 |
| Categoria regulatória | Novo | 2 |
| Composição | Monofármaco | 8 |
| Empresa detentora | 57507378000365 - EMS S/A | 3 |
| Empresa detentora | 58430828000160 - BLAU FARMACÊUTICA S.A. | 2 |
| Empresa detentora | 44734671000151 - CRISTÁLIA PRODUTOS QUÍMICOS FARMACÊUTICOS LTDA. | 1 |
| Empresa detentora | 30064034000100 - INSTITUTO VITAL BRAZIL S/A | 1 |
| Empresa detentora | 14821008000123 - MASTERS SPECIALITY PHARMA LTDA | 1 |

Fonte: dados abertos de medicamentos da ANVISA, conforme os dados usados neste relatório; contagem sobre 8 registros vigentes. O programa recalcula esta tabela sempre que os dados de registro mudam. Consultado em 2026-12-25.

<!-- review:end br-lf-20261225-hidroxiureia-1 -->

## Considerações de Segurança

Consulte a bula para informações de segurança.

## Conclusão e Próximos Passos

**Decisão: Hold**

**Justificativa:**
Nenhum estudo citado avalia diretamente a hidroxiureia como tratamento do carcinoma de mama feminino com desfecho de eficácia: há apenas estudos pré-clínicos, mecanísticos, um relato de caso e um estudo antigo de combinação. Por isso o nível de evidência é L5, e a previsão do modelo permanece uma hipótese de pesquisa.

**Para prosseguir, é necessário:**
- Dados de mecanismo de ação a partir de fonte oficial (por exemplo, DrugBank)
- Advertências e contraindicações extraídas da bula na ANVISA, hoje não disponíveis
- Estudos pré-clínicos dirigidos a subtipos de câncer de mama (por exemplo, triplo-negativo ou com defeito de reparo do DNA) e, se positivos, ensaios clínicos de fase 2 desenhados para a indicação
- Comparação com as terapias já estabelecidas para câncer de mama

<!-- review:begin log -->

## Registro de verificação

Abaixo está o registro de verificação desta página: afirmações conferidas com os dados oficiais de registro (dados abertos de medicamentos da ANVISA). As correções se limitam a fatos básicos; as previsões do modelo, os níveis de evidência e as conclusões não foram reescritos. A frase que dizia não haver dados sobre o mecanismo de ação foi substituída por um trecho da bula oficial ou da base de dados citada (com tradução não oficial).

| Data da verificação | Item | Ação | Fonte |
|------|------|------|------|
| 2026-12-21 | Frase “não há dados sobre o mecanismo de ação” substituída por trecho da bula dos EUA | Frase sobre a falta de dados do mecanismo de ação substituída por um trecho com fonte | [DailyMed: Xromi (hydroxyurea) prescribing information, Nova Laboratories, Ltd.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=4b37d336-86da-4363-aef1-34a7d3ba973b) |
| 2026-12-25 | Resumo dos fatos dos registros da ANVISA no Brasil (contagem sobre 8 registros vigentes) | Seção com fontes acrescentada | [ANVISA — dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-12-25 | Ensaios registrados no Brasil: 3 (selecionados no ClinicalTrials.gov pelo país do centro de pesquisa) | Seção com fontes acrescentada | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Aviso de isenção de responsabilidade

Este conteúdo é apenas para fins de pesquisa e não constitui aconselhamento médico.
É necessária validação clínica antes de qualquer aplicação clínica.

---


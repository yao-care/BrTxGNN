---
layout: default
title: Allopurinol
parent: Apenas Predição do Modelo (L5)
nav_order: 40
evidence_level: L5
indication_count: 10
monitor_inn: "Allopurinol"
predicted_indications: ["hepatic porphyria", "idiopathic copper-associated cirrhosis", "hepatoportal sclerosis", "hepatopulmonary syndrome", "early-onset familial noncirrhotic portal hypertension", "primitive portal vein thrombosis", "disorder of phenylalanine metabolism", "immune-mediated necrotizing myopathy", "antisynthetase syndrome", "inflammatory myopathy with abundant macrophages"]
last_modified_at: 2026-11-20
description: "Allopurinol: nova indicação prevista, Porfiria hepática (hepatic porphyria) (nível de evidência L5). Indicação original: Antigotosos (gota)"
---

# Allopurinol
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

## Alopurinol: Da gota à porfiria hepática
{: .text-alpha }

## Resumo em Uma Frase

Alopurinol é um inibidor da xantina oxidase, registrado no Brasil na categoria de antigotosos, ou seja, usado originalmente no tratamento da gota.
O modelo TxGNN prevê que ele pode ser eficaz para **porfiria hepática (hepatic porphyria)**, mas atualmente há **0 ensaios clínicos** e apenas **2 publicações** relacionadas ao tema geral, sem nenhum estudo que teste o alopurinol nessa doença.

---

## Visão Geral Rápida

| Item | Conteúdo |
|------|------|
| Indicação Original | Antigotosos (gota) |
| Nova Indicação Prevista | Porfiria hepática (hepatic porphyria) |
| Pontuação de Previsão TxGNN | 0,9995 |
| Nível de Evidência | L5 |
| Situação no Mercado Brasileiro | Comercializado (registros ativos: 5 de 22) |
| Número de Registros | 22 (ativos: 5) |
| Decisão Recomendada | Hold |

---

## Por que Esta Previsão é Razoável?

Segundo a seção “Mechanism of Action” da bula aprovada pela FDA dos EUA (Prescribing Information) para Allopurinol (tradução não oficial): “O alopurinol é um análogo estrutural da base purínica natural hipoxantina. O alopurinol e seu metabólito oxipurinol inibem a xantina oxidase, a enzima responsável pela conversão da hipoxantina em xantina e da xantina em ácido úrico, o produto final do metabolismo das purinas em humanos.” Texto original em inglês: "Allopurinol is a structural analogue of the natural purine base, hypoxanthine. Allopurinol and its oxypurinol metabolite inhibitor xanthine oxidase, the enzyme responsible for the conversion of hypoxanthine to xanthine and of xanthine to uric acid, the end product of purine metabolism in humans." ([DailyMed: Aloprim (allopurinol) prescribing information, Mylan Institutional LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=10cc918f-aa44-415b-932d-2404695ac449), versão de 2022-02-18; acessado em 2026-11-19). Segundo informações conhecidas, o alopurinol inibe a xantina oxidase, enzima da via de degradação das purinas, reduzindo a produção de ácido úrico. É essa ação que sustenta seu uso na gota.

A ligação com a porfiria hepática é incerta. As crises de porfiria aguda são impulsionadas pela indução da enzima ALAS1, que controla a síntese do heme no fígado. Um fármaco que altere os estoques hepáticos de heme poderia, em teoria, ser relevante, mas também prejudicial; a direção do efeito não está definida. Os dados compilados não demonstram que o alopurinol tenha essa ação, e a pontuação alta do modelo, por si só, não constitui evidência.

---

## Evidências de Ensaios Clínicos

Atualmente não há ensaios clínicos relacionados registrados.

---

## Evidências da Literatura

Nenhuma das publicações abaixo testa o alopurinol em pacientes com porfiria; são estudos sobre o tema em geral.

| PMID | Ano | Tipo | Periódico | Principais Achados |
|------|-----|------|------|---------|
| [31443750](https://pubmed.ncbi.nlm.nih.gov/31443750/) | 2019 | Revisão (hipótese) | Medical Hypotheses | Propõe tratar porfirias hepáticas agudas por meio do controle metabólico da ALAS1, com triptofano ou inibição do uso de heme pela triptofano 2,3-dioxigenase. |
| [1567472](https://pubmed.ncbi.nlm.nih.gov/1567472/) | 1992 | Pré-clínico (animal) | Biochemical Pharmacology | Em ratos, a carbamazepina em dose baixa alterou o metabolismo do heme hepático, em linha com o mecanismo pelo qual agrava porfirias. |

---

<!-- review:begin br-lt-20261225-allopurinol-1 -->

## Ensaios clínicos registrados no Brasil

Esta tabela lista os ensaios clínicos intervencionais registrados no ClinicalTrials.gov que indicam Allopurinol como intervenção estudada e que têm pelo menos um centro de pesquisa no Brasil. Ela não é a mesma coisa que a seção “Evidências de Ensaios Clínicos” desta página: aquela seção trata dos ensaios das indicações previstas pelo modelo, sem filtro de país, enquanto esta tabela responde se o medicamento tem ensaios registrados no Brasil. Os títulos dos ensaios e os nomes dos centros são transcritos do registro e não foram traduzidos. O registro de um ensaio não é evidência de que o medicamento funcione para aquela indicação e não altera o nível de evidência nem a recomendação desta página.

| Número de registro | Título do ensaio | Fase | Situação | Participantes | Centro de pesquisa no Brasil | Período |
|------|------|------|------|------|------|------|
| [NCT00560079](https://clinicaltrials.gov/study/NCT00560079) | Efficacy of Allopurinol and Dypiridamole in Acute Mania | Phase 4 | Completed | 180 | Hospital Espirita de Porto Alegre | 2003-11 – 2006-04 |
| [NCT05586971](https://clinicaltrials.gov/study/NCT05586971) | Tigulixostat, Phase 3 Study, Allopurinol Controlled in Gout Patients | Phase 3 | Completed | 2202 | Santa Casa de Misericórdia de Belo Horizonte · CETI - Centro de Estudos em Terapias Inovadoras · EDUMED - Educação em Saúde S/S Ltda e mais 5 | 2023-03-30 – 2025-05-06 |
| [NCT04368819](https://clinicaltrials.gov/study/NCT04368819) | Allopurinol in Patients With Refractory Angina to Improve Ischemic Symptoms | Phase 2/3 | Unknown | 40 | Heart Institute | 2021-03-03 – 2021-12-31 |
| [NCT05601271](https://clinicaltrials.gov/study/NCT05601271) | Effect of Allopurinol on Markers of Mineral and Bone Metabolism | N/A | Completed | 50 | Hospital das Clinicas HCFMUSP | 2021-03-01 – 2025-03-01 |
| [NCT03272425](https://clinicaltrials.gov/study/NCT03272425) | Lesinurad/Allopurinol 200/300 Fixed-Dose Combination (FDC) Tablets Bioequivalence. | Phase 1 | Completed | 32 | CAEP - Centro Avançado de Estudos e Pesquisas Ltda. | 2017-08-14 – 2017-10-04 |

Fonte: ClinicalTrials.gov (filtro AREA[LocationCountry]Brazil AND AREA[StudyType]INTERVENTIONAL); 5 registros encontrados, 5 exibidos, em ordem de fase e número de participantes. Consultado em 2026-12-25.

<!-- review:end br-lt-20261225-allopurinol-1 -->

## Informações de Comercialização no Brasil

<!-- licenses:begin -->

| Registro | Produto | Empresa detentora | Situação |
|------|------|------|------|
| 100470331 | ALOPURINOL | SANDOZ DO BRASIL INDÚSTRIA FARMACÊUTICA LTDA | Ativo |
| 100681154 | ALOPURINOL | NOVARTIS BIOCIENCIAS S.A | Ativo |
| 125680191 | ALOPURINOL | PRATI DONADUZZI & CIA LTDA | Ativo |
| 137640122 | ZYLORIC | ASPEN PHARMA INDÚSTRIA FARMACÊUTICA LTDA | Ativo |
| 183260035 | ALOPURINOL | SANOFI MEDLEY FARMACÊUTICA LTDA. | Ativo |
| 100250078 | ZYLORIC | GLAXO WELLCOME S/A | Cancelado |
| 100470469 | ZOPRINOL | SANDOZ DO BRASIL INDÚSTRIA FARMACÊUTICA LTDA | Cancelado |
| 100470614 | URIC | SANDOZ DO BRASIL INDÚSTRIA FARMACÊUTICA LTDA | Cancelado |
| 101070204 | ZYLORIC | GLAXOSMITHKLINE BRASIL LTDA | Cancelado |
| 101180160 | ZILOPUR | APSEN FARMACEUTICA S/A | Cancelado |
| 101810569 | ALOPURINOL | MEDLEY INDÚSTRIA FARMACÊUTICA LTDA | Cancelado |
| 101910292 | PURINOL | THERASKIN FARMACEUTICA LTDA. | Cancelado |
| 102350520 | ALOPURINOL | EMS S/A | Cancelado |
| 104041950 | ALOZIC | LUPER INDÚSTRIA FARMACÊUTICA LTDA | Cancelado |
| 104450127 | LABOPURINOL | LABORATORIO SINTERAPICO INDUSTRIAL FTCO LTDA | Cancelado |
| 105830783 | ALOPURINOL | GERMED FARMACEUTICA LTDA | Cancelado |
| 106240099 | ALOPURIMILIUM | INDÚSTRIA FARMACÊUTICA MILIAN LTDA | Cancelado |
| 107140114 | LOPURAX | SANVAL COMERCIO E INDUSTRIA LTDA | Cancelado |
| 109740087 | XANTUR | BIOLAB SANUS FARMACÊUTICA LTDA | Cancelado |
| 110630040 | FAR- MAGUINHOS -ALOPURINOL | FUNDAÇÃO OSWALDO CRUZ | Cancelado |
| 146680014 | ALOPURINOL | APOTEX DO BRASIL LTDA | Cancelado |
| 167730406 | ALOPURINOL | LEGRAND PHARMA INDÚSTRIA FARMACÊUTICA LTDA | Cancelado |

<!-- licenses:end -->

---

<!-- review:begin br-lf-20261225-allopurinol-1 -->

## Resumo dos fatos dos registros no Brasil

Esta tabela é gerada pelo programa a partir dos dados abertos de medicamentos da ANVISA usados neste relatório. Os dados de Allopurinol têm 22 registros: 5 vigente(s) e 17 cancelado(s). Os números da tabela contam apenas os registros vigentes, e o texto da coluna de itens é transcrito da ANVISA, sem tradução.

| Categoria | Item (como consta na ANVISA) | Registros vigentes |
|------|------|------|
| Classe terapêutica | ANTIGOTOSOS | 4 |
| Categoria regulatória | Genérico | 4 |
| Categoria regulatória | Novo | 1 |
| Composição | Monofármaco | 5 |
| Empresa detentora | 61286647000116 - SANDOZ DO BRASIL INDÚSTRIA FARMACÊUTICA LTDA | 1 |
| Empresa detentora | 56994502000130 - NOVARTIS BIOCIENCIAS S.A | 1 |
| Empresa detentora | 73856593000166 - PRATI DONADUZZI & CIA LTDA | 1 |
| Empresa detentora | 02433631000120 - ASPEN PHARMA INDÚSTRIA FARMACÊUTICA LTDA | 1 |
| Empresa detentora | 10588595001092 - SANOFI MEDLEY FARMACÊUTICA LTDA. | 1 |

Fonte: dados abertos de medicamentos da ANVISA, conforme os dados usados neste relatório; contagem sobre 5 registros vigentes. O programa recalcula esta tabela sempre que os dados de registro mudam. Consultado em 2026-12-25.

<!-- review:end br-lf-20261225-allopurinol-1 -->

## Considerações de Segurança

- **Contraindicações e condições de risco registradas no grafo de conhecimento** (relações do grafo, não texto de bula): doença hepática, doença da vesícula biliar, função renal comprometida, vasculite de hipersensibilidade, angeíte leucocitoclástica cutânea, vasculite cutânea alérgica e doença anti-membrana basal glomerular.
- **Interações Medicamentosas**: foram identificadas 100 interações no total. As de nível moderado incluem hidróxido de alumínio, atapulgita, caulim, magaldrato e sucralfato. Amoxicilina e clorpropamida são de nível leve. Há ainda interações de nível não classificado, como calcitriol, vitamina A, pantoprazol, glimepirida, mesalazina, doxiciclina, clotrimazol, acarbose, morfina, metformina, omeprazol, rosiglitazona e palonosetrona.

Consulte a bula para as advertências e contraindicações oficiais, que não estavam disponíveis nos dados compilados.

---

## Conclusão e Próximos Passos

**Decisão: Hold**

**Justificativa:**
- A previsão baseia-se apenas no modelo (nível L5): não há ensaios clínicos nem estudos que avaliem o alopurinol na porfiria hepática. Além disso, a perturbação do metabolismo do heme poderia agravar a doença.

**Para prosseguir, é necessário:**
- Obter a bula da ANVISA e analisar advertências e contraindicações, lacuna que impede a triagem de segurança.
- Levantar dados de mecanismo de ação e investigar o efeito do alopurinol sobre o heme hepático e a ALAS1.
- Realizar estudos pré-clínicos que mostrem a direção do efeito (benefício ou agravamento) antes de qualquer estudo clínico.
- Verificar se a pontuação alta é específica da doença ou se reflete semelhanças que o modelo TxGNN (deep learning) aprendeu entre doenças relacionadas, e não evidência biológica, já que várias outras doenças hepáticas têm pontuações praticamente idênticas.

<!-- review:begin log -->

## Registro de verificação

Abaixo está o registro de verificação desta página: afirmações conferidas com os dados oficiais de registro (dados abertos de medicamentos da ANVISA). As correções se limitam a fatos básicos; as previsões do modelo, os níveis de evidência e as conclusões não foram reescritos. A frase que dizia não haver dados sobre o mecanismo de ação foi substituída por um trecho da bula oficial ou da base de dados citada (com tradução não oficial).

| Data da verificação | Item | Ação | Fonte |
|------|------|------|------|
| 2026-11-19 | Frase “não há dados sobre o mecanismo de ação” substituída por trecho da bula dos EUA | Frase sobre a falta de dados do mecanismo de ação substituída por um trecho com fonte | [DailyMed: Aloprim (allopurinol) prescribing information, Mylan Institutional LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=10cc918f-aa44-415b-932d-2404695ac449) |
| 2026-12-25 | Resumo dos fatos dos registros da ANVISA no Brasil (contagem sobre 5 registros vigentes) | Seção com fontes acrescentada | [ANVISA — dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-12-25 | Ensaios registrados no Brasil: 5 (selecionados no ClinicalTrials.gov pelo país do centro de pesquisa) | Seção com fontes acrescentada | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Aviso de isenção de responsabilidade

Este conteúdo é apenas para fins de pesquisa e não constitui aconselhamento médico.
É necessária validação clínica antes de qualquer aplicação clínica.

---


---
layout: default
title: Mannitol
parent: Apenas Predição do Modelo (L5)
nav_order: 434
evidence_level: L5
indication_count: 9
last_modified_at: 2026-11-24
description: "Mannitol: nova indicação prevista, Síndrome nefrogênica de antidiurese inapropriada (nephrogenic syndrom… (nível de evidência L5). Indicação original: Reposição hidroeletrolítica e alimentação parent…"
monitor_inn: "Mannitol"
predicted_indications: ["nephrogenic syndrome of inappropriate antidiuresis", "acute pulmonary heart disease", "exercise-induced malignant hyperthermia", "familial periodic paralysis", "hypokalemic periodic paralysis", "congenital multicore myopathy with external ophthalmoplegia", "moderate multiminicore disease with hand involvement", "nephrogenic diabetes insipidus", "central core myopathy"]
---

# Mannitol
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

## Manitol: Do uso como diurético osmótico à síndrome nefrogênica de antidiurese inapropriada
{: .text-alpha }

## Resumo em Uma Frase

Manitol é um diurético osmótico, registrado no Brasil principalmente como diurético e para reposição hidroeletrolítica e alimentação parenteral.
O modelo TxGNN prevê que ele possa ser eficaz para a **síndrome nefrogênica de antidiurese inapropriada (nephrogenic syndrome of inappropriate antidiuresis, NSIAD)**,
mas hoje há **0 ensaios clínicos** e apenas **1 publicação** (uma revisão geral sobre hiponatremia, sem evidência específica do fármaco) ligada a esta direção.

## Visão Geral Rápida

| Item | Conteúdo |
|------|------|
| Indicação Original | Reposição hidroeletrolítica e alimentação parenteral |
| Nova Indicação Prevista | Síndrome nefrogênica de antidiurese inapropriada (nephrogenic syndrome of inappropriate antidiuresis) |
| Pontuação de Previsão TxGNN | 0,9997 |
| Nível de Evidência | L5 |
| Situação no Mercado Brasileiro | Comercializado (registros ativos: 21 de 42) |
| Número de Registros | 42 (ativos: 21) |
| Decisão Recomendada | Hold |

## Por que Esta Previsão é Razoável?

Segundo a seção “Mechanism of Action” da bula aprovada pela FDA dos EUA (Prescribing Information) para Mannitol (tradução não oficial): “O manitol, quando administrado por via intravenosa, exerce seu efeito diurético osmótico como um soluto de tamanho molecular relativamente pequeno, ficando em grande parte confinado ao espaço extracelular. O manitol dificulta a reabsorção tubular de água e aumenta a excreção de sódio e cloreto ao elevar a osmolaridade do filtrado glomerular.” Texto original em inglês: "Mannitol, when administered intravenously, exerts its osmotic diuretic effect as a solute of relatively small molecular size being largely confined to the extracellular space. Mannitol hinders tubular reabsorption of water and enhances excretion of sodium and chloride by elevating the osmolarity of the glomerular filtrate." ([DailyMed: Osmitrol (mannitol) prescribing information, Baxter Healthcare Company](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=0d914965-7001-45cb-ba51-d7c5964b05bc), versão de 2025-08-26; acessado em 2026-11-19). Segundo informações conhecidas, o manitol é um diurético osmótico: ele é filtrado pelos rins e não é reabsorvido, arrastando água para a urina. Por isso, existe um vínculo teórico com a excreção de água.

A NSIAD, porém, é causada por mutação de ganho de função no receptor V2 da vasopressina (AVPR2), que mantém os rins retendo água de forma inadequada, com hiponatremia. A diurese osmótica não é um tratamento estabelecido para essa causa. Além disso, o manitol pode piorar a hiponatremia por deslocamentos osmóticos de água.

A pontuação alta do modelo, portanto, não é sustentada por plausibilidade mecanística clara. A única publicação encontrada é uma revisão geral sobre armadilhas na avaliação da hiponatremia, que não traz evidência específica sobre o manitol.

## Evidências de Ensaios Clínicos

Atualmente não há ensaios clínicos relacionados registrados.

## Evidências da Literatura

| PMID | Ano | Tipo | Periódico | Principais Achados |
|------|-----|------|------|---------|
| [26706473](https://pubmed.ncbi.nlm.nih.gov/26706473/) | 2016 | Revisão | European Journal of Internal Medicine | Descreve as dez armadilhas mais comuns na avaliação de pacientes com hiponatremia e os riscos de tratamento inadequado (sub ou, sobretudo, supertratamento). Não é evidência específica do manitol. |

<!-- review:begin br-lt-20261225-mannitol-1 -->

## Ensaios clínicos registrados no Brasil

Esta tabela lista os ensaios clínicos intervencionais registrados no ClinicalTrials.gov que indicam Mannitol como intervenção estudada e que têm pelo menos um centro de pesquisa no Brasil. Ela não é a mesma coisa que a seção “Evidências de Ensaios Clínicos” desta página: aquela seção trata dos ensaios das indicações previstas pelo modelo, sem filtro de país, enquanto esta tabela responde se o medicamento tem ensaios registrados no Brasil. Os títulos dos ensaios e os nomes dos centros são transcritos do registro e não foram traduzidos. O registro de um ensaio não é evidência de que o medicamento funcione para aquela indicação e não altera o nível de evidência nem a recomendação desta página.

| Número de registro | Título do ensaio | Fase | Situação | Participantes | Centro de pesquisa no Brasil | Período |
|------|------|------|------|------|------|------|
| [NCT02386449](https://clinicaltrials.gov/study/NCT02386449) | A Study Comparing Picoprep With Mannitol and Bisacodyl for Colon Cleansing in Preparation for Colonoscopy | Phase 4 | Completed | 184 | Hospital das Clínicas da Faculdade de Medicina da Universidade de São Paulo (there may be other sites in this country) | 2015-02 – 2015-12 |
| [NCT00677664](https://clinicaltrials.gov/study/NCT00677664) | Effects of Copaxone in the Retinal Function in Diabetic Patients After Panphotocoagulation | Phase 4 | Unknown | 30 | Federal University of Sao Paulo | 2006-07 – 2008-09 |

Fonte: ClinicalTrials.gov (filtro AREA[LocationCountry]Brazil AND AREA[StudyType]INTERVENTIONAL); 2 registros encontrados, 2 exibidos, em ordem de fase e número de participantes. Consultado em 2026-12-25.

<!-- review:end br-lt-20261225-mannitol-1 -->

## Informações de Comercialização no Brasil

Principais registros:

<!-- review:begin br-lic-20261106-mannitol-2 -->

> **Correção de verificação (2026-11-24)**: Texto original: “Há 20 registros válidos. Principais registros (máximo de 5):” Removido: a frase descrevia quantos registros a tabela antiga mostrava; a tabela de registros desta seção agora é gerada por programa a partir dos dados abertos de medicamentos da ANVISA (os ativos primeiro), e os números atualizados estão no resumo rápido. Fonte: [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv).

<!-- review:end br-lic-20261106-mannitol-2 -->

<!-- licenses:begin -->

| Registro | Produto | Empresa detentora | Situação |
|------|------|------|------|
| 100410052 | PURISOLE SM | FRESENIUS KABI BRASIL LTDA | Ativo |
| 100410122 | MANITOL 20% | FRESENIUS KABI BRASIL LTDA | Ativo |
| 100850042 | SOLUCÃO DE MANITOL 20% | LABORATORIOS B. BRAUN S/A | Ativo |
| 102980534 | SOLUÇÃO DE MANITOL 20% | CRISTÁLIA PRODUTOS QUÍMICOS FARMACÊUTICOS LTDA. | Ativo |
| 103110071 | MANITOL 20% | HALEX ISTAR INDÚSTRIA FARMACÊUTICA SA | Ativo |
| 103110175 | SORBITOL + MANITOL | HALEX ISTAR INDÚSTRIA FARMACÊUTICA SA | Ativo |
| 103460011 | MANITOL BEKER | BEKER PRODUTOS FÁRMACO HOSPITALARES LTDA | Ativo |
| 103870054 | HYPOFARMA MANITOL 20% | HYPOFARMA - INSTITUTO DE HYPODERMIA E FARMÁCIA LTD | Ativo |
| 104910012 | JP MANITOL | JP INDUSTRIA FARMACEUTICA S/A | Ativo |
| 104910067 | MANITOL 3% | JP INDUSTRIA FARMACEUTICA S/A | Ativo |
| 105730366 | LEVOID | ACHÉ LABORATÓRIOS FARMACÊUTICOS S.A | Ativo |
| 106830090 | MANITOL BAXTER | BAXTER HOSPITALAR LTDA | Ativo |
| 110850037 | MANITOL FARMACE | FARMACE INDÚSTRIA QUÍMICO-FARMACÊUTICA CEARENSE LT | Ativo |
| 111200002 | MANITOL A 20 % BASA | BASAL INDUSTRIA FARMACEUTICA LTDA | Ativo |
| 117720008 | SOLUCAO DE MANITOL EQUIPLEX | EQUIPLEX INDÚSTRIA FARMACÊUTICA LTDA | Ativo |
| 117720027 | MANITOL | EQUIPLEX INDÚSTRIA FARMACÊUTICA LTDA | Ativo |
| 125760032 | PORTEBRO | UNITED MEDICAL LTDA | Ativo |
| 126800003 | MANITOL 20% | COPERMED COMERCIAL IMPORTADORA LTDA | Ativo |
| 162300005 | MANITOL | BDN TRADING LTDA | Ativo |
| 174650019 | MANITOL | FARMA VISION IMPORTAÇÃO E EXPORTAÇÃO DE MEDICAMENT | Ativo |
| 182650004 | MANITOL 20% | AURANTIS INDUSTRIA FARMACÊUTICA LTDA | Ativo |
| 100410012 | FRESENITOL | FRESENIUS KABI BRASIL LTDA | Cancelado |
| 100410121 | ENDONITOL | FRESENIUS KABI BRASIL LTDA | Cancelado |
| 100431045 | MANITOL 20% | EUROFARMA LABORATORIOS S.A. | Cancelado |
| 100470263 | ENAPROTEC | SANDOZ DO BRASIL INDÚSTRIA FARMACÊUTICA LTDA | Cancelado |
| 100630245 | MANITOL 20% | INSTITUTO BIOCHIMICO INDÚSTRIA FARMACÊUTICA LTDA | Cancelado |
| 100730012 | SOLUÇÃO INJETÁVEL MANITOL 20% | INDÚSTRIA FARMACÊUTICA TEXON LTDA | Cancelado |
| 100850077 | SOLUÇÃO DE SORBITOL E MANITOL COMPOSTA | LABORATORIOS B. BRAUN S/A | Cancelado |
| 100850108 | MANITOL | LABORATORIOS B. BRAUN S/A | Cancelado |
| 101390012 | SOLUCAO DE MANITOL 20% | LABORATÓRIO SANOBIOL LTDA | Cancelado |

A tabela mostra até 30 registros (os ativos primeiro), de 42 registros nos dados. A lista completa está na consulta de medicamentos da ANVISA (https://consultas.anvisa.gov.br/#/medicamentos/).

<!-- licenses:end -->

<!-- review:begin br-lf-20261225-mannitol-1 -->

## Resumo dos fatos dos registros no Brasil

Esta tabela é gerada pelo programa a partir dos dados abertos de medicamentos da ANVISA usados neste relatório. Os dados de Mannitol têm 42 registros: 21 vigente(s) e 21 cancelado(s). Os números da tabela contam apenas os registros vigentes, e o texto da coluna de itens é transcrito da ANVISA, sem tradução.

| Categoria | Item (como consta na ANVISA) | Registros vigentes |
|------|------|------|
| Classe terapêutica | DIURETICOS SIMPLES | 10 |
| Classe terapêutica | DIURETICOS | 4 |
| Classe terapêutica | PRODUTOS PARA PROCEDIMENTOS ESPECIALIZADOS | 2 |
| Classe terapêutica | PRODUTOS PARA VIAS URINARIAS | 1 |
| Classe terapêutica | HORMONIOS TIREOIDEANOS SIMPLES OU ASSOCIADOS ENTRE SI | 1 |
| Classe terapêutica | DIURETICOS OSMOTICO | 1 |
| Classe terapêutica | mais 2 itens | 2 |
| Categoria regulatória | Específico | 19 |
| Categoria regulatória | Novo | 2 |
| Composição | Monofármaco | 18 |
| Composição | Associação | 3 |
| Empresa detentora | 49324221000104 - FRESENIUS KABI BRASIL LTDA | 2 |
| Empresa detentora | 01571702000198 - HALEX ISTAR INDÚSTRIA FARMACÊUTICA SA | 2 |
| Empresa detentora | 55972087000150 - JP INDUSTRIA FARMACEUTICA S/A | 2 |
| Empresa detentora | 01784792000103 - EQUIPLEX INDÚSTRIA FARMACÊUTICA LTDA | 2 |
| Empresa detentora | 31673254000102 - LABORATORIOS B. BRAUN S/A | 1 |
| Empresa detentora | mais 12 itens | 12 |

Fonte: dados abertos de medicamentos da ANVISA, conforme os dados usados neste relatório; contagem sobre 21 registros vigentes. O programa recalcula esta tabela sempre que os dados de registro mudam. Consultado em 2026-12-25.

<!-- review:end br-lf-20261225-mannitol-1 -->

## Considerações de Segurança

- **Contraindicações (previstas pelo grafo de conhecimento do TxGNN, não extraídas de bula):** insuficiência hepática, doença hepática, encefalopatia/coma hepático, anúria, função renal prejudicada, edema pulmonar, hemorragia intracraniana, trombocitopenia, neutropenia, agranulocitose, anemias, porfirias, doenças da vesícula biliar, apneia do sono e transtornos relacionados ao uso de substâncias, entre outras.
- **Interações medicamentosas:** foram identificadas 100 interações no total. Entre as exibidas, a de nível **grave (Major)** é com **amicacina**. Interações de nível moderado incluem lamivudina, formoterol, salbutamol, amifostina, benazepril, captopril, carbamazepina, cisatracúrio, citalopram, canagliflozina, dapagliflozina, desvenlafaxina, bisacodil, ácido picossulfúrico, polietilenoglicol com eletrólitos, ácido iotalâmico e diatrizoato. A interação com doxiciclina é de nível leve.
- **Considerações específicas da indicação prevista:** a literatura aponta risco de sobrecarga de volume e edema pulmonar com manitol, e o fármaco poderia piorar a hiponatremia por deslocamento osmótico de água.

Consulte a bula para as advertências e contraindicações oficiais, pois não estão disponíveis nos dados compilados.

## Conclusão e Próximos Passos

**Decisão: Hold**

**Justificativa:**
A previsão se baseia apenas na pontuação do modelo (nível L5): não há ensaios clínicos, a única publicação não é específica do manitol, e o mecanismo da doença (ganho de função do AVPR2) não é plausivelmente tratável por diurese osmótica, com risco de piora da hiponatremia.

<!-- review:begin br-lic-20261106-mannitol-3 -->

> **Correção de verificação (2026-11-06)**: Texto original: “A previsão se baseia apenas na pontuação do modelo (nível L5): não há ensaios clínicos, a única publicação não é específica do manitol, e o mecanismo da doença (ganho de função do AVPR2) não é plausivelmente tratável por diurese osmótica, com risco de piora da hiponatremia. Além disso, o medicamento é comercializado no Brasil, com 20 registros válidos.” Removido: o número ou a situação dos registros informado não correspondia aos dados de registro (dados abertos de medicamentos da ANVISA, em 2026-11-06). Os números atualizados de registros estão no resumo rápido e nas informações de comercialização. Fonte: [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv).

<!-- review:end br-lic-20261106-mannitol-3 -->

**Para prosseguir, é necessário:**
- Obter e analisar as bulas na ANVISA (advertências e contraindicações), lacuna que bloqueia a triagem de segurança.
- Obter dados do mecanismo de ação do manitol (por exemplo, via DrugBank).
- Realizar revisão mecanística e pré-clínica que justifique um papel do manitol na NSIAD, considerando o risco de agravar a hiponatremia.
- Confirmar a situação regulatória e a disponibilidade de formas farmacêuticas e vias de administração compatíveis.
- Considerar priorizar outras previsões com evidência indireta mais plausível, como a doença cardíaca pulmonar aguda (nível L4), embora também careça de ensaios diretos.

<!-- review:begin br-lic-20261031-mannitol-1 -->

> **Correção de verificação (2026-10-31)**: Texto original: “Confirmar a situação regulatória (registros cancelados) e a disponibilidade de formas farmacêuticas e vias de administração compatíveis.” Removido: a afirmação de que os registros estariam cancelados, vencidos ou inválidos não correspondia aos dados de registro (dados abertos de medicamentos da ANVISA, em 2026-10-31). Os números atualizados de registros estão no resumo rápido e nas informações de comercialização. Fonte: [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv).

<!-- review:end br-lic-20261031-mannitol-1 -->

<!-- review:begin log -->

## Registro de verificação

Abaixo está o registro de verificação desta página: afirmações conferidas com os dados oficiais de registro (dados abertos de medicamentos da ANVISA). As correções se limitam a fatos básicos; as previsões do modelo, os níveis de evidência e as conclusões não foram reescritos. A frase que dizia não haver dados sobre o mecanismo de ação foi substituída por um trecho da bula oficial ou da base de dados citada (com tradução não oficial).

| Data da verificação | Item | Ação | Fonte |
|------|------|------|------|
| 2026-10-31 | Removido: “(registros cancelados)” | Corrigido (revisado em 2026-11-24; versão anterior guardada no registro) | [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-11-24 | “Há 20 registros válidos. Principais registros (máximo de 5):” → “Principais registros:” | Corrigido (revisado em 2026-11-24; versão anterior guardada no registro) | [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-11-06 | Removido: “Além disso, o medicamento é comercializado no Brasil, com 20 registros válidos” | Corrigido (revisado em 2026-11-24; versão anterior guardada no registro) | [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-11-19 | Frase “não há dados sobre o mecanismo de ação” substituída por trecho da bula dos EUA | Frase sobre a falta de dados do mecanismo de ação substituída por um trecho com fonte | [DailyMed: Osmitrol (mannitol) prescribing information, Baxter Healthcare Company](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=0d914965-7001-45cb-ba51-d7c5964b05bc) |
| 2026-12-25 | Resumo dos fatos dos registros da ANVISA no Brasil (contagem sobre 21 registros vigentes) | Seção com fontes acrescentada | [ANVISA — dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-12-25 | Ensaios registrados no Brasil: 2 (selecionados no ClinicalTrials.gov pelo país do centro de pesquisa) | Seção com fontes acrescentada | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Aviso de isenção de responsabilidade

Este conteúdo é apenas para fins de pesquisa e não constitui aconselhamento médico.
É necessária validação clínica antes de qualquer aplicação clínica.

---


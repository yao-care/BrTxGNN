---
layout: default
title: Carvedilol
parent: Apenas Predição do Modelo (L5)
nav_order: 199
evidence_level: L5
indication_count: 4
monitor_inn: "CARVEDILOL"
predicted_indications: ["malignant hypertensive renal disease", "pulmonary hypertension with unclear multifactorial mechanism", "pulmonary hypertension owing to lung disease and/or hypoxia", "Braddock syndrome"]
last_modified_at: 2026-12-21
description: "Carvedilol: nova indicação prevista, doença renal hipertensiva maligna (malignant hypertensive renal disease) (nível de evidência L5). No Brasil, registros na ANVISA: 46 (ativos: 20)"
---

# Carvedilol
{: .fs-9 }

Nível de evidência: **L5** | Indicações previstas: **4** 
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

## Carvedilol: betabloqueador não seletivo com ação α1-bloqueadora → doença renal hipertensiva maligna (malignant hypertensive renal disease)
{: .text-alpha }

## Resumo em Uma Frase

Carvedilol é um betabloqueador não seletivo com atividade bloqueadora α1-adrenérgica, já usado há anos na prática cardiovascular.
O modelo TxGNN prevê que pode ser eficaz para **doença renal hipertensiva maligna (malignant hypertensive renal disease)**.
Até o momento há **0 ensaios clínicos** e **0 publicações** que estudem diretamente esta doença, de modo que a previsão se apoia apenas no modelo.

## Visão Geral Rápida

| Item | Conteúdo |
|------|------|
| Indicação Original | Não consta nos dados locais |
| Nova Indicação Prevista | doença renal hipertensiva maligna (malignant hypertensive renal disease) |
| Pontuação de Previsão TxGNN | 0,9955 |
| Nível de Evidência | L5 |
| Situação no Mercado Brasileiro | Comercializado (registros ativos: 20 de 46) |
| Número de Registros | 46 (ativos: 20) |
| Decisão Recomendada | Hold |

## Por que Esta Previsão é Razoável?

Segundo a seção “Mechanism of Action” da bula aprovada pela FDA dos EUA (Prescribing Information) para Carvedilol (tradução não oficial): “COREG é uma mistura racêmica na qual a atividade bloqueadora não seletiva dos β-adrenorreceptores está presente no enantiômero S(-) e a atividade bloqueadora α1-adrenérgica está presente em ambos os enantiômeros R(+) e S(-), com potência igual. COREG não possui atividade simpatomimética intrínseca.” Texto original em inglês: "COREG is a racemic mixture in which nonselective β-adrenoreceptor blocking activity is present in the S(-) enantiomer and α1-adrenergic blocking activity is present in both R(+) and S(-) enantiomers at equal potency. COREG has no intrinsic sympathomimetic activity." ([DailyMed: Coreg (carvedilol) prescribing information, Waylis Therapeutics LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=07c619c6-4a0c-445e-94fa-664a54f68a39), versão de 2026-07-31; acessado em 2026-11-19). Pela literatura disponível, o carvedilol bloqueia receptores beta e alfa-1 adrenérgicos e tem atividade antioxidante. Esse conjunto reduz a pressão arterial e a atividade simpática.

Do ponto de vista teórico, reduzir a pressão arterial e atenuar o estímulo simpático e do sistema renina-angiotensina poderia limitar a lesão renal causada pela hipertensão maligna. A previsão tem, portanto, alguma plausibilidade fisiológica, pois a nova doença envolve a mesma via de pressão elevada que o fármaco já modula.

Essa ligação, porém, é hipotética. Não há estudos que avaliem o carvedilol nesta doença, e o escore do modelo é a única base da previsão. A hipertensão maligna costuma exigir tratamento agudo, titulável e por via parenteral, então o carvedilol oral dificilmente seria uma abordagem de primeira linha.

## Evidências de Ensaios Clínicos

Atualmente não há ensaios clínicos relacionados registrados.

## Evidências da Literatura

Atualmente não há literatura relacionada.

<!-- review:begin br-lt-20261225-carvedilol-1 -->

## Ensaios clínicos registrados no Brasil

Esta tabela lista os ensaios clínicos intervencionais registrados no ClinicalTrials.gov que indicam Carvedilol como intervenção estudada e que têm pelo menos um centro de pesquisa no Brasil. Ela não é a mesma coisa que a seção “Evidências de Ensaios Clínicos” desta página: aquela seção trata dos ensaios das indicações previstas pelo modelo, sem filtro de país, enquanto esta tabela responde se o medicamento tem ensaios registrados no Brasil. Os títulos dos ensaios e os nomes dos centros são transcritos do registro e não foram traduzidos. O registro de um ensaio não é evidência de que o medicamento funcione para aquela indicação e não altera o nível de evidência nem a recomendação desta página.

| Número de registro | Título do ensaio | Fase | Situação | Participantes | Centro de pesquisa no Brasil | Período |
|------|------|------|------|------|------|------|
| [NCT04939883](https://clinicaltrials.gov/study/NCT04939883) | Effects of Carvedilol on Cardiotoxicity in Cancer Patients Submitted to Anthracycline Therapy | Phase 4 | Active Not Recruiting | 1018 | Hospital Sirio Libanes | 2021-08-01 – 2027-05-31 |
| [NCT01557140](https://clinicaltrials.gov/study/NCT01557140) | A Randomized Trial of Carvedilol in Chronic Chagas Cardiomyopathy | Phase 4 | Completed | 42 | Chagas Disease Outpatient Center of the Federal University of Minas Gerais | 2003-05 – 2006-12 |
| [NCT01724450](https://clinicaltrials.gov/study/NCT01724450) | Carvedilol Effect in Preventing Chemotherapy - Induced Cardiotoxicity | Phase 3 | Completed | 200 | Heart Institute University of Sao Paulo | 2013-04 – 2017-06 |
| [NCT03720067](https://clinicaltrials.gov/study/NCT03720067) | Propranolol, Carvedilol and Rosuvastatin in the Prevention of Variceal Bleeding in Cirrhotic Portal Hypertension | Phase 2/3 | Completed | 60 | Universidade Federal do Rio de Janeiro | 2019-01-18 – 2024-07-06 |

Fonte: ClinicalTrials.gov (filtro AREA[LocationCountry]Brazil AND AREA[StudyType]INTERVENTIONAL); 4 registros encontrados, 4 exibidos, em ordem de fase e número de participantes. Consultado em 2026-12-25.

<!-- review:end br-lt-20261225-carvedilol-1 -->

## Informações de Comercialização no Brasil

<!-- licenses:begin -->

| Registro | Produto | Empresa detentora | Situação |
|------|------|------|------|
| 101460065 | DIVELOL | LABORATÓRIOS BALDACCI LTDA | Ativo |
| 102351073 | CARVEDILOL | EMS S/A | Ativo |
| 105250010 | KARVIL | TORRENT DO BRASIL LTDA | Ativo |
| 105250038 | CARVEDILOL | TORRENT DO BRASIL LTDA | Ativo |
| 105730594 | CARVEDILOL | ACHÉ LABORATÓRIOS FARMACÊUTICOS S.A | Ativo |
| 105730757 | NIENZA | ACHÉ LABORATÓRIOS FARMACÊUTICOS S.A | Ativo |
| 105830841 | CARVEDILOL | GERMED FARMACEUTICA LTDA | Ativo |
| 109740146 | ICTUS | BIOLAB SANUS FARMACÊUTICA LTDA | Ativo |
| 109740322 | CRONOCOR | BIOLAB SANUS FARMACÊUTICA LTDA | Ativo |
| 109740324 | CARVEDILOL | BIOLAB SANUS FARMACÊUTICA LTDA | Ativo |
| 110390172 | CARVEDILOL | FUNDAÇÃO PARA O REMÉDIO POPULAR - FURP | Ativo |
| 118190256 | CARDBET | MULTILAB INDUSTRIA E COMERCIO DE PRODUTOS FARMACEU | Ativo |
| 118190262 | CARVEDILOL | MULTILAB INDUSTRIA E COMERCIO DE PRODUTOS FARMACEU | Ativo |
| 125680315 | CARVEDILOL | PRATI DONADUZZI & CIA LTDA | Ativo |
| 135690684 | CARVEDILAT | EMS SIGMA PHARMA LTDA | Ativo |
| 143810250 | CARVEDILOL | CIMED INDUSTRIA S.A | Ativo |
| 156510068 | CARVEDILOL | ZYDUS NIKKHO FARMACÊUTICA LTDA | Ativo |
| 167730479 | CARVEDILOL | LEGRAND PHARMA INDÚSTRIA FARMACÊUTICA LTDA | Ativo |
| 167730480 | CARVEGRAN | LEGRAND PHARMA INDÚSTRIA FARMACÊUTICA LTDA | Ativo |
| 183260126 | CARVEDILOL | SANOFI MEDLEY FARMACÊUTICA LTDA. | Ativo |
| 100330066 | CARDILOL | LIBBS FARMACÊUTICA LTDA | Cancelado |
| 100470515 | CARVEDILOL | SANDOZ DO BRASIL INDÚSTRIA FARMACÊUTICA LTDA | Cancelado |
| 100470516 | BALANCORE | SANDOZ DO BRASIL INDÚSTRIA FARMACÊUTICA LTDA | Cancelado |
| 101000551 | COREG | PRODUTOS ROCHE QUÍMICOS E FARMACÊUTICOS S.A. | Cancelado |
| 101000643 | COREG | PRODUTOS ROCHE QUÍMICOS E FARMACÊUTICOS S.A. | Cancelado |
| 101810585 | CARVEDILOL | MEDLEY INDÚSTRIA FARMACÊUTICA LTDA | Cancelado |
| 101810598 | BECARVE | MEDLEY INDÚSTRIA FARMACÊUTICA LTDA | Cancelado |
| 102351068 | CARDBET | EMS S/A | Cancelado |
| 104920186 | CARVEDILOL | BIOLAB FARMA GENERICOS LTDA | Cancelado |
| 104920187 | CRONOCOR | BIOLAB FARMA GENERICOS LTDA | Cancelado |

A tabela mostra até 30 registros (os ativos primeiro), de 46 registros nos dados. A lista completa está na consulta de medicamentos da ANVISA (https://consultas.anvisa.gov.br/#/medicamentos/).

<!-- licenses:end -->

<!-- review:begin br-lf-20261225-carvedilol-1 -->

## Resumo dos fatos dos registros no Brasil

Esta tabela é gerada pelo programa a partir dos dados abertos de medicamentos da ANVISA usados neste relatório. Os dados de Carvedilol têm 46 registros: 20 vigente(s) e 26 cancelado(s). Os números da tabela contam apenas os registros vigentes, e o texto da coluna de itens é transcrito da ANVISA, sem tradução.

| Categoria | Item (como consta na ANVISA) | Registros vigentes |
|------|------|------|
| Classe terapêutica | ANTI-HIPERTENSIVOS | 14 |
| Classe terapêutica | ANTI-HIPERTENSIVOS SIMPLES | 4 |
| Classe terapêutica | BETABLOQUEADORES SIMPLES | 2 |
| Categoria regulatória | Genérico | 12 |
| Categoria regulatória | Similar | 8 |
| Composição | Monofármaco | 20 |
| Empresa detentora | 49475833000106 - BIOLAB SANUS FARMACÊUTICA LTDA | 3 |
| Empresa detentora | 33078528000132 - TORRENT DO BRASIL LTDA | 2 |
| Empresa detentora | 60659463002992 - ACHÉ LABORATÓRIOS FARMACÊUTICOS S.A | 2 |
| Empresa detentora | 92265552000905 - MULTILAB INDUSTRIA E COMERCIO DE PRODUTOS FARMACEUTICOS LTDA | 2 |
| Empresa detentora | 05044984000126 - LEGRAND PHARMA INDÚSTRIA FARMACÊUTICA LTDA | 2 |
| Empresa detentora | mais 9 itens | 9 |

Fonte: dados abertos de medicamentos da ANVISA, conforme os dados usados neste relatório; contagem sobre 20 registros vigentes. O programa recalcula esta tabela sempre que os dados de registro mudam. Consultado em 2026-12-25.

<!-- review:end br-lf-20261225-carvedilol-1 -->

## Considerações de Segurança

- **Interações Medicamentosas**: foram identificadas 100 interações nos dados compilados. As principais, entre as 20 listadas, são:
  - **Gravidade maior**: epinefrina.
  - **Gravidade moderada**:
    - corticoides (hidrocortisona, dexametasona, betametasona, budesonida, triamcinolona);
    - anticolinérgicos (atropina, hiosciamina);
    - bupropiona;
    - morfina;
    - lorcasserina;
    - antidiabéticos (canagliflozina, acetoexamida);
    - sais de cálcio (carbonato, citrato, acetato e fosfato).
  - **Gravidade menor**: ácido acetilsalicílico, hidróxido de alumínio e atapulgita.

Para advertências e contraindicações, consulte a bula.

## Conclusão e Próximos Passos

**Decisão: Hold**

**Justificativa:**
- A previsão tem pontuação alta (0,9955), mas está no nível L5 e não conta com ensaios clínicos nem publicações que estudem esta doença.
- A hipertensão maligna exige terapia parenteral titulável, o que limita o papel de um betabloqueador oral.

**Para prosseguir, é necessário:**
- Revisão da literatura e de bases de ensaios clínicos específica para o carvedilol em hipertensão maligna e nefropatia hipertensiva.
- Dados detalhados do mecanismo de ação.
- Obtenção e análise da bula aprovada no Brasil (advertências e contraindicações) para a avaliação de segurança.
- Avaliação da compatibilidade da via de administração oral com o cenário clínico agudo.

<!-- review:begin log -->

## Registro de verificação

Abaixo está o registro de verificação desta página: afirmações conferidas com os dados oficiais de registro (dados abertos de medicamentos da ANVISA). As correções se limitam a fatos básicos; as previsões do modelo, os níveis de evidência e as conclusões não foram reescritos. A frase que dizia não haver dados sobre o mecanismo de ação foi substituída por um trecho da bula oficial ou da base de dados citada (com tradução não oficial).

| Data da verificação | Item | Ação | Fonte |
|------|------|------|------|
| 2026-11-19 | Frase “não há dados sobre o mecanismo de ação” substituída por trecho da bula dos EUA | Frase sobre a falta de dados do mecanismo de ação substituída por um trecho com fonte | [DailyMed: Coreg (carvedilol) prescribing information, Waylis Therapeutics LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=07c619c6-4a0c-445e-94fa-664a54f68a39) |
| 2026-12-25 | Resumo dos fatos dos registros da ANVISA no Brasil (contagem sobre 20 registros vigentes) | Seção com fontes acrescentada | [ANVISA — dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-12-25 | Ensaios registrados no Brasil: 4 (selecionados no ClinicalTrials.gov pelo país do centro de pesquisa) | Seção com fontes acrescentada | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Aviso de isenção de responsabilidade

Este conteúdo é apenas para fins de pesquisa e não constitui aconselhamento médico.
É necessária validação clínica antes de qualquer aplicação clínica.

---


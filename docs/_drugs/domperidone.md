---
layout: default
title: Domperidone
parent: Apenas Predição do Modelo (L5)
nav_order: 275
evidence_level: L5
indication_count: 1
last_modified_at: 2026-11-24
description: "Domperidone: nova indicação prevista, Síndrome Nefrogênica de Antidiurese Inapropriada (Nephrogenic Syndrom… (nível de evidência L5). Indicação original: Antieméticos e antinauseantes"
monitor_inn: "DOMPERIDONE"
predicted_indications: ["nephrogenic syndrome of inappropriate antidiuresis"]
---

# Domperidone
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

## Domperidona: De antieméticos e antinauseantes à síndrome nefrogênica de antidiurese inapropriada
{: .text-alpha }

## Resumo em Uma Frase

Domperidona é um antiemético e antinauseante, utilizado originalmente no controle de náuseas e vômitos.
O modelo TxGNN prevê que pode ser eficaz para a **Síndrome Nefrogênica de Antidiurese Inapropriada (Nephrogenic Syndrome of Inappropriate Antidiuresis, NSIAD)**,
mas atualmente há **0 ensaios clínicos** e **0 publicações** apoiando esta direção; trata-se apenas de uma previsão do modelo.

## Visão Geral Rápida

| Item | Conteúdo |
|------|------|
| Indicação Original | Antieméticos e antinauseantes |
| Nova Indicação Prevista | Síndrome Nefrogênica de Antidiurese Inapropriada (Nephrogenic Syndrome of Inappropriate Antidiuresis) |
| Pontuação de Previsão TxGNN | 0,9908 |
| Nível de Evidência | L5 |
| Situação no Mercado Brasileiro | Comercializado (registros ativos: 19 de 40) |
| Número de Registros | 40 (ativos: 19) |
| Decisão Recomendada | Hold |

## Por que Esta Previsão é Razoável?

Segundo o ChEMBL (EMBL-EBI), o mecanismo de ação registrado para Domperidone é (tradução não oficial): “Antagonista do receptor de dopamina D2”. Texto original em inglês: "Dopamine D2 receptor antagonist" ([ChEMBL CHEMBL219916 (domperidone): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL219916), CC BY-SA 3.0; acessado em 2026-11-19). Segundo a farmacologia geral, a domperidona é um antagonista periférico dos receptores de dopamina D2 (e também D3, conforme os dados de farmacologia compilados), usado para dispepsia, azia, dor epigástrica, náuseas e vômitos.

A NSIAD é causada por mutações de ganho de função no receptor V2 da vasopressina (AVPR2), que provocam retenção de água e hiponatremia independentemente da vasopressina. Não há um mecanismo plausível pelo qual um antagonista D2 inibiria a sinalização constitutivamente ativa do receptor V2, que ocorre a jusante do receptor.

A pontuação vem do modelo TxGNN (aprendizado profundo) e pode refletir semelhanças que o modelo aprendeu entre doenças relacionadas (por exemplo, hiponatremia, náuseas ou vias relacionadas à vasopressina), e não evidência biológica nem um vínculo farmacológico validado. Deve ser tratada apenas como sinal gerador de hipóteses.

<!-- review:begin br-lt-20261225-domperidone-1 -->

## Ensaios clínicos registrados no Brasil

Esta tabela lista os ensaios clínicos intervencionais registrados no ClinicalTrials.gov que indicam Domperidone como intervenção estudada e que têm pelo menos um centro de pesquisa no Brasil. Ela não é a mesma coisa que a seção “Evidências de Ensaios Clínicos” desta página: aquela seção trata dos ensaios das indicações previstas pelo modelo, sem filtro de país, enquanto esta tabela responde se o medicamento tem ensaios registrados no Brasil. Os títulos dos ensaios e os nomes dos centros são transcritos do registro e não foram traduzidos. O registro de um ensaio não é evidência de que o medicamento funcione para aquela indicação e não altera o nível de evidência nem a recomendação desta página.

| Número de registro | Título do ensaio | Fase | Situação | Participantes | Centro de pesquisa no Brasil | Período |
|------|------|------|------|------|------|------|
| [NCT01710462](https://clinicaltrials.gov/study/NCT01710462) | Clinical Study, Multicenter, Randomized With 2 Arms of Pantoprazole + Domperidone and Pantoprazole Isolated at the Gastroesophageal Reflux Disease | Phase 3 | Withdrawn | 0 | Goiania · Belo Horizonte · Curitiba e mais 5 | 2013-08 |
| [NCT03221855](https://clinicaltrials.gov/study/NCT03221855) | Use of Domperidone to Increase Milk Production in Mothers With Newborns in Neonatology | Early Phase 1 | Completed | 30 | Hospital de Clínicas de Porto Alegre | 2013-03 – 2016-03 |

Fonte: ClinicalTrials.gov (filtro AREA[LocationCountry]Brazil AND AREA[StudyType]INTERVENTIONAL); 2 registros encontrados, 2 exibidos, em ordem de fase e número de participantes. Consultado em 2026-12-25.

<!-- review:end br-lt-20261225-domperidone-1 -->

## Informações de Comercialização no Brasil

Os registros estão na tabela abaixo (os ativos primeiro); os números atualizados estão no resumo rápido. A forma farmacêutica não consta nos dados compilados.

<!-- review:begin br-lic-20261124b-domperidone-1 -->

> **Correção de verificação (2026-11-24)**: Texto original: “Todos os 19 registros encontram-se válidos; abaixo, os 5 primeiros.” Corrigido conforme os dados abertos de medicamentos da ANVISA: o número ou a situação dos registros informado não correspondia aos dados; o texto não traz mais números fixos, e os números atualizados estão no resumo rápido e na tabela de registros desta página. Fonte: [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv).

<!-- review:end br-lic-20261124b-domperidone-1 -->

<!-- licenses:begin -->

| Registro | Produto | Empresa detentora | Situação |
|------|------|------|------|
| 100431033 | DOMPERIX | EUROFARMA LABORATORIOS S.A. | Ativo |
| 100431163 | DOMPERIDONA | EUROFARMA LABORATORIOS S.A. | Ativo |
| 102350999 | DOMPERIDONA | EMS S/A | Ativo |
| 102351115 | DOMPLIV | EMS S/A | Ativo |
| 105710174 | PERIGITE | BELFAR LTDA | Ativo |
| 105710187 | PERIGITE | BELFAR LTDA | Ativo |
| 105730723 | DOMPED | ACHÉ LABORATÓRIOS FARMACÊUTICOS S.A | Ativo |
| 105830824 | MOTIRIDONA | GERMED FARMACEUTICA LTDA | Ativo |
| 105830825 | DOMPERIDONA | GERMED FARMACEUTICA LTDA | Ativo |
| 118190330 | DOMPERIDONA | MULTILAB INDUSTRIA E COMERCIO DE PRODUTOS FARMACEU | Ativo |
| 123520192 | DOMPERIDONA | RANBAXY FARMACÊUTICA LTDA | Ativo |
| 135690689 | MOLIDON | EMS SIGMA PHARMA LTDA | Ativo |
| 143810265 | DOMPERIDONA | CIMED INDUSTRIA S.A | Ativo |
| 155840633 | DOMPERIDONA | BRAINFARMA INDÚSTRIA QUÍMICA E FARMACÊUTICA S.A | Ativo |
| 157211213 | MOTILIUM | KENVUE LTDA. | Ativo |
| 167730457 | DOMPGRAN | LEGRAND PHARMA INDÚSTRIA FARMACÊUTICA LTDA | Ativo |
| 167730458 | DOMPERIDONA | LEGRAND PHARMA INDÚSTRIA FARMACÊUTICA LTDA | Ativo |
| 178170884 | PERIDAL | COSMED INDUSTRIA DE COSMETICOS E MEDICAMENTOS S.A. | Ativo |
| 183260145 | DOMPERIDONA | SANOFI MEDLEY FARMACÊUTICA LTDA. | Ativo |
| 100431032 | DOMPERIDONA | EUROFARMA LABORATORIOS S.A. | Cancelado |
| 101810422 | PERIDAL | MEDLEY INDÚSTRIA FARMACÊUTICA LTDA | Cancelado |
| 101810459 | LANSODOM | MEDLEY INDÚSTRIA FARMACÊUTICA LTDA | Cancelado |
| 101810517 | DOMPERIDONA | MEDLEY INDÚSTRIA FARMACÊUTICA LTDA | Cancelado |
| 101810646 | DOMPERIDONA | MEDLEY INDÚSTRIA FARMACÊUTICA LTDA | Cancelado |
| 102350982 | DOMPLIV | EMS S/A | Cancelado |
| 105500140 | PERIDONA | UCI - FARMA INDÚSTRIA FARMACÊUTICA LTDA | Cancelado |
| 105500197 | PERIGITE | UCI - FARMA INDÚSTRIA FARMACÊUTICA LTDA | Cancelado |
| 105500198 | PERIGITE | UCI - FARMA INDÚSTRIA FARMACÊUTICA LTDA | Cancelado |
| 105830687 | MOTIRIDONA | GERMED FARMACEUTICA LTDA | Cancelado |
| 105830692 | DOMPERIDONA | GERMED FARMACEUTICA LTDA | Cancelado |

A tabela mostra até 30 registros (os ativos primeiro), de 40 registros nos dados. A lista completa está na consulta de medicamentos da ANVISA (https://consultas.anvisa.gov.br/#/medicamentos/).

<!-- licenses:end -->

<!-- review:begin br-lf-20261225-domperidone-1 -->

## Resumo dos fatos dos registros no Brasil

Esta tabela é gerada pelo programa a partir dos dados abertos de medicamentos da ANVISA usados neste relatório. Os dados de Domperidone têm 40 registros: 19 vigente(s) e 21 cancelado(s). Os números da tabela contam apenas os registros vigentes, e o texto da coluna de itens é transcrito da ANVISA, sem tradução.

| Categoria | Item (como consta na ANVISA) | Registros vigentes |
|------|------|------|
| Classe terapêutica | ANTIEMETICOS E ANTINAUSEANTES | 19 |
| Categoria regulatória | Genérico | 9 |
| Categoria regulatória | Similar | 8 |
| Categoria regulatória | Novo | 2 |
| Composição | Monofármaco | 19 |
| Empresa detentora | 61190096000192 - EUROFARMA LABORATORIOS S.A. | 2 |
| Empresa detentora | 57507378000365 - EMS S/A | 2 |
| Empresa detentora | 18324343000177 - BELFAR LTDA | 2 |
| Empresa detentora | 45992062000165 - GERMED FARMACEUTICA LTDA | 2 |
| Empresa detentora | 05044984000126 - LEGRAND PHARMA INDÚSTRIA FARMACÊUTICA LTDA | 2 |
| Empresa detentora | mais 9 itens | 9 |

Fonte: dados abertos de medicamentos da ANVISA, conforme os dados usados neste relatório; contagem sobre 19 registros vigentes. O programa recalcula esta tabela sempre que os dados de registro mudam. Consultado em 2026-12-25.

<!-- review:end br-lf-20261225-domperidone-1 -->

## Considerações de Segurança

- **Possíveis contraindicações (grafo de conhecimento, não texto de bula)**: síndrome do QT longo, síndrome do QT longo familiar, torsades de pointes, doença hepática e doença da vesícula biliar.
- **Alvos farmacológicos**: antagonismo dos receptores D2 (DRD2) e D3 (DRD3). Não foram identificadas interações medicamentosas propriamente ditas com outros fármacos nos dados compilados.

Para advertências e contraindicações formais, consulte a bula.

## Conclusão e Próximos Passos

**Decisão: Hold**

**Justificativa:**
A única sustentação é a pontuação elevada do TxGNN (0.9908), sem ensaios clínicos nem literatura, e sem mecanismo plausível que ligue o antagonismo D2 à fisiopatologia da NSIAD (ganho de função do AVPR2). Além disso, os sinais de risco cardíaco (QT longo, torsades de pointes) reforçam a cautela.

**Para prosseguir, é necessário:**
- Obter e analisar a bula da ANVISA (advertências e contraindicações), lacuna considerada bloqueante para a triagem de segurança
- Obter dados de mecanismo de ação (MOA) no DrugBank
- Realizar revisão de literatura e estudos pré-clínicos que testem um vínculo mecanístico com o AVPR2 ou a homeostase da água
- Esclarecer o motivo do cancelamento dos registros no Brasil e a viabilidade regulatória de uma nova indicação
- Avaliar a compatibilidade de vias de administração e a similaridade com a indicação original (ainda pendentes)

<!-- review:begin log -->

## Registro de verificação

Abaixo está o registro de verificação desta página: afirmações conferidas com os dados oficiais de registro (dados abertos de medicamentos da ANVISA). As correções se limitam a fatos básicos; as previsões do modelo, os níveis de evidência e as conclusões não foram reescritos. A frase que dizia não haver dados sobre o mecanismo de ação foi substituída por um trecho da bula oficial ou da base de dados citada (com tradução não oficial).

| Data da verificação | Item | Ação | Fonte |
|------|------|------|------|
| 2026-11-19 | Frase “não há dados sobre o mecanismo de ação” substituída por trecho da base de dados ChEMBL | Frase sobre a falta de dados do mecanismo de ação substituída por um trecho com fonte (revisado em 2026-11-20; versão anterior guardada no registro) | [ChEMBL CHEMBL219916 (domperidone): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL219916) |
| 2026-11-24 | “Todos os 19 registros encontram-se válidos; abaixo, os 5 primeiros.” → “Os registros estão na tabela abaixo (os ativos primeiro); os números atualizados estão no resumo rápido.” | Corrigido | [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-12-25 | Resumo dos fatos dos registros da ANVISA no Brasil (contagem sobre 19 registros vigentes) | Seção com fontes acrescentada | [ANVISA — dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-12-25 | Ensaios registrados no Brasil: 2 (selecionados no ClinicalTrials.gov pelo país do centro de pesquisa) | Seção com fontes acrescentada | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Aviso de isenção de responsabilidade

Este conteúdo é apenas para fins de pesquisa e não constitui aconselhamento médico.
É necessária validação clínica antes de qualquer aplicação clínica.

---


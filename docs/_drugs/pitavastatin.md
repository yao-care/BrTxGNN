---
layout: default
title: Pitavastatin
parent: Apenas Predição do Modelo (L5)
nav_order: 530
evidence_level: L5
indication_count: 4
monitor_inn: "pitavastatin"
predicted_indications: ["cholesterol-ester transfer protein deficiency", "HIV infectious disease", "neurodevelopmental disorder with ataxic gait, absent speech, and decreased cortical white matter", "feline acquired immunodeficiency syndrome"]
last_modified_at: 2026-11-24
description: "Pitavastatin: nova indicação prevista, Deficiência da proteína de transferência de ésteres de colesterol (pr… (nível de evidência L5). Indicação original: Antilipêmicos"
---

# Pitavastatin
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

## Pitavastatina: De antilipêmico à deficiência da proteína de transferência de ésteres de colesterol
{: .text-alpha }

## Resumo em Uma Frase

Pitavastatina é uma estatina, registrada no Brasil como antilipêmico (medicamento para reduzir lipídios no sangue).
O modelo TxGNN prevê, com maior pontuação bruta, **deficiência da proteína de transferência de ésteres de colesterol (CETP)**, mas essa previsão não tem nenhum estudo de apoio. A direção com mais respaldo é **infecção por HIV (HIV infectious disease)**, com **1 ensaio clínico** e **18 publicações**; porém, o benefício demonstrado é na prevenção de doença cardiovascular em pessoas com HIV, e não no tratamento do vírus.

## Visão Geral Rápida

| Item | Conteúdo |
|------|------|
| Indicação Original | Antilipêmicos |
| Nova Indicação Prevista | Deficiência da proteína de transferência de ésteres de colesterol (primeira da lista de previsões); a previsão mais bem sustentada por evidências é HIV |
| Pontuação de Previsão TxGNN | 0,9998 (CETP); 0,9997 (HIV) |
| Nível de Evidência | L5 para a deficiência de CETP; L1 para HIV (ver observação abaixo) |
| Situação no Mercado Brasileiro | Comercializado (registros ativos: 7 de 7) |
| Número de Registros | 7 (ativos: 7) |
| Decisão Recomendada | Hold para a deficiência de CETP; Proceed with Guardrails para HIV |

*Observação:* a previsão de maior pontuação (CETP) não tem ensaios nem publicações. O restante do relatório detalha a previsão de HIV, que concentra todas as evidências disponíveis. Como o estudo principal (REPRIEVE) foi um ensaio randomizado de fase 3 concluído, mas o ensaio listado nos dados compilados é apenas indiretamente relacionado, a classificação L1 se apoia na publicação do REPRIEVE (NEJM 2023) e em seus subestudos.

## Por que Esta Previsão é Razoável?

Segundo a seção “Mechanism of Action” da bula aprovada pela FDA dos EUA (Prescribing Information) para Pitavastatin (tradução não oficial): “A pitavastatina é um inibidor da 3-hidroxi-3-metilglutaril-coenzima A (HMG-CoA) redutase, a enzima que catalisa a conversão da HMG-CoA em mevalonato, uma etapa limitante da velocidade na via biossintética do colesterol. Como resultado, a expressão dos receptores de LDL, seguida da captação do LDL do sangue para o fígado, é acelerada e, então, o CT plasmático diminui.” Texto original em inglês: "Pitavastatin is an inhibitor of 3-hydroxy-3-methylglutaryl-coenzyme A (HMG-CoA) reductase, the enzyme that catalyzes the conversion of HMG-CoA to mevalonate, a rate-limiting step in the biosynthetic pathway for cholesterol. As a result, the expression of LDL-receptors followed by the uptake of LDL from blood to liver is accelerated and then the plasma TC decreases." ([DailyMed: Livalo (pitavastatin calcium) prescribing information, Kowa Pharmaceuticals America, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=44dcbf97-99ec-427c-ba50-207e0069d6d2), versão de 2026-03-31; acessado em 2026-11-19). Segundo informações conhecidas, a pitavastatina pertence à classe das estatinas (inibidores da HMG-CoA redutase), com eficácia reconhecida na redução de lipídios, e mecanisticamente pode ser aplicável a populações com risco cardiovascular elevado.

Pessoas com HIV têm risco cardiovascular cerca de 50% maior do que pessoas sem HIV, por causa de inflamação crônica, ativação imune e efeitos metabólicos da terapia antirretroviral. As estatinas reduzem o LDL-colesterol e têm efeitos anti-inflamatórios e de estabilização de placas. O subestudo mecanístico do REPRIEVE (JAMA Cardiology, 2024) mostrou efeitos da pitavastatina sobre a doença arterial coronariana e biomarcadores inflamatórios.

**Ressalva importante:** a pitavastatina não é antiviral e não trata a infecção por HIV. A indicação deve ser formulada como redução do risco cardiovascular em pessoas com HIV. A relação com a deficiência de CETP (condição genética com HDL-C elevado, geralmente sem necessidade de estatina), com o transtorno do neurodesenvolvimento raro e com a síndrome da imunodeficiência felina (doença veterinária) é especulativa ou sem relevância clínica humana.

## Evidências de Ensaios Clínicos

| Número do Ensaio | Fase | Status | Participantes | Principais Achados |
|---------|------|------|------|---------|
| [NCT06317051](https://clinicaltrials.gov/study/NCT06317051) | Phase 3/4 | Ativo, sem recrutamento | 300 | Ensaio fatorial: dapagliflozina vs placebo e rosuvastatina/ezetimiba vs pitavastatina em pessoas com HIV em uso de inibidores de integrase e risco metabólico elevado. Relevância indireta; conclusão prevista para dezembro de 2027 |

## Evidências da Literatura

| PMID | Ano | Tipo | Periódico | Principais Achados |
|------|-----|------|------|---------|
| [37486775](https://pubmed.ncbi.nlm.nih.gov/37486775/) | 2023 | RCT | N Engl J Med | Ensaio REPRIEVE: pitavastatina para prevenção de doença cardiovascular em pessoas com HIV |
| [38381407](https://pubmed.ncbi.nlm.nih.gov/38381407/) | 2024 | RCT (subestudo mecanístico) | JAMA Cardiol | Pitavastatina reduziu eventos cardiovasculares maiores (MACE) em 35% em mediana de 5,1 anos; efeitos sobre placa coronariana e biomarcadores inflamatórios |
| [39661372](https://pubmed.ncbi.nlm.nih.gov/39661372/) | 2025 | Análise secundária de RCT | JAMA Cardiol | Vias de procolágeno e estabilização de placa com pitavastatina |
| [40482662](https://pubmed.ncbi.nlm.nih.gov/40482662/) | 2025 | Coorte (dentro de RCT) | Lancet HIV | Associação entre uso de antirretrovirais e MACE no REPRIEVE |
| [41195533](https://pubmed.ncbi.nlm.nih.gov/41195533/) | 2026 | Coorte (análise secundária) | Arterioscler Thromb Vasc Biol | Hematopoese clonal e eventos cardíacos maiores em pessoas com HIV |
| [41378479](https://pubmed.ncbi.nlm.nih.gov/41378479/) | 2025 | Análise do REPRIEVE | J Am Heart Assoc | ECG basal e desfechos cardiovasculares em pessoas com HIV |
| [38294226](https://pubmed.ncbi.nlm.nih.gov/38294226/) | 2025 | Revisão | Cardiol Rev | Pitavastatina na prevenção de doença cardiovascular em pessoas vivendo com HIV |
| [42127259](https://pubmed.ncbi.nlm.nih.gov/42127259/) | 2026 | Revisão | Top Antivir Med | Comorbidades do HIV na CROI 2026, incluindo análises do REPRIEVE |
| [29804227](https://pubmed.ncbi.nlm.nih.gov/29804227/) | 2018 | Revisão | Curr Infect Dis Rep | Benefícios e riscos da terapia com estatinas na população com HIV |
| [37991867](https://pubmed.ncbi.nlm.nih.gov/37991867/) | 2023 | Correspondência | N Engl J Med | Comentário sobre o ensaio REPRIEVE |

<!-- review:begin br-lt-20261225-pitavastatin-1 -->

## Ensaios clínicos registrados no Brasil

Esta tabela lista os ensaios clínicos intervencionais registrados no ClinicalTrials.gov que indicam Pitavastatin como intervenção estudada e que têm pelo menos um centro de pesquisa no Brasil. Ela não é a mesma coisa que a seção “Evidências de Ensaios Clínicos” desta página: aquela seção trata dos ensaios das indicações previstas pelo modelo, sem filtro de país, enquanto esta tabela responde se o medicamento tem ensaios registrados no Brasil. Os títulos dos ensaios e os nomes dos centros são transcritos do registro e não foram traduzidos. O registro de um ensaio não é evidência de que o medicamento funcione para aquela indicação e não altera o nível de evidência nem a recomendação desta página.

| Número de registro | Título do ensaio | Fase | Situação | Participantes | Centro de pesquisa no Brasil | Período |
|------|------|------|------|------|------|------|
| [NCT02344290](https://clinicaltrials.gov/study/NCT02344290) | Evaluating the Use of Pitavastatin to Reduce the Risk of Cardiovascular Disease in HIV-Infected Adults | Phase 3 | Completed | 7769 | Tropical Medicine Foundation Dr. Heitor Vieira Dourado CRS · School of Medicine, Federal University of Minas Gerais CRS · HGNI HIV Family Care Clinic - HHFCC CRS e mais 7 | 2015-03-26 – 2023-08-21 |

Fonte: ClinicalTrials.gov (filtro AREA[LocationCountry]Brazil AND AREA[StudyType]INTERVENTIONAL); 1 registro encontrado, 1 exibido, em ordem de fase e número de participantes. Consultado em 2026-12-25.

<!-- review:end br-lt-20261225-pitavastatin-1 -->

## Informações de Comercialização no Brasil

<!-- licenses:begin -->

| Registro | Produto | Situação |
|------|------|------|
| 100330206 | EBATZ | Ativo |
| 100431110 | PITAVASTATINA CALCICA | Ativo |
| 100431355 | PIVAST | Ativo |
| 103720245 | LESTER | Ativo |
| 109740346 | LIVALO | Ativo |
| 109740355 | PITAVASTATINA CÁLCICA | Ativo |
| 141070657 | PITAVASTATINA CÁLCICA | Ativo |

<!-- licenses:end -->

<!-- review:begin br-lic-20261124b-pitavastatin-1 -->

> **Correção de verificação (2026-11-24)**: Texto original: “; os 5 principais estão listados acima (os demais: 100431110, Pitavastatina Cálcica, e 109740346, Livalo)” Removido: a frase descrevia quantos registros a tabela antiga mostrava; a tabela de registros desta seção agora é gerada por programa a partir dos dados abertos de medicamentos da ANVISA (os ativos primeiro), e os números atualizados estão no resumo rápido. Fonte: [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv).

<!-- review:end br-lic-20261124b-pitavastatin-1 -->

Há 7 registros válidos de medicamento de ingrediente único.

<!-- review:begin br-lf-20261225-pitavastatin-1 -->

## Resumo dos fatos dos registros no Brasil

Esta tabela é gerada pelo programa a partir dos dados abertos de medicamentos da ANVISA usados neste relatório. Os dados de Pitavastatin têm 7 registros: 7 vigente(s) e 0 cancelado(s). Os números da tabela contam apenas os registros vigentes, e o texto da coluna de itens é transcrito da ANVISA, sem tradução.

| Categoria | Item (como consta na ANVISA) | Registros vigentes |
|------|------|------|
| Classe terapêutica | ANTILIPEMICOS | 7 |

Fonte: dados abertos de medicamentos da ANVISA, conforme os dados usados neste relatório; contagem sobre 7 registros vigentes. O programa recalcula esta tabela sempre que os dados de registro mudam. Consultado em 2026-12-25.

<!-- review:end br-lf-20261225-pitavastatin-1 -->

## Considerações de Segurança

- **Contraindicações registradas no grafo de conhecimento** (não provêm da bula): doença hepática, doença da vesícula biliar, hipotireoidismo, mixedema, hipotireoidismo congênito, miopatia, doenças musculares, paralisia periódica familiar, distúrbios hipotensivos, rabdomiólise, fasciite nodular, insuficiência renal e lesões.
- **Interações medicamentosas**: foram registradas 86 interações. Entre as listadas, a de gravidade **maior** é com **eritromicina**. Entre as moderadas estão rosuvastatina, sinvastatina, cobicistate, eltrombopague, cloroquina, hidroxicloroquina, metronidazol, naltrexona, dissulfiram e etanol. Varfarina e dicumarol têm interação leve. Em pessoas com HIV, a coadministração com antirretrovirais (por exemplo, alguns inibidores de protease e o cobicistate) exige revisão.
- Em contexto de HIV, recomenda-se monitorar toxicidade muscular e efeitos sobre a glicemia.

Para advertências e contraindicações de bula, consulte a bula aprovada pela ANVISA.

## Conclusão e Próximos Passos

**Decisão: Hold (deficiência de CETP) / Proceed with Guardrails (HIV, como prevenção cardiovascular)**

**Justificativa:**
- A previsão de maior pontuação (CETP) é apenas do modelo, sem estudos, e não há necessidade terapêutica clara. Já para pessoas com HIV, há um grande ensaio randomizado (REPRIEVE) e vários subestudos mostrando redução de eventos cardiovasculares, mas o benefício se refere à prevenção cardiovascular, não ao tratamento do HIV.

**Para prosseguir, é necessário:**
- Obter e analisar a bula da ANVISA (advertências e contraindicações), ausente nos dados compilados.
- Complementar os dados de mecanismo de ação.
- Confirmar a identificação do REPRIEVE e seus dados de registro, que não constam da lista de ensaios.
- Avaliar o registro de uma indicação específica de prevenção cardiovascular em pessoas com HIV, evitando qualquer sugestão de efeito antiviral.
- Definir plano de revisão de interações com terapia antirretroviral e monitoramento de segurança muscular e glicêmica.
- Descartar as previsões de transtorno do neurodesenvolvimento raro e de imunodeficiência felina por falta de evidência ou relevância humana.

<!-- review:begin log -->

## Registro de verificação

Abaixo está o registro de verificação desta página: afirmações conferidas com os dados oficiais de registro (dados abertos de medicamentos da ANVISA). As correções se limitam a fatos básicos; as previsões do modelo, os níveis de evidência e as conclusões não foram reescritos. A frase que dizia não haver dados sobre o mecanismo de ação foi substituída por um trecho da bula oficial ou da base de dados citada (com tradução não oficial).

| Data da verificação | Item | Ação | Fonte |
|------|------|------|------|
| 2026-11-19 | Frase “não há dados sobre o mecanismo de ação” substituída por trecho da bula dos EUA | Frase sobre a falta de dados do mecanismo de ação substituída por um trecho com fonte | [DailyMed: Livalo (pitavastatin calcium) prescribing information, Kowa Pharmaceuticals America, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=44dcbf97-99ec-427c-ba50-207e0069d6d2) |
| 2026-11-24 | Removido: “; os 5 principais estão listados acima (os demais: 100431110, Pitavastatina Cálcica, e 109740346, Livalo)” | Corrigido | [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-12-25 | Resumo dos fatos dos registros da ANVISA no Brasil (contagem sobre 7 registros vigentes) | Seção com fontes acrescentada | [ANVISA — dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-12-25 | Ensaios registrados no Brasil: 1 (selecionados no ClinicalTrials.gov pelo país do centro de pesquisa) | Seção com fontes acrescentada | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Aviso de isenção de responsabilidade

Este conteúdo é apenas para fins de pesquisa e não constitui aconselhamento médico.
É necessária validação clínica antes de qualquer aplicação clínica.

---


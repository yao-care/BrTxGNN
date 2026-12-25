---
layout: default
title: Rasburicase
parent: Apenas Predição do Modelo (L5)
nav_order: 560
evidence_level: L5
indication_count: 10
monitor_inn: "RASBURICASE"
predicted_indications: ["hypouricemia, renal", "hypoxanthine guanine phosphoribosyltransferase partial deficiency", "hepatic porphyria", "idiopathic copper-associated cirrhosis", "early-onset familial noncirrhotic portal hypertension", "primitive portal vein thrombosis", "hepatopulmonary syndrome", "hepatoportal sclerosis", "renal tubular acidosis", "disorder of phenylalanine metabolism"]
last_modified_at: 2026-11-24
description: "Rasburicase: nova indicação prevista, Hipouricemia Renal (hypouricemia, renal) (nível de evidência L5). No Brasil, registros na ANVISA: 3 (ativos: 1)"
---

# Rasburicase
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

## Rasburicase: Hipouricemia Renal (hypouricemia, renal)
{: .text-alpha }

## Resumo em Uma Frase

Rasburicase é uma enzima urato oxidase recombinante, originalmente associada ao tratamento da hiperuricemia.
O modelo TxGNN prevê que pode ser eficaz para **Hipouricemia Renal (hypouricemia, renal)**, mas atualmente há **0 ensaios clínicos** e **0 publicações** apoiando esta direção. A previsão não tem respaldo mecanístico plausível.

## Visão Geral Rápida

| Item | Conteúdo |
|------|------|
| Indicação Original | Não consta nos dados locais |
| Nova Indicação Prevista | Hipouricemia Renal (hypouricemia, renal) |
| Pontuação de Previsão TxGNN | 0.9999 |
| Nível de Evidência | L5 |
| Situação no Mercado Brasileiro | Comercializado (registros ativos: 1 de 3) |
| Número de Registros | 3 (ativos: 1) |
| Decisão Recomendada | Hold |

## Por que Esta Previsão é Razoável?

Segundo a seção “Mechanism of Action” da bula aprovada pela FDA dos EUA (Prescribing Information) para Rasburicase (tradução não oficial): “Em humanos, o ácido úrico é a etapa final da via catabólica das purinas. A rasburicase catalisa a oxidação enzimática do ácido úrico, pouco solúvel, em um metabólito inativo e mais solúvel (alantoína).” Texto original em inglês: "In humans, uric acid is the final step in the catabolic pathway of purines. Rasburicase catalyzes enzymatic oxidation of poorly soluble uric acid into an inactive and more soluble metabolite (allantoin)." ([DailyMed: Elitek (rasburicase) prescribing information, Sanofi-Aventis U.S. LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=0ae10bc4-6b65-402f-9db5-2d7753054922), versão de 2026-07-30; acessado em 2026-11-19). Segundo informações conhecidas, a rasburicase é uma urato oxidase recombinante que converte o ácido úrico em alantoína, reduzindo o ácido úrico sérico. Sua eficácia na hiperuricemia decorre exatamente dessa ação.

A hipouricemia renal é uma condição em que o ácido úrico sérico já é baixo, por defeito na reabsorção renal de urato (por exemplo, variantes de SLC22A12/URAT1 ou SLC2A9). Reduzir ainda mais o urato seria mecanisticamente contraproducente e potencialmente prejudicial. **A pontuação alta vem do modelo TxGNN (deep learning) e pode refletir semelhanças que o modelo aprendeu entre doenças relacionadas, não evidência biológica**, e não um vínculo terapêutico racional.

As demais previsões entre as dez primeiras também carecem de respaldo. A deficiência parcial de HPRT (rank 2) é a única com relação conceitual com o ácido úrico, mas a rasburicase não corrige o defeito enzimático nem as manifestações neurológicas. Além disso, é de uso intravenoso, com limitações de imunogenicidade e risco de hemólise e metemoglobinemia na deficiência de G6PD. As previsões para porfiria hepática, esclerose hepatoportal, síndrome hepatopulmonar, hipertensão portal familiar de início precoce, trombose primária da veia porta, cirrose associada ao cobre, acidose tubular renal e distúrbios do metabolismo da fenilalanina não têm mecanismo identificado e parecem refletir associações de rede.

## Previsões Adicionais do Modelo (sem evidências)

| Posição | Doença prevista | Pontuação TxGNN | Avaliação |
|------|------|------|------|
| 2 | Deficiência parcial de HPRT | 0,9997 | Relevância conceitual limitada; uso crônico impraticável |
| 3 | Porfiria hepática | 0,9997 | Sem vínculo mecanístico |
| 4 | Esclerose hepatoportal | 0,9997 | Sem mecanismo plausível |
| 5 | Síndrome hepatopulmonar | 0,9997 | Sem mecanismo conhecido |
| 6 | Hipertensão portal familiar não cirrótica de início precoce | 0,9997 | Sem racional |
| 7 | Trombose primária da veia porta | 0,9997 | Sem vínculo com urato oxidase |
| 8 | Cirrose idiopática associada ao cobre | 0,9997 | Sem efeito conhecido no metabolismo do cobre |
| 9 | Acidose tubular renal | 0,9985 | Sem ação conhecida; associação indireta |
| 10 | Distúrbio do metabolismo da fenilalanina | 0,9983 | Sem suporte mecanístico ou clínico |

<!-- review:begin br-lt-20261225-rasburicase-1 -->

## Ensaios clínicos registrados no Brasil

Esta tabela lista os ensaios clínicos intervencionais registrados no ClinicalTrials.gov que indicam Rasburicase como intervenção estudada e que têm pelo menos um centro de pesquisa no Brasil. Ela não é a mesma coisa que a seção “Evidências de Ensaios Clínicos” desta página: aquela seção trata dos ensaios das indicações previstas pelo modelo, sem filtro de país, enquanto esta tabela responde se o medicamento tem ensaios registrados no Brasil. Os títulos dos ensaios e os nomes dos centros são transcritos do registro e não foram traduzidos. O registro de um ensaio não é evidência de que o medicamento funcione para aquela indicação e não altera o nível de evidência nem a recomendação desta página.

| Número de registro | Título do ensaio | Fase | Situação | Participantes | Centro de pesquisa no Brasil | Período |
|------|------|------|------|------|------|------|
| [NCT00302653](https://clinicaltrials.gov/study/NCT00302653) | Rasburicase in Tumor Lysis Syndrome | Phase 4 | Completed | 33 | Sanofi-aventis administrative office | 2006-02 |

Fonte: ClinicalTrials.gov (filtro AREA[LocationCountry]Brazil AND AREA[StudyType]INTERVENTIONAL); 1 registro encontrado, 1 exibido, em ordem de fase e número de participantes. Consultado em 2026-12-25.

<!-- review:end br-lt-20261225-rasburicase-1 -->

## Informações de Comercialização no Brasil

<!-- licenses:begin -->

| Registro | Produto | Empresa detentora | Situação |
|------|------|------|------|
| 183260411 | FASTURTEC | SANOFI MEDLEY FARMACÊUTICA LTDA. | Ativo |
| 113001076 | FASTURTEC | SANOFI-AVENTIS FARMACÊUTICA LTDA | Cancelado |
| 120330241 | FASTURTEC | SANOFI - SYNTHELABO FARMACÊUTICA LTDA | Cancelado |

<!-- licenses:end -->

<!-- review:begin br-lf-20261225-rasburicase-1 -->

## Resumo dos fatos dos registros no Brasil

Esta tabela é gerada pelo programa a partir dos dados abertos de medicamentos da ANVISA usados neste relatório. Os dados de Rasburicase têm 3 registros: 1 vigente(s) e 2 cancelado(s). Os números da tabela contam apenas os registros vigentes, e o texto da coluna de itens é transcrito da ANVISA, sem tradução.

| Categoria | Item (como consta na ANVISA) | Registros vigentes |
|------|------|------|
| Classe terapêutica | OUTROS PRODS NAO ENQUADRADOS EM CLASSE TERAPEUTICA ESPECIF | 1 |
| Categoria regulatória | Biológico | 1 |
| Composição | Monofármaco | 1 |
| Empresa detentora | 10588595001092 - SANOFI MEDLEY FARMACÊUTICA LTDA. | 1 |

Fonte: dados abertos de medicamentos da ANVISA, conforme os dados usados neste relatório; contagem sobre 1 registro vigente. O programa recalcula esta tabela sempre que os dados de registro mudam. Consultado em 2026-12-25.

<!-- review:end br-lf-20261225-rasburicase-1 -->

## Considerações de Segurança

- **Interações Medicamentosas** (13 registradas, fonte: DDInter):
  - **Maior gravidade**: prilocaína e ácido nitroso.
  - **Gravidade moderada**: idelalisibe e anestésicos locais, como tetracaína (oftálmica e tópica), lidocaína (tópica e oftálmica), benzocaína, cocaína (tópica e nasal), proparacaína, oxibuprocaína e cinchocaína.
- **Riscos adicionais** (do raciocínio da previsão): risco de hemólise e metemoglobinemia em pacientes com deficiência de G6PD, e imunogenicidade (anticorpos antifármaco) em uso repetido.

Para advertências e contraindicações formais, consulte a bula.

## Conclusão e Próximos Passos

**Decisão: Hold**

**Justificativa:**
- Não há ensaios clínicos nem literatura para nenhuma das indicações previstas (nível L5). Para a principal (hipouricemia renal), o mecanismo indica efeito contraproducente, e a pontuação alta vem do modelo TxGNN (deep learning) e pode refletir semelhanças aprendidas entre doenças relacionadas, não evidência biológica.

**Para prosseguir, é necessário:**
- Obter e analisar a bula na ANVISA (advertências e contraindicações), hoje uma lacuna bloqueante.
- Obter dados do mecanismo de ação na DrugBank.
- Reavaliar as previsões de forma crítica, e só considerar a deficiência parcial de HPRT, se houver, com revisão de especialista e evidência pré-clínica ou clínica.
- Avaliar a viabilidade regulatória e de acesso.

<!-- review:begin br-lic-20261124c-rasburicase-1 -->

> **Correção de verificação (2026-11-24)**: Texto original: “de acesso, já que não há registro no Brasil.” Corrigido conforme os dados abertos de medicamentos da ANVISA: o medicamento tem registros no Brasil (válidos e cancelados), listados na tabela da seção de informações de comercialização; os números atualizados estão no resumo rápido. Só foi retirada a premissa errada; o restante do texto não foi alterado. Fonte: [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv).

<!-- review:end br-lic-20261124c-rasburicase-1 -->

<!-- review:begin log -->

## Registro de verificação

Abaixo está o registro de verificação desta página: afirmações conferidas com os dados oficiais de registro (dados abertos de medicamentos da ANVISA). As correções se limitam a fatos básicos; as previsões do modelo, os níveis de evidência e as conclusões não foram reescritos. A frase que dizia não haver dados sobre o mecanismo de ação foi substituída por um trecho da bula oficial ou da base de dados citada (com tradução não oficial).

| Data da verificação | Item | Ação | Fonte |
|------|------|------|------|
| 2026-11-19 | Frase “não há dados sobre o mecanismo de ação” substituída por trecho da bula dos EUA | Frase sobre a falta de dados do mecanismo de ação substituída por um trecho com fonte | [DailyMed: Elitek (rasburicase) prescribing information, Sanofi-Aventis U.S. LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=0ae10bc4-6b65-402f-9db5-2d7753054922) |
| 2026-11-24 | “de acesso, já que não há registro no Brasil.” → “de acesso.” | Corrigido | [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-12-25 | Resumo dos fatos dos registros da ANVISA no Brasil (contagem sobre 1 registro vigente) | Seção com fontes acrescentada | [ANVISA — dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-12-25 | Ensaios registrados no Brasil: 1 (selecionados no ClinicalTrials.gov pelo país do centro de pesquisa) | Seção com fontes acrescentada | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Aviso de isenção de responsabilidade

Este conteúdo é apenas para fins de pesquisa e não constitui aconselhamento médico.
É necessária validação clínica antes de qualquer aplicação clínica.

---


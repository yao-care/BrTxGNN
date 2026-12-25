---
layout: default
title: Lactic Acid
parent: Apenas Predição do Modelo (L5)
nav_order: 385
evidence_level: L5
indication_count: 5
last_modified_at: 2026-11-24
description: "Lactic Acid: nova indicação prevista, Coarctação atípica da aorta (atypical coarctation of aorta) (nível de evidência L5). Indicação original: Demulcentes e outros medicamentos de uso oral para trata…"
monitor_inn: "lactic acid"
predicted_indications: ["atypical coarctation of aorta", "aortic malformation", "non-syndromic esophageal malformation", "amenorrhea (disease)", "dry eye syndrome"]
---

# Lactic Acid
{: .fs-9 }

Nível de evidência: **L5** | Indicações previstas: **5** 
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

## Ácido Lático: De demulcente orofaríngeo para coarctação atípica da aorta
{: .text-alpha }

## Resumo em Uma Frase

O ácido lático (marca MALVATRICIN no Brasil) foi originalmente usado como demulcente de uso oral para o tratamento da orofaringe.
O modelo TxGNN prevê que pode ser eficaz para **coarctação atípica da aorta (atypical coarctation of aorta)**, mas atualmente há **0 ensaios clínicos** e **0 publicações** apoiando esta direção específica. A previsão se baseia apenas no modelo computacional.

## Visão Geral Rápida

| Item | Conteúdo |
|------|------|
| Indicação Original | Demulcentes e outros medicamentos de uso oral para tratamento da orofaringe |
| Nova Indicação Prevista | Coarctação atípica da aorta (atypical coarctation of aorta) |
| Pontuação de Previsão TxGNN | 0,9959 |
| Nível de Evidência | L5 |
| Situação no Mercado Brasileiro | Comercializado (registros ativos: 1 de 1) |
| Número de Registros | 1 (ativos: 1) |
| Decisão Recomendada | Hold |

## Por que Esta Previsão é Razoável?

Segundo o ChEMBL (EMBL-EBI), o mecanismo de ação registrado para Lactic Acid é (tradução não oficial): “Agente redutor de pH”. Texto original em inglês: "pH lowering agent" ([ChEMBL CHEMBL1200559 (lactic acid): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1200559), CC BY-SA 3.0; acessado em 2026-11-19). O ácido lático é um metabólito endógeno, e seu uso original (demulcente para a orofaringe) é de ação local e sintomática.

Os dados compilados para este relatório não sustentam um vínculo mecanístico. A coarctação da aorta é um defeito vascular estrutural congênito, e o ácido lático não tem papel conhecido na sua patogênese ou tratamento. A pontuação alta do TxGNN (0,9959) reflete uma previsão do modelo TxGNN (aprendizado profundo), sem validação experimental ou clínica. A indicação original e a nova indicação não guardam relação entre si.

**Outras indicações previstas (todas sem evidência sólida):**

| Posição | Indicação prevista | Pontuação TxGNN | Nível de Evidência | Comentário |
|------|------|------|------|------|
| 2 | Malformação aórtica | 0,9935 | L5 | 14 publicações recuperadas, nenhuma trata o ácido lático como terapia (cirurgia cardíaca pediátrica, stents biodegradáveis, biomarcadores). Provável correspondência apenas por palavras-chave. |
| 3 | Malformação esofágica não sindrômica | 0,9923 | L5 | Sem ensaios nem literatura. |
| 4 | Amenorreia | 0,9916 | L5 | Um único estudo observacional em babuínos (microbiota vaginal); associação indireta. |
| 5 | Síndrome do olho seco | 0,9913 | L4 | Estudos pré-clínicos com bactérias do ácido lático, não com o ácido lático em si. É a hipótese de pesquisa mais plausível, ainda que fraca. |

## Evidências de Ensaios Clínicos

Atualmente não há ensaios clínicos relacionados registrados.

## Evidências da Literatura

Para a indicação principal (coarctação atípica da aorta), atualmente não há literatura relacionada.

Para a segunda indicação prevista (malformação aórtica), foram recuperadas publicações, mas nenhuma avalia o ácido lático como tratamento. As mais representativas:

| PMID | Ano | Tipo | Periódico | Principais Achados |
|------|-----|------|------|---------|
| [23791497](https://pubmed.ncbi.nlm.nih.gov/23791497/) | 2013 | RCT | J Cardiothorac Vasc Anesth | Estratégia combinada de ultrafiltração em cirurgia cardíaca pediátrica; não avalia o ácido lático |
| [3367436](https://pubmed.ncbi.nlm.nih.gov/3367436/) | 1988 | Pré-clínico (animal) | J Vasc Surg | Metabolismo da parede aórtica e aterosclerose experimental em coelhos com coarctação |
| [32382764](https://pubmed.ncbi.nlm.nih.gov/32382764/) | 2020 | Relato de caso | Pediatr Cardiol | Microplaca absorvível de poli-L-lático para broncomalácia em cardiopatia congênita (material de dispositivo) |
| [31714687](https://pubmed.ncbi.nlm.nih.gov/31714687/) | 2020 | Série de casos | Catheter Cardiovasc Interv | Dispositivo biodegradável de PLLA para fechamento de comunicação interatrial |
| [25157439](https://pubmed.ncbi.nlm.nih.gov/25157439/) | 2015 | Pré-clínico (animal) | Catheter Cardiovasc Interv | Stent biodegradável de PLLA na aorta descendente de coelhos |

Os demais trabalhos recuperados tratam de endocardite, biomarcadores perioperatórios e fatores de risco em cirurgia cardíaca, sem relação terapêutica com o ácido lático.

<!-- review:begin br-lt-20261225-lactic_acid-1 -->

## Ensaios clínicos registrados no Brasil

Esta tabela lista os ensaios clínicos intervencionais registrados no ClinicalTrials.gov que indicam Lactic Acid como intervenção estudada e que têm pelo menos um centro de pesquisa no Brasil. Ela não é a mesma coisa que a seção “Evidências de Ensaios Clínicos” desta página: aquela seção trata dos ensaios das indicações previstas pelo modelo, sem filtro de país, enquanto esta tabela responde se o medicamento tem ensaios registrados no Brasil. Os títulos dos ensaios e os nomes dos centros são transcritos do registro e não foram traduzidos. O registro de um ensaio não é evidência de que o medicamento funcione para aquela indicação e não altera o nível de evidência nem a recomendação desta página.

| Número de registro | Título do ensaio | Fase | Situação | Participantes | Centro de pesquisa no Brasil | Período |
|------|------|------|------|------|------|------|
| [NCT00881374](https://clinicaltrials.gov/study/NCT00881374) | Dermacyd Infantile (Lactic Acid)- Compatibility. | Phase 4 | Completed | 50 | Sanofi-Aventis Administrative Office | 2009-02 – 2009-03 |
| [NCT00881270](https://clinicaltrials.gov/study/NCT00881270) | Dermacyd Infantile - Acceptability. | Phase 4 | Completed | 31 | Sanofi-Aventis Administrative Office | 2009-03 – 2009-03 |
| [NCT00881348](https://clinicaltrials.gov/study/NCT00881348) | Dermacyd Infantile (Lactic Acid) - Photo Evaluation. | Phase 4 | Completed | 25 | Sanofi-Aventis Administrative Office | 2009-02 – 2009-03 |
| [NCT01158365](https://clinicaltrials.gov/study/NCT01158365) | Dermacyd in Odor Reducing. | Phase 3 | Completed | 230 | Sanofi-Aventis Investigational Site Number 076-001 | 2010-07 – 2010-12 |
| [NCT01126606](https://clinicaltrials.gov/study/NCT01126606) | Comparative Safety and Efficacy Evaluation Between Dermacyd Silver and Glycerine Vegetal Soap Granado Traditional | Phase 3 | Completed | 70 | Sanofi-Aventis Administrative Office | 2010-08 – 2010-11 |
| [NCT00933504](https://clinicaltrials.gov/study/NCT00933504) | Dermacyd Silver Floral (Lactic Acid) - Compatibility - Stay on Floral | Phase 3 | Completed | 55 | Sanofi-Aventis Administrative Office | 2009-06 – 2009-07 |
| [NCT00933712](https://clinicaltrials.gov/study/NCT00933712) | Dermacyd Silver Floral (Lactic Acid) - Compatibility. | Phase 3 | Completed | 55 | Sanofi-Aventis Administrative Office | 2009-06 – 2009-07 |
| [NCT00933907](https://clinicaltrials.gov/study/NCT00933907) | Dermacyd PH_DESILSTY_FR (Lactic Acid) - Compatibility - Stay on Frutal | Phase 3 | Completed | 55 | Sanofi-Aventis Administrative Office | 2009-06 – 2009-07 |
| [NCT00933946](https://clinicaltrials.gov/study/NCT00933946) | Dermacyd Silver Frutal (Lactic Acid) - Compatibility. | Phase 3 | Completed | 55 | Sanofi-Aventis Administrative Office | 2009-06 – 2009-07 |
| [NCT00783861](https://clinicaltrials.gov/study/NCT00783861) | Dermacyd Femina (Lactic Acid) Pocket BR - Compatibility | Phase 3 | Completed | 54 | Sanofi-Aventis Administrative Office | 2008-10 |
| [NCT00784121](https://clinicaltrials.gov/study/NCT00784121) | Dermacyd Breeze (Lactic Acid) Pocket BR - Compatibility | Phase 3 | Completed | 54 | Sanofi-Aventis Administrative Office | 2008-10 |
| [NCT00784160](https://clinicaltrials.gov/study/NCT00784160) | Dermacyd PH_DETINBACK Tangerine Mix (Lactic Acid)- Compatibility | Phase 3 | Completed | 53 | Sanofi-Aventis Administrative Office | 2008-07 – 2008-09 |

Fonte: ClinicalTrials.gov (filtro AREA[LocationCountry]Brazil AND AREA[StudyType]INTERVENTIONAL); 52 registros encontrados, 12 exibidos, em ordem de fase e número de participantes. Consultado em 2026-12-25.

<!-- review:end br-lt-20261225-lactic_acid-1 -->

## Informações de Comercialização no Brasil

<!-- licenses:begin -->

| Registro | Produto | Situação |
|------|------|------|
| 101430024 | MALVATRICIN | Ativo |

<!-- licenses:end -->

<!-- review:begin br-lf-20261225-lactic_acid-1 -->

## Resumo dos fatos dos registros no Brasil

Esta tabela é gerada pelo programa a partir dos dados abertos de medicamentos da ANVISA usados neste relatório. Os dados de Lactic Acid têm 1 registro: 1 vigente(s) e 0 cancelado(s). Os números da tabela contam apenas os registros vigentes, e o texto da coluna de itens é transcrito da ANVISA, sem tradução.

| Categoria | Item (como consta na ANVISA) | Registros vigentes |
|------|------|------|
| Classe terapêutica | DEMULCENTES E OUTROS MEDS. USO ORAL P/ TRATAM. OROFARINGE | 1 |

Fonte: dados abertos de medicamentos da ANVISA, conforme os dados usados neste relatório; contagem sobre 1 registro vigente. O programa recalcula esta tabela sempre que os dados de registro mudam. Consultado em 2026-12-25.

<!-- review:end br-lf-20261225-lactic_acid-1 -->

## Considerações de Segurança

**Interações Medicamentosas:** foram identificadas 17 interações (base DDInter), todas de gravidade moderada ou leve.

- **Moderadas:** tetraciclinas (doxiciclina, tetraciclina, minociclina, demeclociclina, oxitetraciclina), ácido acetilsalicílico, salicilato de sódio, efedrina (inclusive nasal) e pseudoefedrina.
- **Leves:** sulfonilureias (clorpropamida, tolazamida, glipizida, glibenclamida, acetoexamida, tolbutamida) e metotrexato.

Não há dados de advertências e contraindicações da bula para este produto. Consulte a bula para as demais informações de segurança.

## Conclusão e Próximos Passos

**Decisão: Hold**

**Justificativa:**
- A previsão principal tem apenas suporte computacional (L5), sem ensaios clínicos nem literatura pertinente, e não há vínculo mecanístico plausível entre o ácido lático e uma malformação vascular estrutural.

<!-- review:begin br-lic-20261106-lactic_acid-1 -->

> **Correção de verificação (2026-11-06)**: Texto original: “A previsão principal tem apenas suporte computacional (L5), sem ensaios clínicos nem literatura pertinente, e não há vínculo mecanístico plausível entre o ácido lático e uma malformação vascular estrutural. Além disso, o único registro no Brasil está cancelado.” Removido: a afirmação de que os registros estariam cancelados, vencidos ou inválidos não correspondia aos dados de registro (dados abertos de medicamentos da ANVISA, em 2026-11-06). Os números atualizados de registros estão no resumo rápido e nas informações de comercialização. Fonte: [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv).

<!-- review:end br-lic-20261106-lactic_acid-1 -->

**Para prosseguir, é necessário:**
- Obter dados do mecanismo de ação (por exemplo, via DrugBank).
- Obter a bula na ANVISA para avaliar advertências e contraindicações, etapa que bloqueia a triagem de segurança.
- Se houver interesse em explorar hipóteses, priorizar a **síndrome do olho seco** (L4) como questão de pesquisa, com avaliação prévia de segurança ocular, dado o potencial irritante do ácido lático na superfície ocular.
- Verificar a compatibilidade de via de administração entre o uso original (oral) e qualquer nova indicação.

<!-- review:begin log -->

## Registro de verificação

Abaixo está o registro de verificação desta página: afirmações conferidas com os dados oficiais de registro (dados abertos de medicamentos da ANVISA). As correções se limitam a fatos básicos; as previsões do modelo, os níveis de evidência e as conclusões não foram reescritos. A frase que dizia não haver dados sobre o mecanismo de ação foi substituída por um trecho da bula oficial ou da base de dados citada (com tradução não oficial).

| Data da verificação | Item | Ação | Fonte |
|------|------|------|------|
| 2026-11-06 | Removido: “Além disso, o único registro no Brasil está cancelado” | Corrigido (revisado em 2026-11-24; versão anterior guardada no registro) | [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-11-12 | Tabela: registro 101430024 (MALVATRICIN) está ativo, não cancelado | Substituído pela tabela de registros gerada por programa (antes: Corrigido) | [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-11-19 | Frase “não há dados sobre o mecanismo de ação” substituída por trecho da base de dados ChEMBL | Frase sobre a falta de dados do mecanismo de ação substituída por um trecho com fonte (revisado em 2026-11-20; versão anterior guardada no registro) | [ChEMBL CHEMBL1200559 (lactic acid): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1200559) |
| 2026-12-25 | Resumo dos fatos dos registros da ANVISA no Brasil (contagem sobre 1 registro vigente) | Seção com fontes acrescentada | [ANVISA — dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-12-25 | Ensaios registrados no Brasil: 12 (selecionados no ClinicalTrials.gov pelo país do centro de pesquisa) | Seção com fontes acrescentada | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Aviso de isenção de responsabilidade

Este conteúdo é apenas para fins de pesquisa e não constitui aconselhamento médico.
É necessária validação clínica antes de qualquer aplicação clínica.

---


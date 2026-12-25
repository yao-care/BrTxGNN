---
layout: default
title: Mycophenolate De Sodium
parent: Apenas Predição do Modelo (L5)
nav_order: 645
evidence_level: L5
indication_count: 10
drugbank_id: DB01024
monitor_inn: "Mycophenolic acid"
predicted_indications: ["hemoglobinopathy", "migraine disorder", "migraine with brainstem aura", "partial deletion of the short arm of chromosome 16", "beta-thalassemia with other manifestations", "pyropoikilocytosis, hereditary", "hemolytic anemia due to glucophosphate isomerase deficiency", "pyruvate kinase deficiency of red cells", "rheumatoid arthritis", "antithrombin deficiency type 2"]
last_modified_at: 2026-12-22
description: "Mycophenolate De Sodium: nova indicação prevista, Hemoglobinopatia (hemoglobinopathy) (nível de evidência L5). Indicação original: AGENTE IMUNOSUPRESSOR"
---

# Mycophenolate De Sodium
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

## Mycophenolate De Sodium: Hemoglobinopatia (hemoglobinopathy)
{: .text-alpha }

## Resumo em Uma Frase

O micofenolato de sódio é um agente imunossupressor, comercializado no Brasil com essa classificação. O modelo TxGNN prevê que ele possa ser útil para **hemoglobinopatia (hemoglobinopathy)**, mas a previsão tem apoio direto muito limitado: **1 ensaio clínico** (que testa outro fármaco) e **1 publicação** de modelagem farmacocinética em talassemia pediátrica.

## Visão Geral Rápida

| Item | Conteúdo |
|------|------|
| Indicação Original | AGENTE IMUNOSUPRESSOR |
| Nova Indicação Prevista | Hemoglobinopatia (hemoglobinopathy) |
| Pontuação de Previsão TxGNN | 0.9960 |
| Nível de Evidência | L5 |
| Situação no Mercado Brasileiro | Comercializado (registros ativos: 6 de 6) |
| Número de Registros | 6 (ativos: 6) |
| Decisão Recomendada | Hold |

## Por que Esta Previsão é Razoável?

Os dados compilados para este relatório não trazem o mecanismo de ação detalhado do fármaco. Segundo a literatura associada, o ácido micofenólico (forma ativa) inibe a inosina monofosfato desidrogenase (IMPDH), enzima-chave da síntese de novo de nucleotídeos de guanina, o que reduz de forma relativamente seletiva a proliferação de linfócitos T e B.

Nas hemoglobinopatias, como a talassemia, essa ação imunossupressora é relevante principalmente no transplante alogênico de células-tronco hematopoéticas, em que a imunossupressão ajuda a prevenir a doença do enxerto contra o hospedeiro (GVHD) e a rejeição do enxerto. Trata-se de um papel de suporte, e não de ação modificadora da doença de base (defeito da hemoglobina).

A única publicação identificada é um estudo de 2025 de modelagem farmacocinética populacional, com recomendações de dose do micofenolato de mofetila em uso off-label por crianças com talassemia submetidas a transplante. Ele indica uso na prática, mas não demonstra eficácia. Além disso, esse estudo trata do micofenolato de mofetila (outro sal/pró-fármaco do mesmo princípio ativo), e não do micofenolato de sódio, e aborda talassemia, não a categoria ampla de hemoglobinopatia como tal. Por isso, o nível de evidência foi fixado em L5.

## Evidências de Ensaios Clínicos

| Número do Ensaio | Fase | Status | Participantes | Principais Achados |
|---------|------|------|------|---------|
| [NCT02342145](https://clinicaltrials.gov/study/NCT02342145) | Phase 4 | Concluído | 205 | Basiliximabe na prevenção de GVHD aguda em transplante alogênico de células-tronco de doador não aparentado para talassemia maior. O fármaco testado é o basiliximabe, não o micofenolato; relevância apenas indireta. |

## Evidências da Literatura

| PMID | Ano | Tipo | Periódico | Principais Achados |
|------|-----|------|------|---------|
| [39891881](https://pubmed.ncbi.nlm.nih.gov/39891881/) | 2025 | Modelagem farmacocinética / recomendação de dose | European Journal of Drug Metabolism and Pharmacokinetics | Modelo farmacocinético populacional para propor esquemas de dose de micofenolato de mofetila off-label em crianças com talassemia submetidas a transplante de células-tronco hematopoéticas, para prevenção de GVHD. Não avalia eficácia. |

## Informações de Comercialização no Brasil

<!-- licenses:begin -->

| Registro | Produto | Situação |
|------|------|------|
| 100680897 | MYFORTIC | Ativo |
| 102351131 | MICOFENOLATO DE SÓDIO | Ativo |
| 102980544 | MICOFENOLATO DE SÓDIO | Ativo |
| 112080082 | MICOFENOLATO DE SODIO | Ativo |
| 155370043 | MICOFENOLATO DE SÓDIO | Ativo |
| 198830006 | MICOFENOLATO DE SÓDIO | Ativo |

<!-- licenses:end -->

<!-- review:begin br-lf-20261225-mycophenolate_de_sodium-1 -->

## Resumo dos fatos dos registros no Brasil

Esta tabela é gerada pelo programa a partir dos dados abertos de medicamentos da ANVISA usados neste relatório. Os dados de Mycophenolate De Sodium têm 6 registros: 6 vigentes e 0 cancelados. Os números da tabela contam apenas os registros vigentes, e o texto da coluna de itens é transcrito da ANVISA, sem tradução.

| Categoria | Item (como consta na ANVISA) | Registros vigentes |
|------|------|------|
| Classe terapêutica | AGENTE IMUNOSUPRESSOR | 6 |

Fonte: dados abertos de medicamentos da ANVISA, conforme os dados usados neste relatório; contagem sobre os 6 registros vigentes. O programa recalcula esta tabela sempre que os dados de registro mudam. Consultado em 2026-12-25.

<!-- review:end br-lf-20261225-mycophenolate_de_sodium-1 -->

## Considerações de Segurança

Consulte a bula para informações de segurança. Não foram encontradas interações medicamentosas registradas nos dados compilados.

## Conclusão e Próximos Passos

**Decisão: Hold**

**Justificativa:**
- Não há estudo que avalie diretamente o micofenolato de sódio em hemoglobinopatia: o único ensaio testa outro fármaco e a única publicação é de farmacocinética em talassemia com outro sal do princípio ativo. O papel plausível é apenas de imunossupressão de suporte no transplante, não de tratamento da doença.

**Para prosseguir, é necessário:**
- Obter e analisar a bula na ANVISA (advertências e contraindicações), lacuna que impede a triagem de segurança.
- Complementar os dados de mecanismo de ação a partir de fonte farmacológica de referência.
- Buscar estudos clínicos (preferencialmente randomizados) de micofenolato em profilaxia de GVHD em transplante para hemoglobinopatias.
- Definir se o interesse é o uso de suporte em transplante, e não uma ação modificadora da doença, antes de qualquer desenvolvimento.

<!-- review:begin log -->

## Registro de verificação

Abaixo está o registro de verificação desta página: afirmações conferidas com os dados oficiais de registro (dados abertos de medicamentos da ANVISA). As correções se limitam a fatos básicos; as previsões do modelo, os níveis de evidência e as conclusões não foram reescritos.

| Data da verificação | Item | Ação | Fonte |
|------|------|------|------|
| 2026-12-25 | Resumo dos fatos dos registros da ANVISA no Brasil (contagem sobre 6 registros vigentes) | Seção com fontes acrescentada | [ANVISA — dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |

<!-- review:end log -->

## Aviso de isenção de responsabilidade

Este conteúdo é apenas para fins de pesquisa e não constitui aconselhamento médico.
É necessária validação clínica antes de qualquer aplicação clínica.

---


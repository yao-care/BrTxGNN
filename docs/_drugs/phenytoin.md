---
layout: default
title: Phenytoin
parent: Apenas Predição do Modelo (L5)
nav_order: 524
drugbank_id: DB00252
evidence_level: L5
indication_count: 3
last_modified_at: 2026-11-24
description: "Phenytoin: nova indicação prevista, Neoplasia do nervo trigêmeo (trigeminal nerve neoplasm) (nível de evidência L5). Indicação original: Anticonvulsivantes"
monitor_inn: "PHENYTOIN"
predicted_indications: ["trigeminal nerve neoplasm", "trigeminal neuralgia", "beta-ketothiolase deficiency"]
---

# Phenytoin
{: .fs-9 }

Nível de evidência: **L5** | Indicações previstas: **3** 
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

## Fenitoína: Do anticonvulsivante à neoplasia do nervo trigêmeo (previsão do modelo)
{: .text-alpha }

## Resumo em Uma Frase

A fenitoína (phenytoin) é um anticonvulsivante, registrado no Brasil na classe dos "anticonvulsivantes".
O modelo TxGNN (deep learning) prevê, com a maior pontuação (0.9999), que ela poderia ser eficaz para **neoplasia do nervo trigêmeo (trigeminal nerve neoplasm)**, mas **não há ensaios clínicos** e as 2 publicações recuperadas tratam de neuralgia do trigêmeo e síndrome de Sturge-Weber, não de tumores. A pontuação vem do modelo TxGNN e pode refletir semelhanças que o modelo aprendeu entre doenças relacionadas, não evidência biológica. Entre as demais previsões, a **neuralgia do trigêmeo** é a mais bem sustentada (literatura clínica, sem ensaios registrados).

## Visão Geral Rápida

| Item | Conteúdo |
|------|------|
| Indicação Original | Anticonvulsivantes |
| Nova Indicação Prevista | Neoplasia do nervo trigêmeo (trigeminal nerve neoplasm) |
| Pontuação de Previsão TxGNN | 0,9999 |
| Nível de Evidência | L5 |
| Situação no Mercado Brasileiro | Comercializado (registros ativos: 12 de 12) |
| Número de Registros | 12 (ativos: 12) |
| Decisão Recomendada | Hold |

## Por que Esta Previsão é Razoável?

Segundo a seção “Mechanism of Action” da bula aprovada pela FDA dos EUA (Prescribing Information) para Phenytoin (tradução não oficial): “O mecanismo preciso pelo qual a fenitoína exerce seu efeito terapêutico não foi estabelecido, mas acredita-se que envolva o bloqueio dependente de voltagem dos canais de sódio da membrana, resultando em uma redução das descargas neuronais sustentadas de alta frequência.” Texto original em inglês: "The precise mechanism by which phenytoin exerts its therapeutic effect has not been established but is thought to involve the voltage-dependent blockade of membrane sodium channels resulting in a reduction in sustained high-frequency neuronal discharges." ([DailyMed: Extended Phenytoin Sodium (phenytoin sodium) prescribing information, REMEDYREPACK INC.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=363cd347-d25e-42b9-9ce7-30642f3cb353), versão de 2026-06-25; acessado em 2026-11-19). Segundo informações conhecidas, a fenitoína bloqueia canais de sódio dependentes de voltagem, o que explica sua ação anticonvulsivante e seu uso em dor neuropática.

Para a indicação de maior pontuação, **neoplasia do nervo trigêmeo**, não há vínculo mecanístico crível. A fenitoína não tem atividade antineoplásica conhecida contra tumores nervosos. A pontuação alta vem do modelo TxGNN (deep learning) e pode refletir semelhanças que o modelo aprendeu entre doenças relacionadas, como a "neuralgia do trigêmeo", e não evidência biológica. Por isso, a previsão não é considerada razoável como reposicionamento oncológico.

As previsões seguintes são, na prática, extensões dentro da classe antiepiléptica (crises reflexas: miccionais, audiogênicas, por alimentação, por sobressalto, por leitura etc.), com evidência majoritariamente pré-clínica ou de relatos de caso. A **neuralgia do trigêmeo** (pontuação 0,9997, nível L3) é a mais plausível: o bloqueio de sódio reduz a descarga ectópica de alta frequência nas aferências trigeminais, mesmo mecanismo da carbamazepina. A fenitoína seria opção de segunda linha ou de resgate intravenoso agudo; carbamazepina e oxcarbazepina continuam como primeira linha.

## Evidências de Ensaios Clínicos

Atualmente não há ensaios clínicos relacionados registrados.

## Evidências da Literatura

| PMID | Ano | Tipo | Periódico | Principais Achados |
|------|-----|------|------|---------|
| [17997704](https://pubmed.ncbi.nlm.nih.gov/17997704/) | 2007 | Revisão | Expert Rev Neurother | Panorama dos tratamentos clínicos e cirúrgicos da neuralgia do trigêmeo; não trata de neoplasia |
| [9157801](https://pubmed.ncbi.nlm.nih.gov/9157801/) | 1997 | Série de casos | An Esp Pediatr | Experiência com 14 casos de síndrome de Sturge-Weber; não trata de neoplasia do trigêmeo |

Para a neuralgia do trigêmeo (indicação alternativa, não a de maior pontuação), a literatura recuperada inclui a diretriz da Academia Europeia de Neurologia (2019), uma análise retrospectiva de 144 casos de lacosamida e fenitoína intravenosas em exacerbações agudas (2022), uma coorte retrospectiva de fenitoína IV como resgate (2020) e uma revisão crítica (2017) que sugere evidência fraca para a fenitoína em comparação com a carbamazepina.

## Informações de Comercialização no Brasil

 Principais registros:

<!-- review:begin br-lic-20261124b-phenytoin-1 -->

> **Correção de verificação (2026-11-24)**: Texto original: “Principais registros (máximo de 5):” Removido: a frase descrevia quantos registros a tabela antiga mostrava; a tabela de registros desta seção agora é gerada por programa a partir dos dados abertos de medicamentos da ANVISA (os ativos primeiro), e os números atualizados estão no resumo rápido. Fonte: [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv).

<!-- review:end br-lic-20261124b-phenytoin-1 -->

<!-- licenses:begin -->

| Registro | Produto | Situação |
|------|------|------|
| 102980015 | FENITAL | Ativo |
| 102980446 | FENITOINA SODICA | Ativo |
| 102980453 | FENITAL ORAL | Ativo |
| 103700473 | FENITOÍNA | Ativo |
| 103700507 | FENITOÍNA SÓDICA | Ativo |
| 107150095 | DANTALIN | Ativo |
| 107150171 | FENITOÍNA | Ativo |
| 110390036 | FURP - FENITOINA | Ativo |
| 112090023 | FUNED - FENITOÍNA | Ativo |
| 113430171 | FENITOÍNA SÓDICA | Ativo |
| 113430193 | FENITOÍNA | Ativo |
| 178170938 | HIDANTAL | Ativo |

<!-- licenses:end -->

<!-- review:begin br-lic-20261201s-phenytoin-1 -->

> **Correção de verificação (2026-12-01)**: Texto original: “Todos os 12 registros estão válidos (12 de 12 licenças válidas).” Removidos números ou situação fixos dos registros (revisão de 2026-12-01): mudam com os dados semanais da ANVISA; os números e a situação atualizados estão no resumo rápido e na tabela de registros da seção de comercialização. Fonte: [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv).

<!-- review:end br-lic-20261201s-phenytoin-1 -->

<!-- review:begin br-lf-20261225-phenytoin-1 -->

## Resumo dos fatos dos registros no Brasil

Esta tabela é gerada pelo programa a partir dos dados abertos de medicamentos da ANVISA usados neste relatório. Os dados de Phenytoin têm 12 registros: 12 vigente(s) e 0 cancelado(s). Os números da tabela contam apenas os registros vigentes, e o texto da coluna de itens é transcrito da ANVISA, sem tradução.

| Categoria | Item (como consta na ANVISA) | Registros vigentes |
|------|------|------|
| Classe terapêutica | ANTICONVULSIVANTES | 12 |

Fonte: dados abertos de medicamentos da ANVISA, conforme os dados usados neste relatório; contagem sobre 12 registros vigentes. O programa recalcula esta tabela sempre que os dados de registro mudam. Consultado em 2026-12-25.

<!-- review:end br-lf-20261225-phenytoin-1 -->

## Considerações de Segurança

- **Contraindicações (grafo de conhecimento, não texto de bula)**: o grafo associa a fenitoína a contraindicações em síndrome do QT longo e torsades de pointes, insuficiência e doença hepática, encefalopatia hepática, porfiria, doença renal, doença da vesícula biliar, trombocitopenia, neutropenia e agranulocitose, hiperglicemia, diabetes e cetoacidose diabética, lúpus eritematoso sistêmico, hipotensão, apneia do sono, transtornos de ansiedade e dependência de substâncias.
- **Interações Medicamentosas**: 100 interações listadas; as principais retornadas são de nível moderado, com acarbose, famotidina, ranitidina, doxiciclina, hidrocortisona, dexametasona, betametasona, triamcinolona, metformina, pioglitazona, alogliptina, albiglutida, bupropiona, aprepitanto, morfina, omeprazol, metronidazol, colecalciferol e calcifediol. Interação com ácido acetilsalicílico é de nível leve.
- **Pontos da literatura**: casos de trombocitopenia, hiperglicemia/cetoacidose, crises de porfiria, reações cutâneas graves associadas à radioterapia craniana (síndrome EMPACT), hiperplasia gengival e neuropatia periférica. A fenitoína tem índice terapêutico estreito e farmacocinética não linear.

Para as demais advertências, consulte a bula.

## Conclusão e Próximos Passos

**Decisão: Hold**

**Justificativa:**
- A indicação de maior pontuação (neoplasia do nervo trigêmeo) tem apenas previsão do modelo (L5), sem ensaios, sem literatura pertinente e sem vínculo mecanístico. O medicamento é comercializado no Brasil, com 12 registros válidos de 12. A neuralgia do trigêmeo (L3, "Proceed with Guardrails" na avaliação individual) é a direção mais viável, mas como terapia de segunda linha ou resgate.

**Para prosseguir, é necessário:**
- Obter da bula da ANVISA as advertências e contraindicações oficiais (lacuna de dados bloqueante para a triagem de segurança).
- Complementar os dados de mecanismo de ação.
- Se houver interesse, redirecionar a avaliação para neuralgia do trigêmeo, com revisão sistemática da evidência de fenitoína versus carbamazepina/oxcarbazepina e eventual ensaio de resgate IV.
- Verificar a situação regulatória atual no Brasil, e planejar monitoramento de níveis séricos e de interações medicamentosas.

<!-- review:begin br-lic-20261106-phenytoin-1 -->

> **Correção de verificação (2026-11-06)**: Texto original: “Verificar a situação regulatória atual no Brasil, já que não há registro válido, e planejar monitoramento de níveis séricos e de interações medicamentosas.” Removido: a afirmação de que os registros estariam cancelados, vencidos ou inválidos não correspondia aos dados de registro (dados abertos de medicamentos da ANVISA, em 2026-11-06). Os números atualizados de registros estão no resumo rápido e nas informações de comercialização. Fonte: [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv).

<!-- review:end br-lic-20261106-phenytoin-1 -->

<!-- review:begin log -->

## Registro de verificação

Abaixo está o registro de verificação desta página: afirmações conferidas com os dados oficiais de registro (dados abertos de medicamentos da ANVISA). As correções se limitam a fatos básicos; as previsões do modelo, os níveis de evidência e as conclusões não foram reescritos. A frase que dizia não haver dados sobre o mecanismo de ação foi substituída por um trecho da bula oficial ou da base de dados citada (com tradução não oficial).

| Data da verificação | Item | Ação | Fonte |
|------|------|------|------|
| 2026-11-06 | Removido: “já que não há registro válido” | Corrigido (revisado em 2026-11-24; versão anterior guardada no registro) | [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-11-12 | Tabela: registro 110390036 (FURP - FENITOINA) está ativo, não cancelado | Substituído pela tabela de registros gerada por programa (antes: Corrigido) | [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-11-12 | Tabela: registro 103700473 (FENITOÍNA) está ativo, não cancelado | Substituído pela tabela de registros gerada por programa (antes: Corrigido) | [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-11-12 | Tabela: registro 107150171 (FENITOÍNA) está ativo, não cancelado | Substituído pela tabela de registros gerada por programa (antes: Corrigido) | [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-11-12 | Tabela: registro 112090023 (FUNED - FENITOÍNA) está ativo, não cancelado | Substituído pela tabela de registros gerada por programa (antes: Corrigido) | [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-11-12 | Tabela: registro 107150095 (DANTALIN) está ativo, não cancelado | Substituído pela tabela de registros gerada por programa (antes: Corrigido) | [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-11-19 | Frase “não há dados sobre o mecanismo de ação” substituída por trecho da bula dos EUA | Frase sobre a falta de dados do mecanismo de ação substituída por um trecho com fonte | [DailyMed: Extended Phenytoin Sodium (phenytoin sodium) prescribing information, REMEDYREPACK INC.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=363cd347-d25e-42b9-9ce7-30642f3cb353) |
| 2026-11-24 | “Principais registros (máximo de 5):” → “Principais registros:” | Corrigido | [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-12-01 | „Todos os 12 registros estão válidos (12 de 12 licenças válidas).“ → removido | Corrigido | [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-12-25 | Resumo dos fatos dos registros da ANVISA no Brasil (contagem sobre 12 registros vigentes) | Seção com fontes acrescentada | [ANVISA — dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |

<!-- review:end log -->

## Aviso de isenção de responsabilidade

Este conteúdo é apenas para fins de pesquisa e não constitui aconselhamento médico.
É necessária validação clínica antes de qualquer aplicação clínica.

---


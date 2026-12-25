---
layout: default
title: Trihexyphenidyl
parent: Apenas Predição do Modelo (L5)
nav_order: 655
drugbank_id: DB00376
evidence_level: L5
indication_count: 10
last_modified_at: 2026-11-24
description: "Trihexyphenidyl: nova indicação prevista, Transtorno de Déficit de Atenção e Hiperatividade (attention deficit-… (nível de evidência L5). Indicação original: Antiparkinsonianos"
monitor_inn: "Trihexyphenidyl"
predicted_indications: ["attention deficit-hyperactivity disorder", "faciodigitogenital syndrome", "attention deficit hyperactivity disorder, inattentive type", "Rasmussen subacute encephalitis", "PLA2G6-associated neurodegeneration", "congenital disorder of glycosylation with defective fucosylation", "polymicrogyria, perisylvian, with cerebellar hypoplasia and arthrogryposis", "retinal dystrophy with or without extraocular anomalies", "myelitis", "Charcot-Marie-Tooth disease, demyelinating, type 1G"]
---

# Trihexyphenidyl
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

## Triexifenidil: Do parkinsonismo ao transtorno de déficit de atenção e hiperatividade (TDAH)
{: .text-alpha }

## Resumo em Uma Frase

O triexifenidil (trihexyphenidyl) foi originalmente usado como antiparkinsoniano.
O modelo TxGNN prevê que pode ser eficaz para **Transtorno de Déficit de Atenção e Hiperatividade (attention deficit-hyperactivity disorder)**,
mas atualmente há **0 ensaios clínicos** e apenas **1 publicação** indireta (um estudo de coorte sobre tiques associados à distonia, condição diferente do TDAH) relacionada a esta direção.

## Visão Geral Rápida

| Item | Conteúdo |
|------|------|
| Indicação Original | Antiparkinsonianos |
| Nova Indicação Prevista | Transtorno de Déficit de Atenção e Hiperatividade (attention deficit-hyperactivity disorder) |
| Pontuação de Previsão TxGNN | 0,9992 |
| Nível de Evidência | L5 |
| Situação no Mercado Brasileiro | Comercializado (registros ativos: 1 de 1) |
| Número de Registros | 1 (ativos: 1) |
| Decisão Recomendada | Hold |

## Por que Esta Previsão é Razoável?

Segundo a seção “Clinical Pharmacology” da bula aprovada pela FDA dos EUA (Prescribing Information) para Trihexyphenidyl (tradução não oficial): “O Cloridrato de Triexifenidil é o sal de piperidina substituída, cloridrato de 3-(1-piperidil)- 1-fenilciclo-hexil-1-propanol, que exerce um efeito inibitório direto sobre o sistema nervoso parassimpático. Também tem um efeito relaxante sobre a musculatura lisa, exercido tanto diretamente sobre o próprio tecido muscular quanto indiretamente por meio de um efeito inibitório sobre o sistema nervoso parassimpático.” Texto original em inglês: "Trihexyphenidyl Hydrochloride is the substituted piperidine salt, 3-(1-piperidyl)- 1-phenylcyclohexyl-1-propanol hydrochloride, which exerts a direct inhibitory effect upon the parasympathetic nervous system. It also has a relaxing effect on smooth musculature; exerted both directly upon the muscle tissue itself and indirectly through an inhibitory effect upon the parasympathetic nervous system." ([DailyMed: trihexyphenidyl hydrochloride prescribing information, REMEDYREPACK INC.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b60ef86c-b8b6-4530-baaf-d4671ce961af), versão de 2026-07-23; acessado em 2026-11-19). Segundo informações conhecidas, o triexifenidil é um antagonista muscarínico de ação central, seletivo para o receptor M1, e sua utilização em sintomas parkinsonianos está bem estabelecida.

A hipótese por trás da previsão é que o desequilíbrio colinérgico-dopaminérgico no estriado pode estar relacionado à hiperatividade, a tiques e à distonia, que frequentemente coexistem com o TDAH. Essa é, porém, uma ligação indireta: o único artigo recuperado trata do transtorno primário de tiques associado à distonia, que é uma condição distinta do TDAH.

Há ainda um argumento contrário importante: anticolinérgicos podem piorar a atenção e a cognição. Assim, o efeito líquido sobre os sintomas centrais do TDAH é incerto e possivelmente desfavorável. A pontuação muito alta do TxGNN é uma previsão computacional, sem respaldo em dados clínicos.

## Evidências de Ensaios Clínicos

Atualmente não há ensaios clínicos relacionados registrados.

## Evidências da Literatura

| PMID | Ano | Tipo | Periódico | Principais Achados |
|------|-----|------|------|---------|
| [21506147](https://pubmed.ncbi.nlm.nih.gov/21506147/) | 2011 | Coorte | Movement Disorders | Série clínica de pacientes com tiques e distonia persistente, descrevendo a prevalência e as características clínicas dessa síndrome. Não testa o triexifenidil no TDAH. |

## Informações de Comercialização no Brasil

<!-- licenses:begin -->

| Registro | Produto | Situação |
|------|------|------|
| 101180604 | ARTANE | Ativo |

<!-- licenses:end -->

<!-- review:begin br-lf-20261225-trihexyphenidyl-1 -->

## Resumo dos fatos dos registros no Brasil

Esta tabela é gerada pelo programa a partir dos dados abertos de medicamentos da ANVISA usados neste relatório. Os dados de Trihexyphenidyl têm 1 registros: 1 vigentes e 0 cancelados. Os números da tabela contam apenas os registros vigentes, e o texto da coluna de itens é transcrito da ANVISA, sem tradução.

| Categoria | Item (como consta na ANVISA) | Registros vigentes |
|------|------|------|
| Classe terapêutica | ANTIPARKINSONIANOS | 1 |

Fonte: dados abertos de medicamentos da ANVISA, conforme os dados usados neste relatório; contagem sobre os 1 registros vigentes. O programa recalcula esta tabela sempre que os dados de registro mudam. Consultado em 2026-12-25.

<!-- review:end br-lf-20261225-trihexyphenidyl-1 -->

## Considerações de Segurança

- **Contraindicações (com base no grafo de conhecimento do TxGNN, não em texto de bula)**: o grafo associa o fármaco a doenças como glaucoma de ângulo aberto e de ângulo fechado, hiperplasia prostática benigna, miastenia gravis, íleo paralítico, acalasia, megaesôfago, hérnia de hiato, colite ulcerativa, doença inflamatória intestinal, colite por *Clostridium difficile*, enterocolite necrosante perinatal, doença arterial coronariana, doenças da condução cardíaca, parada cardíaca súbita, hipertensão, hipotensão, doença pulmonar obstrutiva crônica, úlcera gástrica, doença renal, doença hepática e doença da vesícula biliar.
- **Interações Medicamentosas**: foram identificadas 100 interações no total. As de gravidade **maior** incluem **cloreto de potássio** e **citrato de potássio**. As de gravidade moderada incluem outros anticolinérgicos e antiespasmódicos (atropina, escopolamina, hioscina/hiosciamina, glicopirrônio, diciclomina, propantelina, trospio, metescopolamina, mepenzolato), opioides e antidiarreicos (morfina, loperamida, eluxadolina), canabinoides (dronabinol, nabilona) e procinéticos ou outros (metoclopramida, prucaloprida, pramlintida, hidróxido de magnésio). O risco principal é o efeito anticolinérgico aditivo.
- Consulte a bula para as advertências e contraindicações oficiais.

## Conclusão e Próximos Passos

**Decisão: Hold**

**Justificativa:**
- Não há ensaios clínicos nem literatura que testem o triexifenidil no TDAH; a pontuação alta do modelo é apenas computacional. Além disso, os efeitos adversos cognitivos dos anticolinérgicos podem agravar a desatenção.

<!-- review:begin br-lic-20261106-trihexyphenidyl-1 -->

> **Correção de verificação (2026-11-06)**: Texto original: “Além disso, os efeitos adversos cognitivos dos anticolinérgicos podem agravar a desatenção, e o único registro no Brasil está cancelado.” Removido: a afirmação de que os registros estariam cancelados, vencidos ou inválidos não correspondia aos dados de registro (dados abertos de medicamentos da ANVISA, em 2026-11-06). Os números atualizados de registros estão no resumo rápido e nas informações de comercialização. Fonte: [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv).

<!-- review:end br-lic-20261106-trihexyphenidyl-1 -->

**Para prosseguir, é necessário:**
- Dados de mecanismo de ação (MOA) detalhados, a partir do DrugBank.
- Bula do ANVISA com advertências e contraindicações, para a triagem de segurança.
- Revisão sistemática da literatura sobre anticolinérgicos em TDAH, tiques e hiperatividade, com atenção ao impacto cognitivo.
- Avaliação de estudos pré-clínicos ou de um ensaio exploratório antes de qualquer avanço.
- Avaliação da viabilidade regulatória.

<!-- review:begin br-lic-20261106-trihexyphenidyl-2 -->

> **Correção de verificação (2026-11-06)**: Texto original: “Avaliação da viabilidade regulatória, já que não há registro vigente no Brasil.” Removido: a afirmação de que os registros estariam cancelados, vencidos ou inválidos não correspondia aos dados de registro (dados abertos de medicamentos da ANVISA, em 2026-11-06). Os números atualizados de registros estão no resumo rápido e nas informações de comercialização. Fonte: [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv).

<!-- review:end br-lic-20261106-trihexyphenidyl-2 -->

**Observação sobre outras previsões:** as demais indicações previstas (síndrome faciodigitogenital, TDAH tipo desatento, encefalite de Rasmussen, neurodegeneração associada ao PLA2G6, entre outras) também carecem de evidência clínica. A neurodegeneração associada ao PLA2G6 foi classificada como "questão de pesquisa", pelo possível benefício sintomático em distonia e tremor, com base em um único relato de caso.

<!-- review:begin log -->

## Registro de verificação

Abaixo está o registro de verificação desta página: afirmações conferidas com os dados oficiais de registro (dados abertos de medicamentos da ANVISA). As correções se limitam a fatos básicos; as previsões do modelo, os níveis de evidência e as conclusões não foram reescritos. A frase que dizia não haver dados sobre o mecanismo de ação foi substituída por um trecho da bula oficial ou da base de dados citada (com tradução não oficial).

| Data da verificação | Item | Ação | Fonte |
|------|------|------|------|
| 2026-11-06 | Removido: “e o único registro no Brasil está cancelado” | Corrigido (revisado em 2026-11-24; versão anterior guardada no registro) | [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-11-06 | Removido: “já que não há registro vigente no Brasil” | Corrigido (revisado em 2026-11-24; versão anterior guardada no registro) | [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-11-12 | Tabela: registro 101180604 (ARTANE) está ativo, não cancelado | Substituído pela tabela de registros gerada por programa (antes: Corrigido) | [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-11-19 | Frase “não há dados sobre o mecanismo de ação” substituída por trecho da bula dos EUA | Frase sobre a falta de dados do mecanismo de ação substituída por um trecho com fonte | [DailyMed: trihexyphenidyl hydrochloride prescribing information, REMEDYREPACK INC.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b60ef86c-b8b6-4530-baaf-d4671ce961af) |
| 2026-12-25 | Resumo dos fatos dos registros da ANVISA no Brasil (contagem sobre 1 registros vigentes) | Seção com fontes acrescentada | [ANVISA — dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |

<!-- review:end log -->

## Aviso de isenção de responsabilidade

Este conteúdo é apenas para fins de pesquisa e não constitui aconselhamento médico.
É necessária validação clínica antes de qualquer aplicação clínica.

---


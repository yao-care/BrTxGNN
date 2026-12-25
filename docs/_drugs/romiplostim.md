---
layout: default
title: Romiplostim
parent: Apenas Predição do Modelo (L5)
nav_order: 573
evidence_level: L5
indication_count: 10
last_modified_at: 2026-11-24
monitor_inn: "ROMIPLOSTIM"
predicted_indications: ["primary release disorder of platelets", "pseudo-von Willebrand disease", "Glanzmann thrombasthenia", "fetal and neonatal alloimmune thrombocytopenia", "Scott syndrome", "hemorrhagic disorder due to a constitutional thrombocytopenia", "bleeding diathesis due to a collagen receptor defect", "platelet-type bleeding disorder", "autosomal dominant macrothrombocytopenia", "Ehlers-Danlos syndrome, fibronectinemic type"]
description: "Romiplostim: nova indicação prevista, Distúrbio primário de liberação plaquetária (primary release disorder of platelets) (nível de evidência L5). No Brasil, registros na ANVISA: 3 (ativos: 1)"
---

# Romiplostim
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

## Romiplostim: Distúrbio primário de liberação plaquetária (primary release disorder of platelets)
{: .text-alpha }

## Resumo em Uma Frase

Romiplostim é um agonista do receptor de trombopoietina, originalmente associado ao tratamento de anemia aplástica (incluindo a forma idiopática) e de trombocitopenia autoimune.
O modelo TxGNN prevê que pode ser eficaz para **distúrbio primário de liberação plaquetária (primary release disorder of platelets)**, mas atualmente há **0 ensaios clínicos** e apenas **1 publicação** (sobre um tema diferente, a trombocitopenia imune) ligada a esta direção. A previsão é, portanto, essencialmente teórica.

## Visão Geral Rápida

| Item | Conteúdo |
|------|------|
| Indicação Original | Não consta nos dados locais |
| Nova Indicação Prevista | Distúrbio primário de liberação plaquetária (primary release disorder of platelets) |
| Pontuação de Previsão TxGNN | 1.0000 |
| Nível de Evidência | L5 |
| Situação no Mercado Brasileiro | Comercializado (registros ativos: 1 de 3) |
| Número de Registros | 3 (ativos: 1) |
| Decisão Recomendada | Hold |

## Por que Esta Previsão é Razoável?

Segundo a seção “Mechanism of Action” da bula aprovada pela FDA dos EUA (Prescribing Information) para Romiplostim (tradução não oficial): “Nplate aumenta a produção de plaquetas por meio da ligação e ativação do receptor de TPO, um mecanismo análogo ao da TPO endógena.” Texto original em inglês: "Nplate increases platelet production through binding and activation of the TPO receptor, a mechanism analogous to endogenous TPO." ([DailyMed: Nplate (romiplostim) prescribing information, Amgen, Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=c45f9a58-37c1-4f76-8e36-97d38c577037), versão de 2026-06-23; acessado em 2026-11-19). Segundo informações conhecidas, o romiplostim é um peptídeo agonista do receptor de trombopoietina (MPL), que estimula a maturação dos megacariócitos e aumenta a produção de plaquetas. Seu uso estabelecido é na trombocitopenia imune (PTI) crônica, e a farmacologia o relaciona ao receptor MPL.

A relação com a nova indicação é fraca. O distúrbio de liberação plaquetária é um defeito de **função** (secreção de grânulos), e não de **contagem** de plaquetas. Aumentar a produção dificilmente corrigiria esse defeito funcional. O único artigo encontrado trata de PTI, na qual autoanticorpos inibem a formação de pró-plaquetas, e não da doença prevista.

A pontuação muito alta do TxGNN provavelmente reflete a proximidade na rede do conhecimento com a PTI e com nós relacionados a plaquetas, e não evidência de benefício clínico.

## Evidências de Ensaios Clínicos

Atualmente não há ensaios clínicos relacionados registrados.

## Evidências da Literatura

| PMID | Ano | Tipo | Periódico | Principais Achados |
|------|-----|------|------|---------|
| [25682608](https://pubmed.ncbi.nlm.nih.gov/25682608/) | 2015 | Pesquisa básica/mecanística (PTI) | Haematologica | Em estudo in vitro, soro e IgG de pacientes com PTI inibiram a formação de pró-plaquetas pelos megacariócitos e prejudicaram a produção de plaquetas. Trata-se de outra doença, não do distúrbio de liberação plaquetária. |

## Outras Indicações Previstas (Contexto)

| Posição | Doença prevista | Pontuação TxGNN | Nível | Observação |
|------|------|------|------|------|
| 2 | Pseudo-doença de von Willebrand | 0,9999 | L5 | Defeito de ganho de função da GPIb; sem vínculo mecanístico nem evidências |
| 3 | Trombastenia de Glanzmann | 0,9999 | L5 | Defeito qualitativo (integrina αIIbβ3) com contagem normal; risco trombótico sem benefício claro |
| 4 | Trombocitopenia aloimune fetal e neonatal | 0,9999 | L4 | Evidência indireta: extrapolação da PTI, relatos de caso e revisões; nenhum estudo avalia romiplostim na doença; faltam dados de segurança fetal e de transferência placentária |
| 5 | Síndrome de Scott | 0,9997 | L5 | Defeito funcional (TMEM16F/ANO6); sem evidências |
| 6 | Doença hemorrágica por trombocitopenia constitucional | 0,9995 | L5 | Categoria ampla; alguns subtipos podem responder, sem dados específicos |
| 7 | Diátese hemorrágica por defeito de receptor de colágeno | 0,9995 | L5 | Defeito qualitativo; sem evidências |
| 8 | Distúrbio hemorrágico do tipo plaquetário | 0,9993 | L5 | Grupo genérico; a pontuação vem do modelo TxGNN (deep learning) e pode refletir similaridades aprendidas entre doenças relacionadas, não evidência biológica |
| 9 | Macrotrombocitopenia autossômica dominante | 0,9988 | L5 | Hipotético em algumas formas hereditárias; sem evidências |
| 10 | Síndrome de Ehlers-Danlos, tipo fibronectinêmico | 0,9985 | L5 | Sem vínculo plausível; provável artefato da rede |

Entre as alternativas, a **trombocitopenia aloimune fetal e neonatal** é a única com racionalidade conceitual (L4), derivada das seis publicações recuperadas, todas sobre PTI ou agentes trombopoéticos em geral (revisões, relatos de caso e um relato com eltrombopague, outro fármaco). Ela pode merecer uma pergunta de pesquisa específica.

<!-- review:begin br-lt-20261225-romiplostim-1 -->

## Ensaios clínicos registrados no Brasil

Esta tabela lista os ensaios clínicos intervencionais registrados no ClinicalTrials.gov que indicam Romiplostim como intervenção estudada e que têm pelo menos um centro de pesquisa no Brasil. Ela não é a mesma coisa que a seção “Evidências de Ensaios Clínicos” desta página: aquela seção trata dos ensaios das indicações previstas pelo modelo, sem filtro de país, enquanto esta tabela responde se o medicamento tem ensaios registrados no Brasil. Os títulos dos ensaios e os nomes dos centros são transcritos do registro e não foram traduzidos. O registro de um ensaio não é evidência de que o medicamento funcione para aquela indicação e não altera o nível de evidência nem a recomendação desta página.

| Número de registro | Título do ensaio | Fase | Situação | Participantes | Centro de pesquisa no Brasil | Período |
|------|------|------|------|------|------|------|
| [NCT02279173](https://clinicaltrials.gov/study/NCT02279173) | Long-term Study of Romiplostim in Thrombocytopenic Pediatric Patients With Immune Thrombocytopenia (ITP) | Phase 3 | Completed | 203 | Research Site | 2014-12-10 – 2019-08-08 |
| [NCT03362177](https://clinicaltrials.gov/study/NCT03362177) | Study of Romiplostim for Chemotherapy-induced Thrombocytopenia in Adult Subjects With Gastrointestinal, Pancreatic, or Colorectal Cancer | Phase 3 | Completed | 165 | Instituto de Oncologia do Parana · Vencer e Oncoclinica · Centro de Pesquisa da Serra Gaucha - Cepesg e mais 3 | 2019-09-30 – 2025-01-09 |
| [NCT03937154](https://clinicaltrials.gov/study/NCT03937154) | Study of Romiplostim for Chemotherapy-induced Thrombocytopenia in Adult Subjects With Non-small Cell Lung Cancer (NSCLC), Ovarian Cancer, or Breast Ca… | Phase 3 | Active Not Recruiting | 145 | Vencer e Oncoclinica · Liga Norte-Riograndense Contra O Cancer · Hospital de Amor | 2020-02-26 – 2027-02-23 |

Fonte: ClinicalTrials.gov (filtro AREA[LocationCountry]Brazil AND AREA[StudyType]INTERVENTIONAL); 3 registros encontrados, 3 exibidos, em ordem de fase e número de participantes. Consultado em 2026-12-25.

<!-- review:end br-lt-20261225-romiplostim-1 -->

## Informações de Comercialização no Brasil

<!-- licenses:begin -->

| Registro | Produto | Empresa detentora | Situação |
|------|------|------|------|
| 102440003 | NPLATE | AMGEN BIOTECNOLOGIA DO BRASIL LTDA. | Ativo |
| 106460200 | NPLATE | LABORATORIO QUIMICO FARMACEUTICO BERGAMO LTDA | Cancelado |
| 172870514 | NPLATE | HYPERA S.A. | Cancelado |

<!-- licenses:end -->

<!-- review:begin br-lf-20261225-romiplostim-1 -->

## Resumo dos fatos dos registros no Brasil

Esta tabela é gerada pelo programa a partir dos dados abertos de medicamentos da ANVISA usados neste relatório. Os dados de Romiplostim têm 3 registros: 1 vigente(s) e 2 cancelado(s). Os números da tabela contam apenas os registros vigentes, e o texto da coluna de itens é transcrito da ANVISA, sem tradução.

| Categoria | Item (como consta na ANVISA) | Registros vigentes |
|------|------|------|
| Classe terapêutica | ANTI-HEMORRAGICOS | 1 |
| Categoria regulatória | Biológico | 1 |
| Composição | Monofármaco | 1 |
| Empresa detentora | 18774815000193 - AMGEN BIOTECNOLOGIA DO BRASIL LTDA. | 1 |

Fonte: dados abertos de medicamentos da ANVISA, conforme os dados usados neste relatório; contagem sobre 1 registro vigente. O programa recalcula esta tabela sempre que os dados de registro mudam. Consultado em 2026-12-25.

<!-- review:end br-lf-20261225-romiplostim-1 -->

## Considerações de Segurança

- **Interações Medicamentosas**: foram identificadas 2 entradas. A interação de nível **Maior** é com o **carfilzomibe**. Além disso, o romiplostim atua sobre o receptor de trombopoietina (MPL), por farmacologia.

Para as demais informações de segurança (advertências e contraindicações), consulte a bula.

## Conclusão e Próximos Passos

**Decisão: Hold**

**Justificativa:**
- A previsão principal não tem ensaios clínicos, e a única publicação trata de outra doença (PTI). O mecanismo (aumentar a contagem de plaquetas) não corrige um defeito de função plaquetária.

<!-- review:begin br-lic-20261106-romiplostim-1 -->

> **Correção de verificação (2026-11-06)**: Texto original: “O mecanismo (aumentar a contagem de plaquetas) não corrige um defeito de função plaquetária, e o fármaco não possui registro no Brasil.” Removido: a afirmação de que os registros estariam cancelados, vencidos ou inválidos não correspondia aos dados de registro (dados abertos de medicamentos da ANVISA, em 2026-11-06). Os números atualizados de registros estão no resumo rápido e nas informações de comercialização. Fonte: [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv).

<!-- review:end br-lic-20261106-romiplostim-1 -->

**Para prosseguir, é necessário:**
- Obter e analisar a bula da ANVISA (advertências e contraindicações).
- Complementar os dados do mecanismo de ação (MOA) a partir do DrugBank.
- Avaliar, como pergunta de pesquisa separada, a trombocitopenia aloimune fetal e neonatal, com dados de segurança fetal e de transferência placentária.
- Verificar se há qualquer estudo direto do romiplostim em distúrbios de liberação plaquetária antes de qualquer avanço.
- Confirmar a situação regulatória do romiplostim no Brasil.

<!-- review:begin br-lic-20261106-romiplostim-2 -->

> **Correção de verificação (2026-11-06)**: Texto original: “Obter e analisar a bula da ANVISA (advertências e contraindicações), pois o fármaco não tem registro local.” Removido: a afirmação de que os registros estariam cancelados, vencidos ou inválidos não correspondia aos dados de registro (dados abertos de medicamentos da ANVISA, em 2026-11-06). Os números atualizados de registros estão no resumo rápido e nas informações de comercialização. Fonte: [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv).

<!-- review:end br-lic-20261106-romiplostim-2 -->

<!-- review:begin br-lic-20261106-romiplostim-3 -->

> **Correção de verificação (2026-11-06)**: Texto original: “Confirmar a situação regulatória do romiplostim no Brasil (ausência de registros nos dados compilados).” Removido: a afirmação de que os registros estariam cancelados, vencidos ou inválidos não correspondia aos dados de registro (dados abertos de medicamentos da ANVISA, em 2026-11-06). Os números atualizados de registros estão no resumo rápido e nas informações de comercialização. Fonte: [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv).

<!-- review:end br-lic-20261106-romiplostim-3 -->

<!-- review:begin log -->

## Registro de verificação

Abaixo está o registro de verificação desta página: afirmações conferidas com os dados oficiais de registro (dados abertos de medicamentos da ANVISA). As correções se limitam a fatos básicos; as previsões do modelo, os níveis de evidência e as conclusões não foram reescritos. A frase que dizia não haver dados sobre o mecanismo de ação foi substituída por um trecho da bula oficial ou da base de dados citada (com tradução não oficial).

| Data da verificação | Item | Ação | Fonte |
|------|------|------|------|
| 2026-11-06 | Removido: “e o fármaco não possui registro no Brasil” | Corrigido (revisado em 2026-11-24; versão anterior guardada no registro) | [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-11-06 | Removido: “pois o fármaco não tem registro local” | Corrigido (revisado em 2026-11-24; versão anterior guardada no registro) | [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-11-06 | Removido: “(ausência de registros nos dados compilados)” | Corrigido (revisado em 2026-11-24; versão anterior guardada no registro) | [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-11-19 | Frase “não há dados sobre o mecanismo de ação” substituída por trecho da bula dos EUA | Frase sobre a falta de dados do mecanismo de ação substituída por um trecho com fonte | [DailyMed: Nplate (romiplostim) prescribing information, Amgen, Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=c45f9a58-37c1-4f76-8e36-97d38c577037) |
| 2026-12-25 | Resumo dos fatos dos registros da ANVISA no Brasil (contagem sobre 1 registro vigente) | Seção com fontes acrescentada | [ANVISA — dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-12-25 | Ensaios registrados no Brasil: 3 (selecionados no ClinicalTrials.gov pelo país do centro de pesquisa) | Seção com fontes acrescentada | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Aviso de isenção de responsabilidade

Este conteúdo é apenas para fins de pesquisa e não constitui aconselhamento médico.
É necessária validação clínica antes de qualquer aplicação clínica.

---


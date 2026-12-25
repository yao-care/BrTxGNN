---
layout: default
title: Cobalamin
parent: Apenas Predição do Modelo (L5)
nav_order: 238
evidence_level: L5
indication_count: 2
last_modified_at: 2026-11-24
description: "Cobalamin: nova indicação prevista, Hiperfosfatemia (hyperphosphatemia) (nível de evidência L5). Indicação original: Monovitaminas, exceto vitamina K"
monitor_inn: "cobalamin"
predicted_indications: ["hyperphosphatemia (disease)", "cystinosis"]
---

# Cobalamin
{: .fs-9 }

Nível de evidência: **L5** | Indicações previstas: **2** 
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

## Cobalamina: De monovitamina (exceto vitamina K) para hiperfosfatemia
{: .text-alpha }

## Resumo em Uma Frase

Cobalamina (vitamina B12) foi registrada na ANVISA como monovitamina (exceto vitamina K), sob o nome comercial CRONOBÊ.
O modelo TxGNN prevê que pode ser eficaz para **hiperfosfatemia (hyperphosphatemia)**, mas **não há ensaios clínicos nem publicações** que apoiem essa direção. A previsão é puramente computacional.

## Visão Geral Rápida

| Item | Conteúdo |
|------|------|
| Indicação Original | Monovitaminas, exceto vitamina K |
| Nova Indicação Prevista | Hiperfosfatemia (hyperphosphatemia) |
| Pontuação de Previsão TxGNN | 0,9966 |
| Nível de Evidência | L5 |
| Situação no Mercado Brasileiro | Comercializado (registros ativos: 1 de 5) |
| Número de Registros | 5 (ativos: 1) |
| Decisão Recomendada | Hold |

## Por que Esta Previsão é Razoável?

Atualmente, não há dados detalhados sobre o mecanismo de ação nos dados compilados para este relatório. Segundo informações conhecidas, a cobalamina atua como cofator da metionina sintase e da metilmalonil-CoA mutase, e sua função está estabelecida na reposição vitamínica.

Não há relação mecanística conhecida entre a cobalamina e a homeostase do fósforo. A pontuação TxGNN é muito alta (0,9966), mas, sem ensaios clínicos ou literatura, deve ser tratada apenas como um sinal gerador de hipóteses, e não como evidência de eficácia.

Vale mencionar a segunda previsão do modelo, a **cistinose** (pontuação de 0,9904). A ligação é indireta e fraca: ambas envolvem o processamento e o transporte lisossômico, mas a literatura recuperada não demonstra efeito terapêutico da cobalamina nessa doença. A pontuação elevada provavelmente reflete proximidade na rede de conhecimento, e não evidência clínica.

## Evidências de Ensaios Clínicos

Atualmente não há ensaios clínicos relacionados registrados para hiperfosfatemia.

## Evidências da Literatura

Para a indicação principal (hiperfosfatemia), atualmente não há literatura relacionada. A tabela abaixo refere-se à segunda previsão (cistinose), apenas como contexto:

| PMID | Ano | Tipo | Periódico | Principais Achados |
|------|-----|------|------|---------|
| [19146888](https://pubmed.ncbi.nlm.nih.gov/19146888/) | 2009 | Revisão | Biochimica et Biophysica Acta | Revisão dos mecanismos moleculares de doenças lisossômicas causadas por defeito no transporte através da membrana lisossômica, incluindo a cistinose. Não avalia a cobalamina como tratamento. |
| [39294696](https://pubmed.ncbi.nlm.nih.gov/39294696/) | 2024 | Relato de caso | Italian Journal of Pediatrics | Pancitopenia grave na apresentação da síndrome de Imerslund-Gräsbeck (má absorção de cobalamina) em um menino de 23 meses. Trata de deficiência de cobalamina, não de tratamento da cistinose. |

<!-- review:begin br-lt-20261225-cobalamin-1 -->

## Ensaios clínicos registrados no Brasil

Esta tabela lista os ensaios clínicos intervencionais registrados no ClinicalTrials.gov que indicam Cobalamin como intervenção estudada e que têm pelo menos um centro de pesquisa no Brasil. Ela não é a mesma coisa que a seção “Evidências de Ensaios Clínicos” desta página: aquela seção trata dos ensaios das indicações previstas pelo modelo, sem filtro de país, enquanto esta tabela responde se o medicamento tem ensaios registrados no Brasil. Os títulos dos ensaios e os nomes dos centros são transcritos do registro e não foram traduzidos. O registro de um ensaio não é evidência de que o medicamento funcione para aquela indicação e não altera o nível de evidência nem a recomendação desta página.

| Número de registro | Título do ensaio | Fase | Situação | Participantes | Centro de pesquisa no Brasil | Período |
|------|------|------|------|------|------|------|
| [NCT05221892](https://clinicaltrials.gov/study/NCT05221892) | Evaluation of Aminobutyric Acid, Glutamic Acid, Calcium, Thiamine, Pyridoxine and Cyanocobalamin as Therapy for Vertigo | Phase 4 | Completed | 334 | Centro Universitário Serra dos Órgãos - UNIFESO | 2021-11-22 – 2023-03-31 |
| [NCT03790345](https://clinicaltrials.gov/study/NCT03790345) | Vitamin B6 and B12 in the Treatment of Movement Disorders Induced by Antipsychotics | Phase 2/3 | Unknown | 45 | Núcleo de Pesquisa e Desenvolvimento de Medicamentos - UFC | 2019-09-03 – 2021-11-03 |
| [NCT00606502](https://clinicaltrials.gov/study/NCT00606502) | Study of Pralatrexate vs. Erlotinib for Non-Small Cell Lung Cancer After at Least 1 Prior Platinum-based Treatment | Phase 2 | Completed | 201 | Associação Hospital de Caridade de Ijuí · Hospital de Clínicas de Porto Alegre · Clinionco - Clínica de Oncologia de Porto Alegre e mais 3 | 2008-01 – 2010-06-24 |

Fonte: ClinicalTrials.gov (filtro AREA[LocationCountry]Brazil AND AREA[StudyType]INTERVENTIONAL); 3 registros encontrados, 3 exibidos, em ordem de fase e número de participantes. Consultado em 2026-12-25.

<!-- review:end br-lt-20261225-cobalamin-1 -->

## Informações de Comercialização no Brasil

<!-- licenses:begin -->

| Registro | Produto | Empresa detentora | Situação |
|------|------|------|------|
| 109740008 | CRONOBÊ | BIOLAB SANUS FARMACÊUTICA LTDA | Ativo |
| 101910297 | LIPOSITOL | THERASKIN FARMACEUTICA LTDA. | Cancelado |
| 109740083 | DEXA-CRONOBE | BIOLAB SANUS FARMACÊUTICA LTDA | Cancelado |
| 109740127 | CRONEURIT | BIOLAB SANUS FARMACÊUTICA LTDA | Cancelado |
| 136310011 | POLIVITAMINAS E POLIMINERAIS PARA CABELOS E UNHAS | TRANSCONTINENTAL TRADING LTDA | Cancelado |

<!-- licenses:end -->

<!-- review:begin br-lf-20261225-cobalamin-1 -->

## Resumo dos fatos dos registros no Brasil

Esta tabela é gerada pelo programa a partir dos dados abertos de medicamentos da ANVISA usados neste relatório. Os dados de Cobalamin têm 5 registros: 1 vigente(s) e 4 cancelado(s). Os números da tabela contam apenas os registros vigentes, e o texto da coluna de itens é transcrito da ANVISA, sem tradução.

| Categoria | Item (como consta na ANVISA) | Registros vigentes |
|------|------|------|
| Classe terapêutica | MONOVITAMINAS EXCETO VITAMINA K | 1 |
| Categoria regulatória | Específico | 1 |
| Composição | Associação | 1 |
| Empresa detentora | 49475833000106 - BIOLAB SANUS FARMACÊUTICA LTDA | 1 |

Fonte: dados abertos de medicamentos da ANVISA, conforme os dados usados neste relatório; contagem sobre 1 registro vigente. O programa recalcula esta tabela sempre que os dados de registro mudam. Consultado em 2026-12-25.

<!-- review:end br-lf-20261225-cobalamin-1 -->

## Considerações de Segurança

- **Contraindicações segundo o grafo de conhecimento (PrimeKG, não derivadas da bula)**: doença hipertensiva, hipertensão, deficiência de potássio, gastrite atrófica crônica e neuropatia óptica hereditária de Leber.
- **Interações medicamentosas**: nenhuma interação encontrada na consulta realizada.

Para advertências e contraindicações formais, consulte a bula.

## Conclusão e Próximos Passos

**Decisão: Hold**

**Justificativa:**
A previsão para hiperfosfatemia tem pontuação alta, porém sem nenhum ensaio clínico, sem literatura e sem relação mecanística plausível (nível L5).

<!-- review:begin br-lic-20261106-cobalamin-1 -->

> **Correção de verificação (2026-11-06)**: Texto original: “A previsão para hiperfosfatemia tem pontuação alta, porém sem nenhum ensaio clínico, sem literatura e sem relação mecanística plausível (nível L5). Além disso, o único registro brasileiro está cancelado.” Removido: a afirmação de que os registros estariam cancelados, vencidos ou inválidos não correspondia aos dados de registro (dados abertos de medicamentos da ANVISA, em 2026-11-06). Os números atualizados de registros estão no resumo rápido e nas informações de comercialização. Fonte: [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv).

<!-- review:end br-lic-20261106-cobalamin-1 -->

**Para prosseguir, é necessário:**
- Obter e analisar a bula na ANVISA (advertências e contraindicações), pendência que bloqueia a triagem de segurança
- Obter dados do mecanismo de ação via DrugBank
- Realizar revisão de literatura e estudos pré-clínicos que testem uma possível ligação entre a cobalamina e o metabolismo do fosfato
- Avaliar a relevância das contraindicações do grafo de conhecimento (p. ex., hipertensão e deficiência de potássio)
- Esclarecer a situação regulatória e as formas farmacêuticas disponíveis

<!-- review:begin br-lic-20261106-cobalamin-2 -->

> **Correção de verificação (2026-11-06)**: Texto original: “Esclarecer a situação regulatória e as formas farmacêuticas disponíveis, dado que o registro está cancelado” Removido: a afirmação de que os registros estariam cancelados, vencidos ou inválidos não correspondia aos dados de registro (dados abertos de medicamentos da ANVISA, em 2026-11-06). Os números atualizados de registros estão no resumo rápido e nas informações de comercialização. Fonte: [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv).

<!-- review:end br-lic-20261106-cobalamin-2 -->

<!-- review:begin log -->

## Registro de verificação

Abaixo está o registro de verificação desta página: afirmações conferidas com os dados oficiais de registro (dados abertos de medicamentos da ANVISA). As correções se limitam a fatos básicos; as previsões do modelo, os níveis de evidência e as conclusões não foram reescritos.

| Data da verificação | Item | Ação | Fonte |
|------|------|------|------|
| 2026-11-06 | Removido: “Além disso, o único registro brasileiro está cancelado” | Corrigido (revisado em 2026-11-24; versão anterior guardada no registro) | [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-11-06 | Removido: “dado que o registro está cancelado” | Corrigido (revisado em 2026-11-24; versão anterior guardada no registro) | [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-12-25 | Resumo dos fatos dos registros da ANVISA no Brasil (contagem sobre 1 registro vigente) | Seção com fontes acrescentada | [ANVISA — dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-12-25 | Ensaios registrados no Brasil: 3 (selecionados no ClinicalTrials.gov pelo país do centro de pesquisa) | Seção com fontes acrescentada | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Aviso de isenção de responsabilidade

Este conteúdo é apenas para fins de pesquisa e não constitui aconselhamento médico.
É necessária validação clínica antes de qualquer aplicação clínica.

---


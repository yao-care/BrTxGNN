---
layout: default
title: Pimecrolimo
parent: Evidência Alta (L1-L2)
nav_order: 748
evidence_level: L2
indication_count: 3
drugbank_id: DB00337
monitor_inn: "Pimecrolimus"
predicted_indications: ["seborrheic dermatitis", "exanthem (disease)", "acrodermatitis chronica atrophicans"]
last_modified_at: 2026-12-22
description: "Pimecrolimo: nova indicação prevista, Dermatite seborreica (seborrheic dermatitis) (nível de evidência L2). No Brasil, registros na ANVISA: 3 (ativos: 2)"
---

# Pimecrolimo
{: .fs-9 }

Nível de evidência: **L2** | Indicações previstas: **3** 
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

## Pimecrolimo: Dermatite seborreica (seborrheic dermatitis)
{: .text-alpha }

## Resumo em Uma Frase

Pimecrolimo é um inibidor tópico de calcineurina, com registros vigentes no Brasil.
O modelo TxGNN prevê que pode ser eficaz para **Dermatite seborreica (seborrheic dermatitis)**,
atualmente com **1 ensaio clínico** e **18 publicações** nos dados compilados para esta direção, incluindo duas revisões sistemáticas de ensaios randomizados específicas para pimecrolimo nesta condição.

## Visão Geral Rápida

| Item | Conteúdo |
|------|------|
| Indicação Original | Não consta nos dados locais |
| Nova Indicação Prevista | Dermatite seborreica (seborrheic dermatitis) |
| Pontuação de Previsão TxGNN | 0.9973 |
| Nível de Evidência | L2 |
| Situação no Mercado Brasileiro | Comercializado (registros ativos: 2 de 3) |
| Número de Registros | 3 (ativos: 2) |
| Decisão Recomendada | Proceed with Guardrails |

## Por que Esta Previsão é Razoável?

Segundo a seção “Mechanism of Action” da bula aprovada pela FDA dos EUA (Prescribing Information) para Pimecrolimo (tradução não oficial): “O mecanismo de ação do pimecrolimo na dermatite atópica não é conhecido. Embora o seguinte tenha sido observado, o significado clínico dessas observações na dermatite atópica não é conhecido. Foi demonstrado que o pimecrolimo se liga com alta afinidade à macrofilina-12 (FKBP-12) e inibe a fosfatase dependente de cálcio, a calcineurina.” Texto original em inglês: "The mechanism of action of pimecrolimus in atopic dermatitis is not known. While the following have been observed, the clinical significance of these observations in atopic dermatitis is not known. It has been demonstrated that pimecrolimus binds with high affinity to macrophilin-12 (FKBP-12) and inhibits the calcium-dependent phosphatase, calcineurin." ([DailyMed: pimecrolimus prescribing information, Oceanside Pharmaceuticals](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=6601e43e-ce7d-446a-8568-8e7b24b86f06), versão de 2026-04-30; acessado em 2026-12-21). Pela literatura de revisão, o pimecrolimo é um inibidor de calcineurina de uso tópico: bloqueia a ativação de linfócitos T e a liberação de citocinas pró-inflamatórias (IL-2, IL-4, interferon-gama, TNF-alfa) e inibe a degranulação de mastócitos. Essa descrição vem de conhecimento geral da classe, e não do campo de mecanismo do fármaco, que está sem dados.

A dermatite seborreica é uma doença inflamatória crônica e recidivante, associada à resposta inflamatória à colonização pela levedura *Malassezia* em áreas ricas em glândulas sebáceas. Modular localmente a inflamação mediada por células T é, portanto, mecanisticamente plausível. Revisões também descrevem atividade in vitro de inibidores tópicos de calcineurina contra *Malassezia*.

A pontuação alta do TxGNN (0,9973) é coerente com essa lógica, e a previsão conta com respaldo clínico direto: um ensaio de fase 2 concluído e revisões sistemáticas de ensaios randomizados.

## Evidências de Ensaios Clínicos

| Número do Ensaio | Fase | Status | Participantes | Principais Achados |
|---------|------|------|------|---------|
| [NCT00403559](https://clinicaltrials.gov/study/NCT00403559) | Phase 2 | Concluído | 113 | Estudo exploratório, randomizado, duplo-cego, com comparador ativo, de 4 semanas, avaliando a eficácia de Elidel (pimecrolimo) na dermatite seborreica. Resultados não descritos nos dados compilados. |

## Evidências da Literatura

| PMID | Ano | Tipo | Periódico | Principais Achados |
|------|-----|------|------|---------|
| [22142161](https://pubmed.ncbi.nlm.nih.gov/22142161/) | 2012 | Revisão sistemática de RCTs | Expert Rev Clin Pharmacol | Pimecrolimo 1% creme parece bem tolerado e eficaz na dermatite seborreica, comparado a corticoides, antimicóticos, placebo ou nenhuma intervenção. |
| [36072203](https://pubmed.ncbi.nlm.nih.gov/36072203/) | 2022 | Revisão sistemática de RCTs | Cureus | Revisão crítica da eficácia e segurança do pimecrolimo na dermatite seborreica facial. |
| [17982237](https://pubmed.ncbi.nlm.nih.gov/17982237/) | 2007 | Estudo aberto | J Korean Med Sci | 20 pacientes coreanos usaram pimecrolimo 1% por 4 semanas na dermatite seborreica facial; avaliação de eficácia e tolerabilidade. |
| [15700745](https://pubmed.ncbi.nlm.nih.gov/15700745/) | 2004 | Estudo clínico | Drugs Exp Clin Res | Pimecrolimo 1% creme avaliado em adultos com dermatite seborreica de face e tronco quanto a eficácia, tolerabilidade e segurança. |
| [31053034](https://pubmed.ncbi.nlm.nih.gov/31053034/) | 2019 | Revisão | J Cutan Med Surg | Revisão dos usos off-label do pimecrolimo tópico, com foco em RCTs. |
| [31476936](https://pubmed.ncbi.nlm.nih.gov/31476936/) | 2019 | Revisão | J Cutan Med Surg | Evidências do uso off-label de inibidores tópicos de calcineurina em doenças dermatológicas. |
| [17492844](https://pubmed.ncbi.nlm.nih.gov/17492844/) | 2007 | Revisão | Am J Clin Dermatol | Na dermatite seborreica, os inibidores tópicos de calcineurina trazem grande benefício e podem competir com corticoides tópicos. |
| [19213227](https://pubmed.ncbi.nlm.nih.gov/19213227/) | 2009 | Revisão | J Drugs Dermatol | Panorama atual e perspectivas terapêuticas da dermatite seborreica facial. |

<!-- review:begin br-lt-20261225-pimecrolimo-1 -->

## Ensaios clínicos registrados no Brasil

Esta tabela lista os ensaios clínicos intervencionais registrados no ClinicalTrials.gov que indicam Pimecrolimo como intervenção estudada e que têm pelo menos um centro de pesquisa no Brasil. Ela não é a mesma coisa que a seção “Evidências de Ensaios Clínicos” desta página: aquela seção trata dos ensaios das indicações previstas pelo modelo, sem filtro de país, enquanto esta tabela responde se o medicamento tem ensaios registrados no Brasil. Os títulos dos ensaios e os nomes dos centros são transcritos do registro e não foram traduzidos. O registro de um ensaio não é evidência de que o medicamento funcione para aquela indicação e não altera o nível de evidência nem a recomendação desta página.

| Número de registro | Título do ensaio | Fase | Situação | Participantes | Centro de pesquisa no Brasil | Período |
|------|------|------|------|------|------|------|
| [NCT06241118](https://clinicaltrials.gov/study/NCT06241118) | A Study to Evaluate the Efficacy and Safety of Subcutaneous Amlitelimab on Background Topical Corticosteroids Therapy in Participants Aged 12 Years an… | Phase 3 | Active Not Recruiting | 464 | Centro de Pesquisas da Clínica IBIS- Site Number : 0760002 · Irmandade da Santa Casa de Misericórdia de Porto Alegre- Site Number : 0760005 · Faculdade de Medicina do ABC- Site Number : 0760001 e mais 3 | 2024-02-29 – 2027-07-21 |
| [NCT00322543](https://clinicaltrials.gov/study/NCT00322543) | Reduced Anti-Platelet Therapy With Pimecrolimus Drug Eluting Stent (RAPID) | Phase 3 | Terminated | 3 | Institute Dante Pazzanese of Cardiology | 2006-05 – 2008-05 |

Fonte: ClinicalTrials.gov (filtro AREA[LocationCountry]Brazil AND AREA[StudyType]INTERVENTIONAL); 2 registros encontrados, 2 exibidos, em ordem de fase e número de participantes. Consultado em 2026-12-25.

<!-- review:end br-lt-20261225-pimecrolimo-1 -->

## Informações de Comercialização no Brasil

<!-- licenses:begin -->

| Registro | Produto | Empresa detentora | Situação |
|------|------|------|------|
| 188300030 | ELIDEL | VIATRIS FARMACEUTICA DO BRASIL LTDA | Ativo |
| 188300116 | VEPAZ | VIATRIS FARMACEUTICA DO BRASIL LTDA | Ativo |
| 100680883 | ELIDEL | NOVARTIS BIOCIENCIAS S.A | Cancelado |

<!-- licenses:end -->

<!-- review:begin br-lf-20261225-pimecrolimo-1 -->

## Resumo dos fatos dos registros no Brasil

Esta tabela é gerada pelo programa a partir dos dados abertos de medicamentos da ANVISA usados neste relatório. Os dados de Pimecrolimo têm 3 registros: 2 vigente(s) e 1 cancelado(s). Os números da tabela contam apenas os registros vigentes, e o texto da coluna de itens é transcrito da ANVISA, sem tradução.

| Categoria | Item (como consta na ANVISA) | Registros vigentes |
|------|------|------|
| Classe terapêutica | ANTINFLAMATORIOS | 2 |
| Categoria regulatória | Novo | 1 |
| Categoria regulatória | Similar | 1 |
| Composição | Monofármaco | 2 |
| Empresa detentora | 11643096000122 - VIATRIS FARMACEUTICA DO BRASIL LTDA | 2 |

Fonte: dados abertos de medicamentos da ANVISA, conforme os dados usados neste relatório; contagem sobre 2 registros vigentes. O programa recalcula esta tabela sempre que os dados de registro mudam. Consultado em 2026-12-25.

<!-- review:end br-lf-20261225-pimecrolimo-1 -->

## Considerações de Segurança

- **Interações Medicamentosas**: nenhuma interação foi encontrada na consulta realizada.
- Registros de literatura descrevem irritação cutânea em usuários de inibidores tópicos de calcineurina que ingeriram álcool, e um caso de demodicidose semelhante à rosácea induzida por pimecrolimo. Também há relatos de tinea incognito após uso de imunomoduladores tópicos, o que reforça a necessidade de excluir infecção fúngica antes do uso.

Consulte a bula para as demais informações de segurança.

## Conclusão e Próximos Passos

**Decisão: Proceed with Guardrails**

**Justificativa:**
Há um ensaio de fase 2 concluído, randomizado e controlado, com 113 participantes, diretamente na dermatite seborreica, além de revisões sistemáticas de ensaios randomizados com pimecrolimo nessa condição. Faltam, porém, os resultados detalhados do ensaio e os dados de segurança da bula.

**Para prosseguir, é necessário:**
- Obter e analisar os resultados do ensaio NCT00403559 e as revisões sistemáticas (PMID 22142161 e 36072203).
- Baixar e analisar a bula da ANVISA (advertências e contraindicações), atualmente ausentes.
- Consultar o mecanismo de ação no DrugBank para completar a análise mecanística.
- Confirmar a indicação aprovada nos registros locais e a compatibilidade da via de administração (tópica).
- Definir um plano de monitoramento de segurança (infecções cutâneas, irritação local) e comparar com os tratamentos padrão (antifúngicos, corticoides).

<!-- review:begin log -->

## Registro de verificação

Abaixo está o registro de verificação desta página: afirmações conferidas com os dados oficiais de registro (dados abertos de medicamentos da ANVISA). As correções se limitam a fatos básicos; as previsões do modelo, os níveis de evidência e as conclusões não foram reescritos. A frase que dizia não haver dados sobre o mecanismo de ação foi substituída por um trecho da bula oficial ou da base de dados citada (com tradução não oficial).

| Data da verificação | Item | Ação | Fonte |
|------|------|------|------|
| 2026-12-21 | Frase “não há dados sobre o mecanismo de ação” substituída por trecho da bula dos EUA | Frase sobre a falta de dados do mecanismo de ação substituída por um trecho com fonte | [DailyMed: pimecrolimus prescribing information, Oceanside Pharmaceuticals](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=6601e43e-ce7d-446a-8568-8e7b24b86f06) |
| 2026-12-25 | Resumo dos fatos dos registros da ANVISA no Brasil (contagem sobre 2 registros vigentes) | Seção com fontes acrescentada | [ANVISA — dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-12-25 | Ensaios registrados no Brasil: 2 (selecionados no ClinicalTrials.gov pelo país do centro de pesquisa) | Seção com fontes acrescentada | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Aviso de isenção de responsabilidade

Este conteúdo é apenas para fins de pesquisa e não constitui aconselhamento médico.
É necessária validação clínica antes de qualquer aplicação clínica.

---


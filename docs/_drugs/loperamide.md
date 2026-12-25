---
layout: default
title: Loperamide
parent: Apenas Predição do Modelo (L5)
nav_order: 423
drugbank_id: DB00836
evidence_level: L5
indication_count: 10
last_modified_at: 2026-11-24
description: "Loperamide: nova indicação prevista, Conjuntivite contagiosa aguda (acute contagious conjunctivitis) (nível de evidência L5). Indicação original: Antidiarreicos simples sem ação antimicrobiana"
monitor_inn: "Loperamide"
predicted_indications: ["acute contagious conjunctivitis", "amebic dysentery", "conjunctivitis", "gastroduodenitis", "pseudomembranous conjunctivitis", "parasitic conjunctivitis", "serous conjunctivitis except viral", "chronic follicular conjunctivitis", "conjunctival folliculosis", "Angelucci syndrome"]
---

# Loperamide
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

## Loperamida: De antidiarreico a conjuntivite contagiosa aguda (previsão sem respaldo)
{: .text-alpha }

## Resumo em Uma Frase

A loperamida é um antidiarreico simples, sem ação antimicrobiana, originalmente usado para controlar a diarreia.
O modelo TxGNN prevê que poderia ser eficaz para **conjuntivite contagiosa aguda (acute contagious conjunctivitis)**, mas **não há nenhum ensaio clínico nem publicação** que sustente essa previsão.
A pontuação alta vem do modelo TxGNN (deep learning) e pode refletir semelhanças que o modelo aprendeu entre doenças relacionadas, não evidência biológica.

---

## Visão Geral Rápida

| Item | Conteúdo |
|------|------|
| Indicação Original | Antidiarreicos simples sem ação antimicrobiana |
| Nova Indicação Prevista | Conjuntivite contagiosa aguda (acute contagious conjunctivitis) |
| Pontuação de Previsão TxGNN | 0,9997 |
| Nível de Evidência | L5 |
| Situação no Mercado Brasileiro | Comercializado (registros ativos: 8 de 21) |
| Número de Registros | 21 (ativos: 8) |
| Decisão Recomendada | Hold |

---

## Por que Esta Previsão é Razoável?

Segundo a seção “Mechanism of Action” da bula aprovada pela FDA dos EUA (Prescribing Information) para Loperamide (tradução não oficial): “Estudos in vitro e em animais mostram que as cápsulas de cloridrato de loperamida atuam retardando a motilidade intestinal e afetando o movimento de água e eletrólitos pelo intestino. A loperamida liga-se ao receptor opiáceo na parede intestinal.” Texto original em inglês: "In vitro and animal studies show that loperamide hydrochloride capsules act by slowing intestinal motility and by affecting water and electrolyte movement through the bowel. Loperamide binds to the opiate receptor in the gut wall." ([DailyMed: loperamide hydrochloride prescribing information, Cardinal Health 107, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=74b9893a-18c3-4117-85c2-edab8e7b3b3b), versão de 2026-07-09; acessado em 2026-11-19). Segundo informações conhecidas, a loperamida é um agonista dos receptores opioides mu periféricos, que age nos neurônios mioentéricos do intestino e reduz a motilidade intestinal. É essa ação que explica seu uso no alívio sintomático da diarreia.

**Na prática, a previsão não é razoável.** Não foi identificado nenhum vínculo mecanístico plausível entre a inibição da motilidade intestinal mediada por opioides e a conjuntivite infecciosa. O papel da loperamida no olho não tem respaldo. A pontuação elevada (0,9997) vem do modelo TxGNN (deep learning) e pode refletir semelhanças que o modelo aprendeu entre doenças relacionadas, não justificativa biológica.

O mesmo padrão aparece nas demais previsões do modelo. Das 10 principais, 7 são variações de conjuntivite ou condições oculares correlatas (com pontuações idênticas em vários casos, sinal de artefato compartilhado), e nenhuma tem ensaio clínico. As duas previsões com alguma literatura, **disenteria amebiana** e **gastroduodenite**, apontam para **risco**, não para benefício (ver "Evidências da Literatura").

---

## Evidências de Ensaios Clínicos

Atualmente não há ensaios clínicos relacionados registrados.

---

## Evidências da Literatura

Para a indicação principal (conjuntivite contagiosa aguda) não há literatura. A tabela abaixo reúne os estudos encontrados para outras previsões do modelo, que servem principalmente como alerta de segurança.

| PMID | Ano | Tipo | Periódico | Principais Achados |
|------|-----|------|------|---------|
| [17241255](https://pubmed.ncbi.nlm.nih.gov/17241255/) | 2007 | Relato de caso | Journal of Travel Medicine | Colite amebiana fulminante (megacólon tóxico) após uso intenso de loperamida; antimotilidade pode agravar a infecção |
| [41924411](https://pubmed.ncbi.nlm.nih.gov/41924411/) | 2026 | Relato de caso | Cureus | Depressão respiratória por loperamida em inflamação gastrointestinal grave pós-quimioterapia, com maior absorção sistêmica |
| [3893119](https://pubmed.ncbi.nlm.nih.gov/3893119/) | 1985 | Revisão | The American Journal of Medicine | Terapias não líquidas e quimioprofilaxia da diarreia aguda; a hidratação oral é a base do tratamento |

---

<!-- review:begin br-lt-20261225-loperamide-1 -->

## Ensaios clínicos registrados no Brasil

Esta tabela lista os ensaios clínicos intervencionais registrados no ClinicalTrials.gov que indicam Loperamide como intervenção estudada e que têm pelo menos um centro de pesquisa no Brasil. Ela não é a mesma coisa que a seção “Evidências de Ensaios Clínicos” desta página: aquela seção trata dos ensaios das indicações previstas pelo modelo, sem filtro de país, enquanto esta tabela responde se o medicamento tem ensaios registrados no Brasil. Os títulos dos ensaios e os nomes dos centros são transcritos do registro e não foram traduzidos. O registro de um ensaio não é evidência de que o medicamento funcione para aquela indicação e não altera o nível de evidência nem a recomendação desta página.

| Número de registro | Título do ensaio | Fase | Situação | Participantes | Centro de pesquisa no Brasil | Período |
|------|------|------|------|------|------|------|
| [NCT02747004](https://clinicaltrials.gov/study/NCT02747004) | A Study of Abemaciclib (LY2835219) Plus Tamoxifen or Abemaciclib Alone in Women With Metastatic Breast Cancer | Phase 2 | Completed | 234 | Hospital São Lucas - PUCRS - ONCOLOGY · Fundação Pio XII - Hospital de Câncer de Barretos · Icesp - Instituto Do Câncer Do Estado de São Paulo e mais 1 | 2016-09-14 – 2026-09-09 |

Fonte: ClinicalTrials.gov (filtro AREA[LocationCountry]Brazil AND AREA[StudyType]INTERVENTIONAL); 1 registro encontrado, 1 exibido, em ordem de fase e número de participantes. Consultado em 2026-12-25.

<!-- review:end br-lt-20261225-loperamide-1 -->

## Informações de Comercialização no Brasil

Há registros válidos e cancelados (números atualizados no resumo rápido); o medicamento está comercializado atualmente.

<!-- review:begin br-lic-20261124b-loperamide-1 -->

> **Correção de verificação (2026-11-24)**: Texto original: “Os 8 registros estão válidos (8 de 8)” Corrigido conforme os dados abertos de medicamentos da ANVISA: o número ou a situação dos registros informado não correspondia aos dados; o texto não traz mais números fixos, e os números atualizados estão no resumo rápido e na tabela de registros desta página. Fonte: [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv).

<!-- review:end br-lic-20261124b-loperamide-1 -->

<!-- licenses:begin -->

| Registro | Produto | Empresa detentora | Situação |
|------|------|------|------|
| 100470318 | DIASEC | SANDOZ DO BRASIL INDÚSTRIA FARMACÊUTICA LTDA | Ativo |
| 100470525 | CLORIDRATO DE LOPERAMIDA | SANDOZ DO BRASIL INDÚSTRIA FARMACÊUTICA LTDA | Ativo |
| 105350156 | INTESTIN | LABORATÓRIO GLOBO SA | Ativo |
| 105350159 | CLORIDRATO DE LOPERAMIDA | LABORATÓRIO GLOBO SA | Ativo |
| 117170026 | KAOSEC | PHARMASCIENCE INDUSTRIA FARMACEUTICA S.A | Ativo |
| 117170085 | CLORIDRATO DE LOPERAMIDA | PHARMASCIENCE INDUSTRIA FARMACEUTICA S.A | Ativo |
| 155840142 | MAGNOSTASE | BRAINFARMA INDÚSTRIA QUÍMICA E FARMACÊUTICA S.A | Ativo |
| 157211211 | IMOSEC | KENVUE LTDA. | Ativo |
| 101910175 | DISTERAN | THERASKIN FARMACEUTICA LTDA. | Cancelado |
| 103700332 | LOPERIN | LABORATÓRIO TEUTO BRASILEIRO S/A | Cancelado |
| 104650339 | MAGNOSTASE | LABORATÓRIO NEO QUÍMICA COMÉRCIO E INDÚSTRIA LTDA | Cancelado |
| 107150075 | DIAFURAN | CAZI QUIMICA FARMACEUTICA INDUSTRIA E COMERCIO LTD | Cancelado |
| 109060077 | COLISEC | JARRELL FARMACÊUTICA LTDA EPP | Cancelado |
| 109220175 | ENTEROSEC | H B FARMA LABORATÓRIOS LTDA | Cancelado |
| 112360015 | IMOSEC | JANSSEN-CILAG FARMACÊUTICA LTDA | Cancelado |
| 112360038 | IMODIUM PLUS | JANSSEN-CILAG FARMACÊUTICA LTDA | Cancelado |
| 117170081 | CLORIDRATO DE LOPERAMIDA | PHARMASCIENCE INDUSTRIA FARMACEUTICA S.A | Cancelado |
| 126250068 | LFM-LOPERAMIDA | LABORATÓRIO FARMACÊUTICO DA MARINHA | Cancelado |
| 141070622 | CLORIDRATO DE LOPERAMIDA | PHARLAB INDÚSTRIA FARMACÊUTICA S.A. | Cancelado |
| 155840464 | CLORIDRATO DE LOPERAMIDA | BRAINFARMA INDÚSTRIA QUÍMICA E FARMACÊUTICA S.A | Cancelado |
| 172870119 | MAGNOSTASE | HYPERA S.A. | Cancelado |

<!-- licenses:end -->

<!-- review:begin br-lic-20261124b-loperamide-2 -->

> **Correção de verificação (2026-11-24)**: Texto original: “Há outros 3 registros cancelados (nº 100470525, 105350156 e 117170026), não listados por limite de 5 registros.” Removido: entre os registros citados como cancelados há registros que constam como ativos nos dados abertos de medicamentos da ANVISA (situação de 2026-11-23); a tabela de registros desta seção agora é gerada por programa a partir desses dados (os ativos primeiro), e os números atualizados estão no resumo rápido. Fonte: [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv).

<!-- review:end br-lic-20261124b-loperamide-2 -->

---

<!-- review:begin br-lf-20261225-loperamide-1 -->

## Resumo dos fatos dos registros no Brasil

Esta tabela é gerada pelo programa a partir dos dados abertos de medicamentos da ANVISA usados neste relatório. Os dados de Loperamide têm 21 registros: 8 vigente(s) e 13 cancelado(s). Os números da tabela contam apenas os registros vigentes, e o texto da coluna de itens é transcrito da ANVISA, sem tradução.

| Categoria | Item (como consta na ANVISA) | Registros vigentes |
|------|------|------|
| Classe terapêutica | ANTIDIARREICOS SIMPLES SEM ACAO ANTIMICROBIANA | 5 |
| Classe terapêutica | ANTIDIARREICOS ADSORVENTES E ANTIFISETICOS | 3 |
| Categoria regulatória | Similar | 4 |
| Categoria regulatória | Genérico | 3 |
| Categoria regulatória | Novo | 1 |
| Composição | Monofármaco | 8 |
| Empresa detentora | 61286647000116 - SANDOZ DO BRASIL INDÚSTRIA FARMACÊUTICA LTDA | 2 |
| Empresa detentora | 17115437000173 - LABORATÓRIO GLOBO SA | 2 |
| Empresa detentora | 25773037000183 - PHARMASCIENCE INDUSTRIA FARMACEUTICA S.A | 2 |
| Empresa detentora | 05161069000110 - BRAINFARMA INDÚSTRIA QUÍMICA E FARMACÊUTICA S.A | 1 |
| Empresa detentora | 59748988000114 - KENVUE LTDA. | 1 |

Fonte: dados abertos de medicamentos da ANVISA, conforme os dados usados neste relatório; contagem sobre 8 registros vigentes. O programa recalcula esta tabela sempre que os dados de registro mudam. Consultado em 2026-12-25.

<!-- review:end br-lf-20261225-loperamide-1 -->

## Considerações de Segurança

- **Contraindicações (segundo o grafo de conhecimento, não texto de bula)**: doença hepática, doença da vesícula biliar, íleo paralítico, obstrução intestinal, miopatia visceral familiar, disenteria, doenças diarreicas, diarreia infecciosa e doenças infecciosas intestinais.
- **Interações medicamentosas**: foram identificadas 100 interações no total. Entre as principais, de gravidade **maior**: abiraterona, ranitidina, fosamprenavir e genfibrozila. De gravidade **moderada**: outros opioides (codeína, di-hidrocodeína, tramadol), anti-histamínicos (clorfeniramina, cetirizina, acrivastina), etanol, salbutamol, alfuzosina, galantamina, foscarnet, fostamatinibe, fostemsavir, gemifloxacino e gilteritinibe.
- **Sinais da literatura**: risco de megacólon tóxico em infecções invasivas (como amebíase) e de depressão respiratória com maior exposição sistêmica em inflamação intestinal grave.

Consulte a bula para as demais informações de segurança.

---

## Conclusão e Próximos Passos

**Decisão: Hold**

**Justificativa:**
- A previsão não tem ensaios clínicos, literatura nem mecanismo plausível (nível L5), e a pontuação alta vem do modelo TxGNN (deep learning) e pode refletir semelhanças aprendidas entre doenças relacionadas, não evidência biológica. O medicamento está comercializado no Brasil, com 8 registros válidos de 21.
- Os únicos sinais da literatura nas previsões relacionadas indicam risco, não benefício.

**Para prosseguir, seria necessário:**
- Dados de mecanismo de ação (MOA) confirmados, por exemplo via DrugBank.
- Obter e analisar as bulas na ANVISA (advertências e contraindicações), pendência que bloqueia a triagem de segurança.
- Algum indício biológico ou pré-clínico que ligue a loperamida à superfície ocular; sem isso, não se recomenda investimento adicional.
- Reavaliar a rota de administração, pois a loperamida é de uso oral e a indicação ocular exigiria via tópica, ainda não avaliada.

<!-- review:begin log -->

## Registro de verificação

Abaixo está o registro de verificação desta página: afirmações conferidas com os dados oficiais de registro (dados abertos de medicamentos da ANVISA). As correções se limitam a fatos básicos; as previsões do modelo, os níveis de evidência e as conclusões não foram reescritos. A frase que dizia não haver dados sobre o mecanismo de ação foi substituída por um trecho da bula oficial ou da base de dados citada (com tradução não oficial).

| Data da verificação | Item | Ação | Fonte |
|------|------|------|------|
| 2026-11-19 | Frase “não há dados sobre o mecanismo de ação” substituída por trecho da bula dos EUA | Frase sobre a falta de dados do mecanismo de ação substituída por um trecho com fonte | [DailyMed: loperamide hydrochloride prescribing information, Cardinal Health 107, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=74b9893a-18c3-4117-85c2-edab8e7b3b3b) |
| 2026-11-24 | “Os 8 registros estão válidos (8 de 8)” → “Há registros válidos e cancelados (números atualizados no resumo rápido)” | Corrigido | [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-11-24 | Removido: “Há outros 3 registros cancelados (nº 100470525, 105350156 e 117170026), não listados por limite de 5 registros.” | Corrigido | [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-12-25 | Resumo dos fatos dos registros da ANVISA no Brasil (contagem sobre 8 registros vigentes) | Seção com fontes acrescentada | [ANVISA — dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-12-25 | Ensaios registrados no Brasil: 1 (selecionados no ClinicalTrials.gov pelo país do centro de pesquisa) | Seção com fontes acrescentada | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Aviso de isenção de responsabilidade

Este conteúdo é apenas para fins de pesquisa e não constitui aconselhamento médico.
É necessária validação clínica antes de qualquer aplicação clínica.

---


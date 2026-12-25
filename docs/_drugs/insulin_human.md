---
layout: default
title: Insulin Human
parent: Apenas Predição do Modelo (L5)
nav_order: 369
evidence_level: L5
indication_count: 10
last_modified_at: 2026-12-15
description: "Insulin Human: nova indicação prevista, Ooforite autoimune (autoimmune oophoritis) (nível de evidência L5). Indicação original: Antidiabéticos"
monitor_inn: "insulin human"
predicted_indications: ["autoimmune oophoritis", "focal stiff limb syndrome", "classic stiff person syndrome", "thiamine-responsive dysfunction syndrome", "opsismodysplasia", "drug-induced localized lipodystrophy", "centrifugal lipodystrophy", "pressure-induced localized lipoatrophy", "pancreatic agenesis", "idiopathic localized lipodystrophy"]
---

# Insulin Human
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

## Insulina humana: Do tratamento do diabetes à ooforite autoimune
{: .text-alpha }

## Resumo em Uma Frase

A insulina humana (Novolin R) é um hormônio utilizado originalmente como antidiabético, no controle da glicemia.
O modelo TxGNN prevê que ela poderia ser eficaz para **ooforite autoimune (autoimmune oophoritis)**,
mas atualmente há **0 ensaios clínicos** e **0 publicações** apoiando esta direção; trata-se apenas de uma previsão computacional.

---

## Visão Geral Rápida

| Item | Conteúdo |
|------|------|
| Indicação Original | Antidiabéticos |
| Nova Indicação Prevista | Ooforite autoimune (autoimmune oophoritis) |
| Pontuação de Previsão TxGNN | 0,9984 |
| Nível de Evidência | L5 |
| Situação no Mercado Brasileiro | Comercializado (registros ativos: 12 de 45) |
| Número de Registros | 45 (ativos: 12) |
| Decisão Recomendada | Hold |

---

## Por que Esta Previsão é Razoável?

Segundo a seção “Mechanism of Action” da bula aprovada pela FDA dos EUA (Prescribing Information) para Insulin Human (tradução não oficial): “A regulação do metabolismo da glicose é a principal atividade das insulinas, incluindo HUMULIN R U-500. As insulinas reduzem a glicemia estimulando a captação periférica de glicose pelo músculo esquelético e pelo tecido adiposo, e inibindo a produção hepática de glicose.” Texto original em inglês: "Regulation of glucose metabolism is the primary activity of insulins, including HUMULIN R U-500. Insulins lower blood glucose by stimulating peripheral glucose uptake by skeletal muscle and fat, and by inhibiting hepatic glucose production." ([DailyMed: Humulin R U-500 Kwikpen (insulin human) prescribing information, Eli Lilly and Company](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b60e8dd0-1d48-4dc9-87fd-e14675255e8c), versão de 2026-07-01; acessado em 2026-11-19). Segundo informações conhecidas, a insulina humana é um hormônio que promove a captação de glicose pelas células e regula o metabolismo de carboidratos, lipídios e proteínas. Sua eficácia no diabetes está consolidada.

A relação entre a indicação original e a nova indicação é fraca. A sinalização da insulina nas células da granulosa e da teca do ovário é fisiologicamente relevante, mas não há evidência de que a insulina module a lesão ovariana autoimune. A pontuação alta vem do modelo TxGNN (deep learning) e pode refletir semelhanças que o modelo aprendeu entre doenças relacionadas, não evidência biológica.

Portanto, a plausibilidade biológica é limitada e especulativa. A ausência de dados de mecanismo de ação restringe a análise.

### Outras previsões do modelo (todas sem evidências clínicas)

| Doença prevista | Pontuação | Nível | Comentário |
|------|------|------|------|
| Síndrome do membro rígido focal | 0,9981 | L5 | Associação indireta: autoimunidade anti-GAD65 compartilhada com diabetes tipo 1; reflete comorbidade, não benefício terapêutico |
| Síndrome da pessoa rígida clássica | 0,9981 | L5 | Mesma lógica: comorbidade, sem efeito conhecido da insulina |
| Síndrome de disfunção responsiva à tiamina | 0,9980 | L5 | A insulina trata o diabetes associado (cuidado de suporte), não a doença de base |
| Opsismodisplasia | 0,9979 | L5 | Ligação especulativa via INPPL1 (SHIP2), regulador da via da insulina/PI3K |
| Lipodistrofia localizada induzida por fármaco | 0,9972 | L5 | Provável artefato: a própria insulina injetável causa lipodistrofia; alerta de segurança |
| Lipodistrofia centrífuga | 0,9970 | L5 | Sem evidência de eficácia |
| Lipoatrofia localizada induzida por pressão | 0,9970 | L5 | Causa mecânica; a insulina injetável pode causar lipoatrofia |
| Agenesia pancreática | 0,9970 | L4 | Reposição de insulina é terapia padrão, mas coerente com a indicação original, sem reposicionamento real |
| Lipodistrofia localizada idiopática | 0,9968 | L5 | Sem mecanismo estabelecido; a insulina pode causar lipodistrofia localizada |

---

<!-- review:begin br-lt-20261225-insulin_human-1 -->

## Ensaios clínicos registrados no Brasil

Esta tabela lista os ensaios clínicos intervencionais registrados no ClinicalTrials.gov que indicam Insulin Human como intervenção estudada e que têm pelo menos um centro de pesquisa no Brasil. Ela não é a mesma coisa que a seção “Evidências de Ensaios Clínicos” desta página: aquela seção trata dos ensaios das indicações previstas pelo modelo, sem filtro de país, enquanto esta tabela responde se o medicamento tem ensaios registrados no Brasil. Os títulos dos ensaios e os nomes dos centros são transcritos do registro e não foram traduzidos. O registro de um ensaio não é evidência de que o medicamento funcione para aquela indicação e não altera o nível de evidência nem a recomendação desta página.

| Número de registro | Título do ensaio | Fase | Situação | Participantes | Centro de pesquisa no Brasil | Período |
|------|------|------|------|------|------|------|
| [NCT00279201](https://clinicaltrials.gov/study/NCT00279201) | The DURABLE Trial: Evaluating the Durability of Starter Insulin Regimens in Patients With Type 2 Diabetes (IOOV) | Phase 4 | Completed | 2091 | For additional information regarding investigative sites for this trial, contact 1-877-CTLILLY (1-877-285-4559, 1-317-615-4559) Mon - Fri from 9 AM to 5 PM Eastern Time (UTC/GMT - 5 hours, EST), or speak with your personal physician. | 2005-12 – 2009-11 |
| [NCT01215955](https://clinicaltrials.gov/study/NCT01215955) | Study of Insulin Lispro in Participants With Inadequately Controlled Type 2 Diabetes | Phase 4 | Completed | 1117 | For additional information regarding investigative sites for this trial, contact 1-877-CTLILLY (1-877-285-4559, 1-317-615-4559) Mon - Fri from 9 AM to 5 PM Eastern Time (UTC/GMT - 5 hours, EST), or speak with your personal physician. | 2010-12 – 2013-01 |
| [NCT01117350](https://clinicaltrials.gov/study/NCT01117350) | Efficacy Assessment of Insulin Glargine Versus LiraglutidE After Oral Agents Failure | Phase 4 | Completed | 978 | Investigational Site Number 076-004 · Investigational Site Number 076-007 · Investigational Site Number 076-001 e mais 3 | 2010-07 – 2013-03 |
| [NCT00405418](https://clinicaltrials.gov/study/NCT00405418) | Lantus Versus Levemir Treat-To-Target | Phase 4 | Completed | 973 | Sanofi-Aventis | 2006-11 |
| [NCT01121835](https://clinicaltrials.gov/study/NCT01121835) | Insulins Glargine and gluLisine strAtegy Versus Premixed Insulin strAteGy: a cOmparative Study | Phase 4 | Completed | 934 | Investigational Site Number 076002 · Investigational Site Number 076005 · Investigational Site Number 076004 e mais 2 | 2010-02 – 2012-03 |
| [NCT00949442](https://clinicaltrials.gov/study/NCT00949442) | Lantus Versus NPH: Comparison in Insulin Naive People Not Adequately Controlled With at Least One Oral Anti Diabetics (OAD) Treatment | Phase 4 | Completed | 708 | Investigational Site Number 076-001 · Investigational Site Number 076-006 · Investigational Site Number 076-005 e mais 4 | 2009-07 – 2012-07 |
| [NCT02967224](https://clinicaltrials.gov/study/NCT02967224) | A "Real World" Trial to Determine Efficacy and Health Outcomes of Toujeo Compared to "Standard of Care" Basal Insulins in Insulin Naïve Patients Initi… | Phase 4 | Completed | 705 | Investigational Site Number 076-001 · Investigational Site Number 076005 · Investigational Site Number 076004 e mais 6 | 2015-11-05 – 2017-10-16 |
| [NCT02967211](https://clinicaltrials.gov/study/NCT02967211) | A "Real World" Trial to Determine Efficacy and Health Outcomes of Toujeo Compared to "Standard of Care" Basal Insulin in Patients Already Using Basal… | Phase 4 | Completed | 609 | Investigational Site Number 076-001 · Investigational Site Number 076008 · Investigational Site Number 076004 e mais 6 | 2015-12-21 – 2017-10-20 |
| [NCT01519674](https://clinicaltrials.gov/study/NCT01519674) | Treatment Intensification With Biphasic Insulin Aspart 30 in Subjects With Type 2 Diabetes Inadequately Controlled on Sitagliptin and Metformin | Phase 4 | Completed | 582 | Novo Nordisk Investigational Site | 2012-06 – 2013-10 |
| [NCT00751114](https://clinicaltrials.gov/study/NCT00751114) | Evaluation of Insulin Glargine Versus Sitagliptin in Insulin-naive Patients | Phase 4 | Completed | 515 | Sanofi-Aventis Administrative Office | 2008-11 – 2011-07 |
| [NCT01175824](https://clinicaltrials.gov/study/NCT01175824) | Comparison of the Efficacy and Safety of Two Insulin Intensification Strategies | Phase 4 | Completed | 478 | For additional information regarding investigative sites for this trial, contact 1-877-CTLILLY (1-877-285-4559, 1-317-615-4559) Mon - Fri from 9 AM to 5 PM Eastern Time (UTC/GMT - 5 hours, EST), or speak with your personal physician. | 2011-04 – 2012-11 |
| [NCT00548808](https://clinicaltrials.gov/study/NCT00548808) | A Study for Type 2 Diabetic Patients | Phase 4 | Completed | 426 | For additional information regarding investigative sites for this trial, contact 1-877-CTLILLY (1-877-285-4559, 1-317-615-4559) Mon - Fri from 9 AM to 5 PM Eastern Time (UTC/GMT - 5 hours, EST), or speak with your personal physician. | 2007-11 – 2009-08 |

Fonte: ClinicalTrials.gov (filtro AREA[LocationCountry]Brazil AND AREA[StudyType]INTERVENTIONAL); 88 registros encontrados, 12 exibidos, em ordem de fase e número de participantes. Consultado em 2026-12-25.

<!-- review:end br-lt-20261225-insulin_human-1 -->

## Informações de Comercialização no Brasil

O medicamento é comercializado no Brasil.

<!-- review:begin br-lic-20261106-insulin_human-1 -->

> **Correção de verificação (2026-11-06)**: Texto original: “Todos os 13 registros encontrados estão válidos; o medicamento é comercializado no Brasil.” Removido: o número ou a situação dos registros informado não correspondia aos dados de registro (dados abertos de medicamentos da ANVISA, em 2026-11-06). Os números atualizados de registros estão no resumo rápido e nas informações de comercialização. Fonte: [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv).

<!-- review:end br-lic-20261106-insulin_human-1 -->

<!-- licenses:begin -->

| Registro | Produto | Empresa detentora | Situação |
|------|------|------|------|
| 110630169 | INSULINA GLARGINA | FUNDAÇÃO OSWALDO CRUZ | Ativo |
| 112080085 | LQFEX - INSULINA HUMANA R | LABORATÓRIO QUÍMICO FARMACÊUTICO DO EXÉRCITO | Ativo |
| 112090144 | FUNED INSULINA R | FUNDAÇÃO EZEQUIEL DIAS - FUNED | Ativo |
| 112600057 | HUMULIN N | ELI LILLY DO BRASIL LTDA | Ativo |
| 112600181 | HUMULIN R | ELI LILLY DO BRASIL LTDA | Ativo |
| 116640007 | INSUNORM R | BIOCON BIOLOGICS DO BRASIL LTDA | Ativo |
| 116640008 | INSUNORM N | BIOCON BIOLOGICS DO BRASIL LTDA | Ativo |
| 117660003 | NOVOLIN R | NOVO NORDISK FARMACÊUTICA DO BRASIL LTDA | Ativo |
| 117660004 | NOVOLIN N | NOVO NORDISK FARMACÊUTICA DO BRASIL LTDA | Ativo |
| 133480002 | AFREZZA | BIOMM SA | Ativo |
| 166740002 | WOSULIN R | GERAIS, COMÉRCIO E IMPORTAÇÃO DE MATERIAIS E EQUIP | Ativo |
| 166740003 | WOSULIN 70/30 | GERAIS, COMÉRCIO E IMPORTAÇÃO DE MATERIAIS E EQUIP | Ativo |
| 100430664 | INSULINA | EUROFARMA LABORATORIOS S.A. | Cancelado |
| 102160206 | EXUBERA | LABORATÓRIOS PFIZER LTDA | Cancelado |
| 102351253 | INSULIV R | EMS S/A | Cancelado |
| 104070107 | IVB - INSULINA HUMANA R | INSTITUTO VITAL BRAZIL S/A | Cancelado |
| 104070111 | IVB - INSULINA HUMANA R | INSTITUTO VITAL BRAZIL S/A | Cancelado |
| 104650458 | INSUNEO N | LABORATÓRIO NEO QUÍMICA COMÉRCIO E INDÚSTRIA LTDA | Cancelado |
| 105740015 | BIOHULIN R | NOVO NORDISK PRODUÇÃO FARMACÊUTICA DO BRASIL LTDA | Cancelado |
| 105740016 | BIOHULIN U | NOVO NORDISK PRODUÇÃO FARMACÊUTICA DO BRASIL LTDA | Cancelado |
| 105740017 | BIOHULIN NPH | NOVO NORDISK PRODUÇÃO FARMACÊUTICA DO BRASIL LTDA | Cancelado |
| 105740025 | BIOHULIN 70/30 | NOVO NORDISK PRODUÇÃO FARMACÊUTICA DO BRASIL LTDA | Cancelado |
| 105740031 | BIOHULIN 90/10 | NOVO NORDISK PRODUÇÃO FARMACÊUTICA DO BRASIL LTDA | Cancelado |
| 105740033 | BIOHULIN 80/20 | NOVO NORDISK PRODUÇÃO FARMACÊUTICA DO BRASIL LTDA | Cancelado |
| 105740052 | BIOHULIN L | NOVO NORDISK PRODUÇÃO FARMACÊUTICA DO BRASIL LTDA | Cancelado |
| 106460186 | INSUGEN R | LABORATORIO QUIMICO FARMACEUTICO BERGAMO LTDA | Cancelado |
| 106460187 | INSUGEN 70/30 | LABORATORIO QUIMICO FARMACEUTICO BERGAMO LTDA | Cancelado |
| 110630119 | INSULINA HUMANA RECOMBINANTE NPH | FUNDAÇÃO OSWALDO CRUZ | Cancelado |
| 110630120 | INSULINA HUMANA RECOMBINANTE R | FUNDAÇÃO OSWALDO CRUZ | Cancelado |
| 112600178 | HUMULIN 70N/30R | ELI LILLY DO BRASIL LTDA | Cancelado |

A tabela mostra até 30 registros (os ativos primeiro), de 45 registros nos dados. A lista completa está na consulta de medicamentos da ANVISA (https://consultas.anvisa.gov.br/#/medicamentos/).

<!-- licenses:end -->

<!-- review:begin br-lic-20261124b-insulin_human-1 -->

> **Correção de verificação (2026-11-24)**: Texto original: “Há outros 8 registros cancelados (incluindo Afrezza, Wosulin 70/30, Wosulin R, Novolin N e Humulin N), todos com a mesma indicação.” Removido: entre os registros citados como cancelados há registros que constam como ativos nos dados abertos de medicamentos da ANVISA (situação de 2026-11-23); a tabela de registros desta seção agora é gerada por programa a partir desses dados (os ativos primeiro), e os números atualizados estão no resumo rápido. Fonte: [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv).

<!-- review:end br-lic-20261124b-insulin_human-1 -->

---

<!-- review:begin br-lf-20261225-insulin_human-1 -->

## Resumo dos fatos dos registros no Brasil

Esta tabela é gerada pelo programa a partir dos dados abertos de medicamentos da ANVISA usados neste relatório. Os dados de Insulin Human têm 45 registros: 12 vigente(s) e 33 cancelado(s). Os números da tabela contam apenas os registros vigentes, e o texto da coluna de itens é transcrito da ANVISA, sem tradução.

| Categoria | Item (como consta na ANVISA) | Registros vigentes |
|------|------|------|
| Classe terapêutica | ANTIDIABETICOS | 12 |
| Categoria regulatória | Biológico | 11 |
| Categoria regulatória | Novo | 1 |
| Composição | Monofármaco | 11 |
| Composição | Associação | 1 |
| Empresa detentora | 43940618000144 - ELI LILLY DO BRASIL LTDA | 2 |
| Empresa detentora | 38108988000180 - BIOCON BIOLOGICS DO BRASIL LTDA | 2 |
| Empresa detentora | 82277955000155 - NOVO NORDISK FARMACÊUTICA DO BRASIL LTDA | 2 |
| Empresa detentora | 04491780000170 - GERAIS, COMÉRCIO E IMPORTAÇÃO DE MATERIAIS E EQUIPAMENTOS MEDIC | 2 |
| Empresa detentora | 33781055000135 - FUNDAÇÃO OSWALDO CRUZ | 1 |
| Empresa detentora | mais 3 itens | 3 |

Fonte: dados abertos de medicamentos da ANVISA, conforme os dados usados neste relatório; contagem sobre 12 registros vigentes. O programa recalcula esta tabela sempre que os dados de registro mudam. Consultado em 2026-12-25.

<!-- review:end br-lf-20261225-insulin_human-1 -->

## Considerações de Segurança

- **Interações medicamentosas**: foram identificadas 297 interações. As principais, de gravidade moderada, incluem:
  - Outros antidiabéticos (metformina, pioglitazona, alogliptina, albiglutida): efeito hipoglicemiante aditivo.
  - Agentes simpatomiméticos e broncodilatadores (epinefrina, fenilefrina, pseudoefedrina, salbutamol): podem alterar a resposta glicêmica.
  - Corticosteroides (hidrocortisona), etinilestradiol e estradiol: podem reduzir o efeito da insulina.
  - Betabloqueador (acebutolol), benazepril, hidroclorotiazida, acetazolamida, doxiciclina, alpelisib e etanol.
  - Interações leves: corticosteroides tópicos (hidrocortisona tópica, alclometasona tópica).
- **Alerta específico do modelo**: a insulina injetável pode causar lipodistrofia localizada (lipohipertrofia e lipoatrofia) nos locais de aplicação. Isso torna contraproducente qualquer uso para as indicações de lipodistrofia previstas.

Para advertências e contraindicações, consulte a bula.

---

## Conclusão e Próximos Passos

**Decisão: Hold**

**Justificativa:**
- A previsão é apenas computacional (L5), sem ensaios clínicos nem literatura, e sem vínculo mecanístico demonstrado entre insulina e ooforite autoimune.

<!-- review:begin br-lic-20261106-insulin_human-2 -->

> **Correção de verificação (2026-11-06)**: Texto original: “A previsão é apenas computacional (L5), sem ensaios clínicos nem literatura, e sem vínculo mecanístico demonstrado entre insulina e ooforite autoimune. Além disso, o medicamento é comercializado no Brasil, com 13 registros válidos de 13.” Removido: o número ou a situação dos registros informado não correspondia aos dados de registro (dados abertos de medicamentos da ANVISA, em 2026-11-06). Os números atualizados de registros estão no resumo rápido e nas informações de comercialização. Fonte: [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv).

<!-- review:end br-lic-20261106-insulin_human-2 -->

**Para prosseguir, é necessário:**
- Obter os dados de mecanismo de ação da insulina humana.
- Revisar a literatura e os registros de ensaios sobre insulina e ooforite autoimune.
- Obter e analisar a bula na ANVISA (advertências e contraindicações), pois a triagem de segurança não pôde ser concluída.
- Esclarecer a situação regulatória atual.
- Se houver interesse em outras previsões, a agenesia pancreática (L4) é a única com coerência clínica, mas equivale à indicação original e não constitui reposicionamento.

<!-- review:begin br-lic-20261106-insulin_human-3 -->

> **Correção de verificação (2026-11-06)**: Texto original: “Esclarecer a situação regulatória atual, já que não há registro válido no Brasil.” Removido: a afirmação de que os registros estariam cancelados, vencidos ou inválidos não correspondia aos dados de registro (dados abertos de medicamentos da ANVISA, em 2026-11-06). Os números atualizados de registros estão no resumo rápido e nas informações de comercialização. Fonte: [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv).

<!-- review:end br-lic-20261106-insulin_human-3 -->

<!-- review:begin log -->

## Registro de verificação

Abaixo está o registro de verificação desta página: afirmações conferidas com os dados oficiais de registro (dados abertos de medicamentos da ANVISA). As correções se limitam a fatos básicos; as previsões do modelo, os níveis de evidência e as conclusões não foram reescritos. A frase que dizia não haver dados sobre o mecanismo de ação foi substituída por um trecho da bula oficial ou da base de dados citada (com tradução não oficial).

| Data da verificação | Item | Ação | Fonte |
|------|------|------|------|
| 2026-11-06 | Removido: “Todos os 13 registros encontrados estão válidos; o” | Corrigido (revisado em 2026-11-24; versão anterior guardada no registro) | [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-11-06 | Removido: “Além disso, o medicamento é comercializado no Brasil, com 13 registros válidos de 13” | Corrigido (revisado em 2026-11-24; versão anterior guardada no registro) | [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-11-06 | Removido: “já que não há registro válido no Brasil” | Corrigido (revisado em 2026-11-24; versão anterior guardada no registro) | [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-11-19 | Frase “não há dados sobre o mecanismo de ação” substituída por trecho da bula dos EUA | Frase sobre a falta de dados do mecanismo de ação substituída por um trecho com fonte | [DailyMed: Humulin R U-500 Kwikpen (insulin human) prescribing information, Eli Lilly and Company](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b60e8dd0-1d48-4dc9-87fd-e14675255e8c) |
| 2026-11-24 | Removido: “Há outros 8 registros cancelados (incluindo Afrezza, Wosulin 70/30, Wosulin R, Novolin N e Humulin N), todos com a mesma indicação.” | Corrigido | [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-12-25 | Resumo dos fatos dos registros da ANVISA no Brasil (contagem sobre 12 registros vigentes) | Seção com fontes acrescentada | [ANVISA — dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-12-25 | Ensaios registrados no Brasil: 12 (selecionados no ClinicalTrials.gov pelo país do centro de pesquisa) | Seção com fontes acrescentada | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Aviso de isenção de responsabilidade

Este conteúdo é apenas para fins de pesquisa e não constitui aconselhamento médico.
É necessária validação clínica antes de qualquer aplicação clínica.

---


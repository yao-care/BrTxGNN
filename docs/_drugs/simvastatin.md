---
layout: default
title: Simvastatin
parent: Apenas Predição do Modelo (L5)
nav_order: 586
evidence_level: L5
indication_count: 5
last_modified_at: 2026-11-24
monitor_inn: "SIMVASTATIN"
predicted_indications: ["brain stem infarction", "cholesterol-ester transfer protein deficiency", "HIV infectious disease", "ABri amyloidosis", "neurodevelopmental disorder with ataxic gait, absent speech, and decreased cortical white matter"]
description: "Simvastatin: nova indicação prevista, Brain stem infarction (nível de evidência L5). Indicação original: ANTILIPEMICOS"
---

# Simvastatin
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

## Simvastatin: Brain stem infarction
{: .text-alpha }

## Resumo em Uma Frase

A sinvastatina (simvastatin) foi originalmente registrada no Brasil como antilipêmico (redutor de lipídios no sangue).
O modelo TxGNN prevê que pode ser eficaz para **hipercolesterolemia familiar (Familial Hypercholesterolemia)**,
atualmente com **8 ensaios clínicos** e **20 publicações** apoiando esta direção. Trata-se, porém, de uma indicação muito próxima da original, mais do que de um reposicionamento propriamente dito.

## Visão Geral Rápida

| Item | Conteúdo |
|------|------|
| Indicação Original | ANTILIPEMICOS |
| Nova Indicação Prevista | Brain stem infarction |
| Pontuação de Previsão TxGNN | 0.9941 |
| Nível de Evidência | L5 |
| Situação no Mercado Brasileiro | Comercializado (registros ativos: 39 de 110) |
| Número de Registros | 110 (ativos: 39) |
| Decisão Recomendada | Proceed with Guardrails |

## Por que Esta Previsão é Razoável?

Segundo a seção “Mechanism of Action” da bula aprovada pela FDA dos EUA (Prescribing Information) para Simvastatin (tradução não oficial): “Sinvastatina é um pró-fármaco e é hidrolisada à sua forma ativa β-hidroxiácido, o ácido de sinvastatina, após a administração. O ácido de sinvastatina e seus metabólitos são inibidores da HMG-CoA redutase, a enzima limitante da velocidade que converte HMG-CoA em mevalonato, um precursor do colesterol.” Texto original em inglês: "Simvastatin is a prodrug and is hydrolyzed to its active β-hydroxyacid form, simvastatin acid, after administration. Simvastatin acid and its metabolites are inhibitors of HMG-CoA reductase, the rate-limiting enzyme that converts HMG-CoA to mevalonate, a precursor of cholesterol." ([DailyMed: Zocor (simvastatin) prescribing information, Organon LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=8f55d5de-5a4f-4a39-8c84-c53976dd6af9), versão de 2025-03-28; acessado em 2026-11-19). Segundo informações conhecidas, a sinvastatina é uma estatina, inibidora da enzima HMG-CoA redutase. Ao reduzir a síntese de colesterol no fígado, aumenta os receptores de LDL e acelera a remoção do LDL-colesterol do sangue.

A hipercolesterolemia familiar é uma doença genética em que a remoção do LDL-colesterol é deficiente, levando a níveis muito elevados e a doença coronariana precoce. Como a sinvastatina já é usada para reduzir lipídios, a nova indicação é uma extensão natural da indicação original: o mesmo mecanismo atua sobre o mesmo problema de fundo, só que em uma população com causa genética.

Vale destacar que o efeito é melhor documentado nas formas heterozigóticas. Nas formas homozigóticas, em especial com ausência total de receptores de LDL, a resposta tende a ser limitada e geralmente exige terapias adicionais.

## Evidências de Ensaios Clínicos

| Número do Ensaio | Fase | Status | Participantes | Principais Achados |
|---------|------|------|------|---------|
| [NCT00552097](https://clinicaltrials.gov/study/NCT00552097) (ENHANCE) | Phase 3 | Concluído | 720 | Ezetimiba + sinvastatina em dose alta vs. sinvastatina isolada na progressão da aterosclerose carotídea em hipercolesterolemia familiar heterozigótica |
| [NCT00129402](https://clinicaltrials.gov/study/NCT00129402) | Phase 3 | Concluído | 248 | Ezetimiba coadministrada com sinvastatina em adolescentes (10–17 anos) com hipercolesterolemia familiar heterozigótica |
| [NCT01709500](https://clinicaltrials.gov/study/NCT01709500) | Phase 3 | Concluído | 249 | Alirocumabe vs. placebo em hipercolesterolemia familiar heterozigótica não controlada com terapia hipolipemiante (sinvastatina provavelmente como terapia de base) |
| [NCT03884452](https://clinicaltrials.gov/study/NCT03884452) | Phase 3 | Concluído | 50 | Eficácia e segurança de ezetimiba adicionada a atorvastatina ou sinvastatina em hipercolesterolemia familiar homozigótica |
| [NCT03885921](https://clinicaltrials.gov/study/NCT03885921) | Phase 3 | Concluído | 44 | Extensão aberta de segurança de longo prazo (até 24 meses) de ezetimiba com atorvastatina ou sinvastatina em hipercolesterolemia familiar homozigótica |
| [NCT00654446](https://clinicaltrials.gov/study/NCT00654446) | Phase 3 | Concluído | 442 | Efeitos renais de rosuvastatina e sinvastatina em dislipidemia tipo IIa/IIb, incluindo hipercolesterolemia familiar heterozigótica |
| [NCT03510884](https://clinicaltrials.gov/study/NCT03510884) | Phase 3 | Concluído | 153 | Alirocumabe vs. placebo em crianças e adolescentes com hipercolesterolemia familiar heterozigótica (papel da sinvastatina pouco claro) |
| [NCT03510715](https://clinicaltrials.gov/study/NCT03510715) | Phase 3 | Concluído | 18 | Alirocumabe aberto em crianças e adolescentes com hipercolesterolemia familiar homozigótica (sinvastatina, no máximo, como terapia de base) |
| [NCT01890967](https://clinicaltrials.gov/study/NCT01890967) | Phase 2 | Concluído | 527 | Estudo de busca de dose de LY3015014 em hipercolesterolemia primária; sinvastatina não é o fármaco em investigação |

Observação: apenas dois ensaios (NCT00552097 e NCT00129402) têm a sinvastatina como componente direto do esquema estudado. Nos demais, ela é terapia de base ou coadjuvante.

## Evidências da Literatura

| PMID | Ano | Tipo | Periódico | Principais Achados |
|------|-----|------|------|---------|
| [18376000](https://pubmed.ncbi.nlm.nih.gov/18376000/) | 2008 | RCT | N Engl J Med | Sinvastatina com ou sem ezetimiba em hipercolesterolemia familiar, avaliando a progressão da aterosclerose (estudo ENHANCE) |
| [18940534](https://pubmed.ncbi.nlm.nih.gov/18940534/) | 2008 | Ensaio clínico | J Am Coll Cardiol | Eficácia e segurança da coadministração de ezetimiba e sinvastatina em adolescentes com hipercolesterolemia familiar heterozigótica |
| [31696945](https://pubmed.ncbi.nlm.nih.gov/31696945/) | 2019 | Revisão sistemática (Cochrane) | Cochrane Database Syst Rev | Estatinas em crianças com hipercolesterolemia familiar |
| [27417002](https://pubmed.ncbi.nlm.nih.gov/27417002/) | 2016 | Estudo de coorte/observacional | J Am Coll Cardiol | Estatinas em hipercolesterolemia familiar: consequências para doença arterial coronariana e mortalidade geral |
| [12908847](https://pubmed.ncbi.nlm.nih.gov/12908847/) | 2003 | Revisão | Drug Saf | Benefícios e riscos da sinvastatina em pacientes com hipercolesterolemia familiar |
| [15794711](https://pubmed.ncbi.nlm.nih.gov/15794711/) | 2005 | Revisão | Expert Opin Drug Saf | Avaliação de benefícios e riscos da sinvastatina na hipercolesterolemia familiar |
| [2679083](https://pubmed.ncbi.nlm.nih.gov/2679083/) | 1989 | Estudo clínico | Am J Med | Redução média do LDL-C de 38% com 20 mg e de 42% com 40 mg de sinvastatina em pacientes com hipercolesterolemia familiar |
| [41824590](https://pubmed.ncbi.nlm.nih.gov/41824590/) | 2026 | Diretriz | J Am Coll Cardiol | Diretriz ACC/AHA 2026 para o manejo da dislipidemia, que substitui a de 2018 |
| [28437620](https://pubmed.ncbi.nlm.nih.gov/28437620/) | 2017 | Diretriz | Endocr Pract | Diretrizes AACE/ACE para manejo da dislipidemia e prevenção de doença cardiovascular |
| [35629051](https://pubmed.ncbi.nlm.nih.gov/35629051/) | 2022 | Estudo transversal | J Clin Med | Imunidade celular em crianças com hipercolesterolemia familiar tratadas com sinvastatina 10 mg (n=26) |

<!-- review:begin br-lt-20261225-simvastatin-1 -->

## Ensaios clínicos registrados no Brasil

Esta tabela lista os ensaios clínicos intervencionais registrados no ClinicalTrials.gov que indicam Simvastatin como intervenção estudada e que têm pelo menos um centro de pesquisa no Brasil. Ela não é a mesma coisa que a seção “Evidências de Ensaios Clínicos” desta página: aquela seção trata dos ensaios das indicações previstas pelo modelo, sem filtro de país, enquanto esta tabela responde se o medicamento tem ensaios registrados no Brasil. Os títulos dos ensaios e os nomes dos centros são transcritos do registro e não foram traduzidos. O registro de um ensaio não é evidência de que o medicamento funcione para aquela indicação e não altera o nível de evidência nem a recomendação desta página.

| Número de registro | Título do ensaio | Fase | Situação | Participantes | Centro de pesquisa no Brasil | Período |
|------|------|------|------|------|------|------|
| [NCT02428374](https://clinicaltrials.gov/study/NCT02428374) | Role of Immune Responses After Acute Myocardial Infarction | Phase 4 | Unknown | 300 | Hospital Sao Paulo - UNIFESP | 2015-05 – 2019-07 |
| [NCT00704548](https://clinicaltrials.gov/study/NCT00704548) | Antihypertensive Effect of Simvastatin in Hypertensive Patients | Phase 4 | Unknown | 92 | Hospital de Clinicas de Porto Alegre | 2008-06 – 2009-09 |
| [NCT00906451](https://clinicaltrials.gov/study/NCT00906451) | Simvastatin Effect on Inflammation and Endothelial Function After Myocardial Infarction | Phase 4 | Completed | 58 | Hospital de Base do Distrito Federal | 2008-11 – 2009-05 |
| [NCT01061450](https://clinicaltrials.gov/study/NCT01061450) | Simvastatin and Diastolic Dysfunction | Phase 4 | Completed | 55 | Instituto de Cardiologia do Distrito Federal | 2006-11 – 2009-08 |
| [NCT00905905](https://clinicaltrials.gov/study/NCT00905905) | Additive Effect of Ezetimibe Upon Simvastatin During Myocardial Infarction | Phase 4 | Completed | 40 | Hospital de Base do Distrito Federal | 2009-05 – 2010-01 |
| [NCT00291863](https://clinicaltrials.gov/study/NCT00291863) | Simvastatin Effect on End Stage Renal Failure Patients Treated by Peritoneal Dialysis | Phase 4 | Unknown | 30 | São Lucas Hospital | 2006-02 – 2006-02 |
| [NCT01205347](https://clinicaltrials.gov/study/NCT01205347) | Effect of Statin Treatment on Insulin Sensitivity During Myocardial Infarction | Phase 4 | Completed | 27 | Hospital de Base do Distrito Federal | 2010-10 – 2013-09 |
| [NCT01321255](https://clinicaltrials.gov/study/NCT01321255) | Fixed Dose Combination Drug (Polypill)for Secondary Cardiovascular Prevention. | Phase 3 | Completed | 2118 | INOVAR Pesquisas clínicas · Centro de Pesquisa SeÇão de Hipeertensão e Nefrología - Instituto Dante Pazzanese · Nefrología Centro de Pesquisa Clínica do Hospital do Rim e Hipertensão e mais 2 | 2012-01 – 2014-06 |
| [NCT00525824](https://clinicaltrials.gov/study/NCT00525824) | 12-week Open-label, Phase IIIb Comparing Efficacy and Safety of Rosuvastatin (CRESTOR™) in Combination With Ezetimibe | Phase 3 | Completed | 1743 | Research Site | 2007-08 – 2008-09 |
| [NCT03510884](https://clinicaltrials.gov/study/NCT03510884) | An Efficacy and Safety Study of Alirocumab in Children and Adolescents With Heterozygous Familial Hypercholesterolemia | Phase 3 | Completed | 153 | Investigational Site Number :0760004 · Investigational Site Number :0760001 | 2018-05-31 – 2022-08-05 |
| [NCT01420549](https://clinicaltrials.gov/study/NCT01420549) | Efficacy/Safety of Rosuvastatin+Ezetimibe in High Risk Patients With Primary Hypercholesterolemia/Mixed Dyslipidemia | Phase 3 | Completed | 129 | Centro de Pesquisas em Diabetes e Doenças Endócrino-Metabólicas- UFC · Centro de Pesquisas Médicas Básica e Clínica · CCBR Brasil Centro de Pesquisas e Análises Clínicas e mais 4 | 2013-03 – 2014-11 |
| [NCT02134626](https://clinicaltrials.gov/study/NCT02134626) | Simvastatin Effect on Portal Hypertension | Phase 3 | Completed | 34 | Federal University of Rio de Janeiro | 2010-08 – 2014-04 |

Fonte: ClinicalTrials.gov (filtro AREA[LocationCountry]Brazil AND AREA[StudyType]INTERVENTIONAL); 18 registros encontrados, 12 exibidos, em ordem de fase e número de participantes. Consultado em 2026-12-25.

<!-- review:end br-lt-20261225-simvastatin-1 -->

## Informações de Comercialização no Brasil

Os cinco principais:

<!-- review:begin br-lic-20261106-simvastatin-1 -->

> **Correção de verificação (2026-11-06)**: Texto original: “O medicamento está comercializado, com **20 registros válidos** atualmente. Os cinco principais:” Removido: o número ou a situação dos registros informado não correspondia aos dados de registro (dados abertos de medicamentos da ANVISA, em 2026-11-06). Os números atualizados de registros estão no resumo rápido e nas informações de comercialização. Fonte: [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv).

<!-- review:end br-lic-20261106-simvastatin-1 -->

<!-- licenses:begin -->

| Registro | Produto | Empresa detentora | Situação |
|------|------|------|------|
| 100290135 | VYTORIN | ORGANON FARMACÊUTICA LTDA. | Ativo |
| 100290215 | ZETSIM | ORGANON FARMACÊUTICA LTDA. | Ativo |
| 100470270 | SINVASTACOR | SANDOZ DO BRASIL INDÚSTRIA FARMACÊUTICA LTDA | Ativo |
| 100470472 | SINVASTATINA | SANDOZ DO BRASIL INDÚSTRIA FARMACÊUTICA LTDA | Ativo |
| 100681124 | SINVASTATINA | NOVARTIS BIOCIENCIAS S.A | Ativo |
| 100890254 | CLINFAR | MERCK S/A | Ativo |
| 101460061 | SINVASCOR | LABORATÓRIOS BALDACCI LTDA | Ativo |
| 101460091 | SINVASCOR EZE | LABORATÓRIOS BALDACCI LTDA | Ativo |
| 102350487 | SINVASTATINA | EMS S/A | Ativo |
| 102351139 | EZETIMIBA + SINVASTATINA | EMS S/A | Ativo |
| 102351255 | SINVALIP | EMS S/A | Ativo |
| 104300043 | UNAK | DIFFUCAP - CHEMOBRÁS QUÍMICA E FARMACÊUTICA LTDA | Ativo |
| 105350185 | SINVASTATINA | LABORATÓRIO GLOBO SA | Ativo |
| 105350188 | SINVASMAX | LABORATÓRIO GLOBO SA | Ativo |
| 105350219 | SIMLIP | LABORATÓRIO GLOBO SA | Ativo |
| 105830814 | EZETIMIBA + SINVASTATINA | GERMED FARMACEUTICA LTDA | Ativo |
| 105830919 | SINVASTATINA | GERMED FARMACEUTICA LTDA | Ativo |
| 109740084 | VASLIP | BIOLAB SANUS FARMACÊUTICA LTDA | Ativo |
| 109740235 | POSICOR SIN | BIOLAB SANUS FARMACÊUTICA LTDA | Ativo |
| 109740263 | SINVASTATINA | BIOLAB SANUS FARMACÊUTICA LTDA | Ativo |
| 109740296 | EZETIMIBA + SINVASTATINA | BIOLAB SANUS FARMACÊUTICA LTDA | Ativo |
| 110390194 | SINVASTATINA | FUNDAÇÃO PARA O REMÉDIO POPULAR - FURP | Ativo |
| 118190226 | SINVASTATINA | MULTILAB INDUSTRIA E COMERCIO DE PRODUTOS FARMACEU | Ativo |
| 118190228 | MENOCOL | MULTILAB INDUSTRIA E COMERCIO DE PRODUTOS FARMACEU | Ativo |
| 118190316 | EMIBAZET SINV | MULTILAB INDUSTRIA E COMERCIO DE PRODUTOS FARMACEU | Ativo |
| 118190370 | SINVASTATINA | MULTILAB INDUSTRIA E COMERCIO DE PRODUTOS FARMACEU | Ativo |
| 118190425 | SINZETAB | MULTILAB INDUSTRIA E COMERCIO DE PRODUTOS FARMACEU | Ativo |
| 118190450 | LIPISTATINA | MULTILAB INDUSTRIA E COMERCIO DE PRODUTOS FARMACEU | Ativo |
| 123520048 | SINVASTATINA | RANBAXY FARMACÊUTICA LTDA | Ativo |
| 123520302 | EZETIMIBA + SINVASTATINA | RANBAXY FARMACÊUTICA LTDA | Ativo |

A tabela mostra até 30 registros (os ativos primeiro), de 110 registros nos dados. A lista completa está na consulta de medicamentos da ANVISA (https://consultas.anvisa.gov.br/#/medicamentos/).

<!-- licenses:end -->

Outros nomes comerciais entre os registros cancelados: Clinfar, Simlip, Sinvastacor, Sinvax e Sinvastamed.

<!-- review:begin br-lf-20261225-simvastatin-1 -->

## Resumo dos fatos dos registros no Brasil

Esta tabela é gerada pelo programa a partir dos dados abertos de medicamentos da ANVISA usados neste relatório. Os dados de Simvastatin têm 110 registros: 39 vigente(s) e 71 cancelado(s). Os números da tabela contam apenas os registros vigentes, e o texto da coluna de itens é transcrito da ANVISA, sem tradução.

| Categoria | Item (como consta na ANVISA) | Registros vigentes |
|------|------|------|
| Classe terapêutica | ANTILIPEMICOS | 39 |
| Categoria regulatória | Genérico | 20 |
| Categoria regulatória | Similar | 17 |
| Categoria regulatória | Novo | 2 |
| Composição | Monofármaco | 25 |
| Composição | Associação | 14 |
| Empresa detentora | 92265552000905 - MULTILAB INDUSTRIA E COMERCIO DE PRODUTOS FARMACEUTICOS LTDA | 6 |
| Empresa detentora | 49475833000106 - BIOLAB SANUS FARMACÊUTICA LTDA | 4 |
| Empresa detentora | 57507378000365 - EMS S/A | 3 |
| Empresa detentora | 17115437000173 - LABORATÓRIO GLOBO SA | 3 |
| Empresa detentora | 45987013000134 - ORGANON FARMACÊUTICA LTDA. | 2 |
| Empresa detentora | mais 15 itens | 21 |

Fonte: dados abertos de medicamentos da ANVISA, conforme os dados usados neste relatório; contagem sobre 39 registros vigentes. O programa recalcula esta tabela sempre que os dados de registro mudam. Consultado em 2026-12-25.

<!-- review:end br-lf-20261225-simvastatin-1 -->

## Considerações de Segurança

- **Contraindicações (com base em grafo de conhecimento, não em texto de bula)**: o grafo de conhecimento associa o fármaco a condições como doença hepática, pancreatite, doenças da vesícula biliar, miopatia e doenças musculares, rabdomiólise, diabetes mellitus e cetoacidose diabética, hiperglicemia, trombocitopenia, gota, doença ulcerosa péptica, distúrbios de coagulação, doença arterial coronariana, síndrome coronariana aguda, infarto do miocárdio, hipotensão, hipofosfatemia e abuso de substâncias. Esses itens exigem confirmação na bula, pois algumas associações (como doença coronariana) podem refletir contexto de uso e não contraindicação real.
- **Interações medicamentosas**: foram identificadas 100 interações; entre as listadas, as de gravidade **maior** envolvem **amiodarona**, **anlodipino** e **fenofibrato**. Há interações **moderadas** com, por exemplo, nifedipino, omeprazol, paclitaxel, zidovudina, etanol, aprepitanto, apalutamida e armodafinila. Os dados compilados indicam que inibidores fortes da CYP3A4 elevam a exposição à sinvastatina e o risco de miopatia e rabdomiólise.
- **Populações específicas**: o uso pediátrico deve ser feito sob supervisão de especialista. Em pessoas com HIV em uso de esquemas com inibidores de protease ou cobicistate, a sinvastatina geralmente deve ser evitada, e há relatos de caso de rabdomiólise nessa combinação.

Para advertências formais de uso, consulte a bula.

## Conclusão e Próximos Passos

**Decisão: Proceed with Guardrails**

**Justificativa:**
- Há vários ensaios de Phase 3 concluídos em hipercolesterolemia familiar, com dois deles incluindo a sinvastatina diretamente (ENHANCE e o estudo em adolescentes), além de revisões Cochrane e diretrizes. Trata-se, na prática, de uso já consolidado e próximo da indicação original, e não de reposicionamento genuíno.
- Faltam dados de bula; por isso a decisão exige cautela. Note-se também que o ENHANCE não mostrou benefício adicional da ezetimiba sobre a progressão da aterosclerose, o que não questiona o efeito da sinvastatina sobre o LDL-C.

<!-- review:begin br-lic-20261106-simvastatin-2 -->

> **Correção de verificação (2026-11-06)**: Texto original: “O mercado brasileiro não tem registros válidos, e faltam dados de bula; por isso a decisão exige cautela.” Removido: a afirmação de que os registros estariam cancelados, vencidos ou inválidos não correspondia aos dados de registro (dados abertos de medicamentos da ANVISA, em 2026-11-06). Os números atualizados de registros estão no resumo rápido e nas informações de comercialização. Fonte: [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv).

<!-- review:end br-lic-20261106-simvastatin-2 -->

**Para prosseguir, é necessário:**
- Obter e analisar a bula na ANVISA (advertências e contraindicações), pois os dados atuais de segurança vêm só de grafo de conhecimento e de interações.
- Confirmar o mecanismo de ação em fonte oficial (DrugBank).
- Definir guardrails de segurança: monitoramento de miopatia e função hepática, controle de doses, revisão de interações via CYP3A4 e protocolo para uso pediátrico sob especialista.
- Esclarecer o papel isolado da sinvastatina nos ensaios em que ela é apenas terapia de base.

<!-- review:begin br-lic-20261106-simvastatin-3 -->

> **Correção de verificação (2026-11-06)**: Texto original: “Confirmar o mecanismo de ação em fonte oficial (DrugBank). / Verificar a situação regulatória: o medicamento está comercializado, com 20 registros válidos no Brasil.” Removido: o número ou a situação dos registros informado não correspondia aos dados de registro (dados abertos de medicamentos da ANVISA, em 2026-11-06). Os números atualizados de registros estão no resumo rápido e nas informações de comercialização. Fonte: [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv).

<!-- review:end br-lic-20261106-simvastatin-3 -->

**Observação sobre as demais previsões do modelo:** as outras indicações previstas (infarto de tronco encefálico, deficiência da proteína de transferência de ésteres de colesterol, hipercolesterolemia por deficiência de colesterol 7-alfa-hidroxilase, amiloidose ABri e um transtorno do neurodesenvolvimento raro) não têm ensaios clínicos nem literatura direta e permanecem em **Hold**. Para HIV, as evidências tratam de dislipidemia e interações medicamentosas, não de eficácia antiviral, e um estudo piloto não detectou atividade anti-HIV da sinvastatina. A hipercolesterolemia autossômica dominante tem respaldo equivalente ao da hipercolesterolemia familiar (Proceed with Guardrails).

<!-- review:begin log -->

## Registro de verificação

Abaixo está o registro de verificação desta página: afirmações conferidas com os dados oficiais de registro (dados abertos de medicamentos da ANVISA). As correções se limitam a fatos básicos; as previsões do modelo, os níveis de evidência e as conclusões não foram reescritos. A frase que dizia não haver dados sobre o mecanismo de ação foi substituída por um trecho da bula oficial ou da base de dados citada (com tradução não oficial).

| Data da verificação | Item | Ação | Fonte |
|------|------|------|------|
| 2026-11-06 | Removido: “O medicamento está comercializado, com **20 registros válidos** atualmente” | Corrigido (revisado em 2026-11-24; versão anterior guardada no registro) | [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-11-06 | Removido: “O mercado brasileiro não tem registros válidos, e f” | Corrigido (revisado em 2026-11-24; versão anterior guardada no registro) | [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-11-06 | Removido: “Verificar a situação regulatória: o medicamento está comercializado, com 20 registros válidos no Brasil” | Corrigido (revisado em 2026-11-24; versão anterior guardada no registro) | [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-11-19 | Frase “não há dados sobre o mecanismo de ação” substituída por trecho da bula dos EUA | Frase sobre a falta de dados do mecanismo de ação substituída por um trecho com fonte | [DailyMed: Zocor (simvastatin) prescribing information, Organon LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=8f55d5de-5a4f-4a39-8c84-c53976dd6af9) |
| 2026-12-25 | Resumo dos fatos dos registros da ANVISA no Brasil (contagem sobre 39 registros vigentes) | Seção com fontes acrescentada | [ANVISA — dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-12-25 | Ensaios registrados no Brasil: 12 (selecionados no ClinicalTrials.gov pelo país do centro de pesquisa) | Seção com fontes acrescentada | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Aviso de isenção de responsabilidade

Este conteúdo é apenas para fins de pesquisa e não constitui aconselhamento médico.
É necessária validação clínica antes de qualquer aplicação clínica.

---


---
layout: default
title: Clopidogrel
parent: Apenas Predição do Modelo (L5)
nav_order: 235
evidence_level: L5
indication_count: 7
monitor_inn: "Clopidogrel"
predicted_indications: ["migraine with brainstem aura", "migraine disorder", "osteoarthritis", "tendinitis", "myositis fibrosa", "idiopathic granulomatous myositis", "rheumatoid arthritis"]
last_modified_at: 2026-11-24
description: "Clopidogrel: nova indicação prevista, enxaqueca com aura de tronco encefálico (migraine with brainstem aura) (nível de evidência L5). No Brasil, registros na ANVISA: 68 (ativos: 30)"
---

# Clopidogrel
{: .fs-9 }

Nível de evidência: **L5** | Indicações previstas: **7** 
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

## Clopidogrel: inibidor do receptor P2Y12 (antiplaquetário) → enxaqueca com aura de tronco encefálico (migraine with brainstem aura)
{: .text-alpha }

## Resumo em Uma Frase

Clopidogrel é um antiplaquetário que bloqueia o receptor P2Y12 das plaquetas.
O modelo TxGNN prevê que pode ser útil para **enxaqueca com aura de tronco encefálico (migraine with brainstem aura)**.
Para esta previsão específica, há **0 ensaios clínicos** e **15 publicações** nos dados compilados, quase todas sobre enxaqueca com aura em pacientes com forame oval patente (FOP), e não sobre o subtipo de tronco encefálico.

## Visão Geral Rápida

| Item | Conteúdo |
|------|------|
| Indicação Original | Não consta nos dados locais |
| Nova Indicação Prevista | enxaqueca com aura de tronco encefálico (migraine with brainstem aura) |
| Pontuação de Previsão TxGNN | 0,9944 |
| Nível de Evidência | L5 |
| Situação no Mercado Brasileiro | Comercializado (registros ativos: 30 de 68) |
| Número de Registros | 68 (ativos: 30) |
| Decisão Recomendada | Hold |

Observação sobre o nível de evidência: nenhuma das publicações citadas estuda diretamente a enxaqueca com aura de tronco encefálico; elas tratam de enxaqueca com aura em geral, de enxaqueca associada a FOP ou de enxaqueca após fechamento de comunicação interatrial. Por isso o nível é L5.

## Por que Esta Previsão é Razoável?

Segundo a seção “Mechanism of Action” da bula aprovada pela FDA dos EUA (Prescribing Information) para Clopidogrel (tradução não oficial): “O clopidogrel é um inibidor da ativação e da agregação plaquetárias por meio da ligação irreversível de seu metabólito ativo à classe P2Y 12 de receptores de ADP nas plaquetas.” Texto original em inglês: "Clopidogrel is an inhibitor of platelet activation and aggregation through the irreversible binding of its active metabolite to the P2Y 12 class of ADP receptors on platelets." ([DailyMed: Plavix (clopidogrel) prescribing information, Sanofi-Aventis U.S. LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=de8b0b67-eb25-4684-83b5-7ad785314227), versão de 2025-05-30; acessado em 2026-11-19). Pela classe farmacológica, o clopidogrel inibe o receptor P2Y12 e reduz a agregação plaquetária.

A hipótese discutida na literatura é que, em pacientes com shunt direita-esquerda (como o FOP), a ativação plaquetária e a microembolia paradoxal, com liberação de mediadores vasoativos e serotoninérgicos, poderiam desencadear a aura. O bloqueio do P2Y12 reduziria esse processo. Estudos pré-clínicos em modelos animais de enxaqueca também sugerem participação do receptor P2Y12, embora esses estudos tenham sido localizados na busca da enxaqueca em geral.

Essa lógica, porém, vem de populações com enxaqueca com aura e FOP. Não há evidência específica para o subtipo de tronco encefálico, e o efeito nele é extrapolação.

## Evidências de Ensaios Clínicos

Atualmente não há ensaios clínicos relacionados registrados para esta indicação específica.

## Evidências da Literatura

| PMID | Ano | Tipo | Periódico | Principais Achados |
|------|-----|------|------|---------|
| [39989443](https://pubmed.ncbi.nlm.nih.gov/39989443/) | 2025 | Revisão sistemática | Headache | Avalia o papel de antitrombóticos na prevenção da enxaqueca |
| [24836213](https://pubmed.ncbi.nlm.nih.gov/24836213/) | 2014 | RCT piloto | Cephalalgia | Estudo piloto randomizado de clopidogrel como profilaxia da enxaqueca |
| [32848048](https://pubmed.ncbi.nlm.nih.gov/32848048/) | 2020 | Coorte observacional | J Investig Med | Clopidogrel 75 mg/dia adicionado ao tratamento em enxaqueca refratária com FOP, como profilaxia complementar |
| [16103551](https://pubmed.ncbi.nlm.nih.gov/16103551/) | 2005 | Coorte observacional | Heart | Clopidogrel reduziu a enxaqueca com aura após fechamento transcateter de FOP e comunicação interatrial |
| [30478066](https://pubmed.ncbi.nlm.nih.gov/30478066/) | 2018 | Revisão retrospectiva | Neurology | Uso off-label de tienopiridinas em pacientes com enxaqueca e FOP |
| [30478067](https://pubmed.ncbi.nlm.nih.gov/30478067/) | 2018 | Piloto aberto | Neurology | Ticagrelor (mesma classe, outro fármaco) em enxaqueca refratária com FOP |
| [24770421](https://pubmed.ncbi.nlm.nih.gov/24770421/) | 2014 | Revisão retrospectiva | Cephalalgia | Clopidogrel como terapia primária em enxaqueca com shunt direita-esquerda |
| [26908949](https://pubmed.ncbi.nlm.nih.gov/26908949/) | 2016 | RCT (fechamento de FOP, não é fármaco) | Eur Heart J | Fechamento percutâneo de FOP na enxaqueca com aura; intervenção é o dispositivo |
| [15966922](https://pubmed.ncbi.nlm.nih.gov/15966922/) | 2005 | Série de casos | J Interv Cardiol | Enxaqueca intensa após fechamento de comunicação interatrial, com alívio rápido após 300 mg de clopidogrel |
| [22992406](https://pubmed.ncbi.nlm.nih.gov/22992406/) | 2012 | Relato de caso | Cephalalgia | Enxaqueca de novo após fechamento de comunicação interatrial; eficácia exclusiva da ticlopidina |

<!-- review:begin br-lt-20261225-clopidogrel-1 -->

## Ensaios clínicos registrados no Brasil

Esta tabela lista os ensaios clínicos intervencionais registrados no ClinicalTrials.gov que indicam Clopidogrel como intervenção estudada e que têm pelo menos um centro de pesquisa no Brasil. Ela não é a mesma coisa que a seção “Evidências de Ensaios Clínicos” desta página: aquela seção trata dos ensaios das indicações previstas pelo modelo, sem filtro de país, enquanto esta tabela responde se o medicamento tem ensaios registrados no Brasil. Os títulos dos ensaios e os nomes dos centros são transcritos do registro e não foram traduzidos. O registro de um ensaio não é evidência de que o medicamento funcione para aquela indicação e não altera o nível de evidência nem a recomendação desta página.

| Número de registro | Título do ensaio | Fase | Situação | Participantes | Centro de pesquisa no Brasil | Período |
|------|------|------|------|------|------|------|
| [NCT00153062](https://clinicaltrials.gov/study/NCT00153062) | PRoFESS - Prevention Regimen For Effectively Avoiding Second Strokes | Phase 4 | Completed | 20332 | 9.159.2869 Complexo Hospitalar Universitario Prof Edgard Santos · 9.159.2853 Boehringer Ingelheim Investigational Site | 2003-08 |
| [NCT01113372](https://clinicaltrials.gov/study/NCT01113372) | Optimized Duration of Clopidogrel Therapy Following Treatment With the Endeavor - Optimize Trial | Phase 4 | Completed | 3119 | UNICOR · Hospital Anchieta · Hospital do Coração do Brasil e mais 29 | 2010-04 – 2015-07 |
| [NCT02777580](https://clinicaltrials.gov/study/NCT02777580) | STrategic Reperfusion in Elderly Patients Early After Myocardial Infarction | Phase 4 | Completed | 609 | Centro de Pesquisa São Lucas - Hospital E Maternidade Celso Pierro | 2017-08-01 – 2023-09-30 |
| [NCT02428374](https://clinicaltrials.gov/study/NCT02428374) | Role of Immune Responses After Acute Myocardial Infarction | Phase 4 | Unknown | 300 | Hospital Sao Paulo - UNIFESP | 2015-05 – 2019-07 |
| [NCT06873321](https://clinicaltrials.gov/study/NCT06873321) | VTE Incidence After Rivaroxaban + Aspirin or SAPT After Lower-limb Revascularization | Phase 4 | Recruiting | 100 | Hospital das Clínicas, Federal University of Pernambuco | 2024-02-24 – 2025-07-30 |
| [NCT00335452](https://clinicaltrials.gov/study/NCT00335452) | Clopidogrel Optimal Loading Dose Usage to Reduce Recurrent EveNTs/Optimal Antiplatelet Strategy for InterventionS | Phase 3 | Completed | 25086 | Sanofi-Aventis Administrative Office | 2006-06 – 2009-09 |
| [NCT00391872](https://clinicaltrials.gov/study/NCT00391872) | A Comparison of Ticagrelor (AZD6140) and Clopidogrel in Patients With Acute Coronary Syndrome | Phase 3 | Completed | 18624 | Research Site | 2006-10 – 2009-03 |
| [NCT01813435](https://clinicaltrials.gov/study/NCT01813435) | GLOBAL LEADERS: A Clinical Study Comparing Two Forms of Anti-platelet Therapy After Stent Implantation | Phase 3 | Completed | 15991 | Research centre Rio de Janeiro, 5503 · Research centre Rio de Janeiro, 5504 · Research centre Sao Paulo, 5501 e mais 2 | 2013-07-01 – 2018-04-26 |
| [NCT00050817](https://clinicaltrials.gov/study/NCT00050817) | Clopidogrel for High Atherothrombotic Risk and Ischemic Stabilization, Management and Avoidance (CHARISMA) | Phase 3 | Completed | 15603 | Sanofi-aventis Administrative Office | 2002-10 – 2005-08 |
| [NCT01732822](https://clinicaltrials.gov/study/NCT01732822) | A Study Comparing Cardiovascular Effects of Ticagrelor and Clopidogrel in Patients With Peripheral Artery Disease | Phase 3 | Completed | 13885 | Research Site | 2012-12-04 – 2016-09-26 |
| [NCT00699998](https://clinicaltrials.gov/study/NCT00699998) | A Comparison of Prasugrel and Clopidogrel in Acute Coronary Syndrome Subjects | Phase 3 | Completed | 9326 | For additional information regarding investigative sites for this trial, contact 1-877-CTLILLY (1-877-285-4559, 1-317-615-4559) Mon - Fri from 9 AM to 5 PM Eastern Time (UTC/GMT - 5 hours, EST), or speak with your personal physician. | 2008-06 – 2012-04 |
| [NCT00249873](https://clinicaltrials.gov/study/NCT00249873) | Atrial Fibrillation Clopidogrel Trial With Irbesartan for Prevention of Vascular Events (ACTIVE A) | Phase 3 | Completed | 7554 | Sanofi-Aventis Administrative Office | 2003-06 – 2009-03 |

Fonte: ClinicalTrials.gov (filtro AREA[LocationCountry]Brazil AND AREA[StudyType]INTERVENTIONAL); 26 registros encontrados, 12 exibidos, em ordem de fase e número de participantes. Consultado em 2026-12-25.

<!-- review:end br-lt-20261225-clopidogrel-1 -->

## Informações de Comercialização no Brasil

<!-- licenses:begin -->

| Registro | Produto | Empresa detentora | Situação |
|------|------|------|------|
| 100431025 | PLAQ | EUROFARMA LABORATORIOS S.A. | Ativo |
| 100431133 | BISSULFATO DE CLOPIDOGREL | EUROFARMA LABORATORIOS S.A. | Ativo |
| 100470423 | PLAGREL | SANDOZ DO BRASIL INDÚSTRIA FARMACÊUTICA LTDA | Ativo |
| 100470424 | BISSULFATO DE CLOPIDOGREL | SANDOZ DO BRASIL INDÚSTRIA FARMACÊUTICA LTDA | Ativo |
| 100681134 | BISSULFATO DE CLOPIDOGREL | NOVARTIS BIOCIENCIAS S.A | Ativo |
| 102351196 | BISSULFATO DE CLOPIDOGREL | EMS S/A | Ativo |
| 102351202 | PLAQUEVIX | EMS S/A | Ativo |
| 103700723 | BISSULFATO DE CLOPIDOGREL | LABORATÓRIO TEUTO BRASILEIRO S/A | Ativo |
| 105730049 | BISSULFATO DE CLOPIDROGREL | ACHÉ LABORATÓRIOS FARMACÊUTICOS S.A | Ativo |
| 105730401 | CLOPIN | ACHÉ LABORATÓRIOS FARMACÊUTICOS S.A | Ativo |
| 105730718 | CLOPIN DUO | ACHÉ LABORATÓRIOS FARMACÊUTICOS S.A | Ativo |
| 105830718 | CLOPIPLAX | GERMED FARMACEUTICA LTDA | Ativo |
| 105830929 | BISSULFATO DE CLOPIDOGREL | GERMED FARMACEUTICA LTDA | Ativo |
| 109740218 | ATEROGREL | BIOLAB SANUS FARMACÊUTICA LTDA | Ativo |
| 109740329 | BISSULFATO DE CLOPIDOGREL | BIOLAB SANUS FARMACÊUTICA LTDA | Ativo |
| 110390170 | BISSULFATO DE CLOPIDOGREL | FUNDAÇÃO PARA O REMÉDIO POPULAR - FURP | Ativo |
| 118190338 | BISSULFATO DE CLOPIDOGREL | MULTILAB INDUSTRIA E COMERCIO DE PRODUTOS FARMACEU | Ativo |
| 123520207 | BISSULFATO DE CLOPIDOGREL | RANBAXY FARMACÊUTICA LTDA | Ativo |
| 151430013 | CLOPIVIX | DR. REDDYS FARMACÊUTICA DO BRASIL LTDA | Ativo |
| 151670046 | BISSULFATO DE CLOPIDOGREL | AUROBINDO PHARMA INDÚSTRIA FARMACÊUTICA LIMITADA | Ativo |
| 154230226 | BISSULFATO DE CLOPIDOGREL | GEOLAB INDÚSTRIA FARMACÊUTICA S/A | Ativo |
| 154230244 | VIXGREL | GEOLAB INDÚSTRIA FARMACÊUTICA S/A | Ativo |
| 155370057 | BISSULFATO DE CLOPIDOGREL | ACCORD FARMACÊUTICA LTDA | Ativo |
| 155840501 | PLAVINEO | BRAINFARMA INDÚSTRIA QUÍMICA E FARMACÊUTICA S.A | Ativo |
| 155840510 | BISSULFATO DE CLOPIDOGREL | BRAINFARMA INDÚSTRIA QUÍMICA E FARMACÊUTICA S.A | Ativo |
| 167730534 | BISSULFATO DE CLOPIDOGREL | LEGRAND PHARMA INDÚSTRIA FARMACÊUTICA LTDA | Ativo |
| 167730539 | CLOPIDO-GRAN | LEGRAND PHARMA INDÚSTRIA FARMACÊUTICA LTDA | Ativo |
| 178170861 | LOPIGREL | COSMED INDUSTRIA DE COSMETICOS E MEDICAMENTOS S.A. | Ativo |
| 183260045 | BISSULFATO DE CLOPIDOGREL | SANOFI MEDLEY FARMACÊUTICA LTDA. | Ativo |
| 183260370 | PLAVIX | SANOFI MEDLEY FARMACÊUTICA LTDA. | Ativo |

A tabela mostra até 30 registros (os ativos primeiro), de 68 registros nos dados. A lista completa está na consulta de medicamentos da ANVISA (https://consultas.anvisa.gov.br/#/medicamentos/).

<!-- licenses:end -->

<!-- review:begin br-lic-20261106-clopidogrel-1 -->

> **Correção de verificação (2026-11-06)**: Texto original: “Segundo os dados compilados, o clopidogrel consta como comercializado no Brasil, com 9 registros válidos e 11 cancelados. A lista de registros pode estar incompleta, e os dados não trazem a relação detalhada de registros, nomes comerciais e formas farmacêuticas.” Removido: a afirmação de que os registros estariam cancelados, vencidos ou inválidos não correspondia aos dados de registro (dados abertos de medicamentos da ANVISA, em 2026-11-06). Os números atualizados de registros estão no resumo rápido e nas informações de comercialização. Fonte: [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv).

<!-- review:end br-lic-20261106-clopidogrel-1 -->

<!-- review:begin br-lic-20261124c-clopidogrel-1 -->

> **Correção de verificação (2026-11-24)**: Texto original: “A lista de registros pode estar incompleta, e os dados não trazem a relação detalhada de registros, nomes comerciais e formas farmacêuticas.” Removido: a frase dizia que a lista de registros seria parcial ou não estaria disponível; os dados abertos de medicamentos da ANVISA usados nesta página trazem todos os registros do medicamento, que estão na tabela desta seção gerada por programa (os números atualizados estão no resumo rápido e na tabela). Fonte: [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv).

<!-- review:end br-lic-20261124c-clopidogrel-1 -->

<!-- review:begin br-lf-20261225-clopidogrel-1 -->

## Resumo dos fatos dos registros no Brasil

Esta tabela é gerada pelo programa a partir dos dados abertos de medicamentos da ANVISA usados neste relatório. Os dados de Clopidogrel têm 68 registros: 30 vigente(s) e 38 cancelado(s). Os números da tabela contam apenas os registros vigentes, e o texto da coluna de itens é transcrito da ANVISA, sem tradução.

| Categoria | Item (como consta na ANVISA) | Registros vigentes |
|------|------|------|
| Classe terapêutica | OUTROS MEDICAMENTOS DE ACAO NO APARELHO CARDIOVASCULAR | 26 |
| Classe terapêutica | OUTROS PRODUTOS COM ACAO NO APARELHO CARDIOVASCULAR | 3 |
| Categoria regulatória | Genérico | 17 |
| Categoria regulatória | Similar | 11 |
| Categoria regulatória | Novo | 2 |
| Composição | Monofármaco | 29 |
| Composição | Associação | 1 |
| Empresa detentora | 60659463002992 - ACHÉ LABORATÓRIOS FARMACÊUTICOS S.A | 3 |
| Empresa detentora | 61190096000192 - EUROFARMA LABORATORIOS S.A. | 2 |
| Empresa detentora | 61286647000116 - SANDOZ DO BRASIL INDÚSTRIA FARMACÊUTICA LTDA | 2 |
| Empresa detentora | 57507378000365 - EMS S/A | 2 |
| Empresa detentora | 45992062000165 - GERMED FARMACEUTICA LTDA | 2 |
| Empresa detentora | mais 14 itens | 19 |

Fonte: dados abertos de medicamentos da ANVISA, conforme os dados usados neste relatório; contagem sobre 30 registros vigentes. O programa recalcula esta tabela sempre que os dados de registro mudam. Consultado em 2026-12-25.

<!-- review:end br-lf-20261225-clopidogrel-1 -->

## Considerações de Segurança

- **Interações medicamentosas** (100 interações encontradas; principais exemplos):
  - Gravidade maior: rabeprazol, omeprazol, esomeprazol, pioglitazona, loperamida, repaglinida.
  - Gravidade moderada: ácido acetilsalicílico, bupropiona, morfina, cimetidina, claritromicina, lansoprazol, pantoprazol, fenfluramina, dexfenfluramina, eluxadolina, ópio, sibutramina.
  - Gravidade menor: dexlansoprazol, glimepirida.
- **Condições de risco associadas ao fármaco** (relações de contraindicação registradas nas bases de dados, não texto de bula): insuficiência hepática aguda, hepatite, doença da coagulação sanguínea, lesão/trauma, púrpura trombocitopênica, úlcera péptica ativa e hemorragia intracraniana.

Consulte a bula para as advertências e contraindicações oficiais.

## Conclusão e Próximos Passos

**Decisão: Hold**

**Justificativa:**
- Apesar da pontuação alta (0,9944), nenhum estudo avalia diretamente a enxaqueca com aura de tronco encefálico. A evidência vem de enxaqueca com aura associada a FOP, com estudos pequenos, observacionais ou piloto. Não há ensaios clínicos registrados para este subtipo.

**Para prosseguir, é necessário:**
- Estudos ou séries de casos que avaliem especificamente a enxaqueca com aura de tronco encefálico.
- Dados do mecanismo de ação e da bula (advertências e contraindicações) vindos da ANVISA.
- Avaliação do risco de sangramento e das interações (em especial com inibidores da bomba de prótons) em pacientes com enxaqueca.
- Leitura completa do ensaio COMPETE (PMID 42526943), que é voltado à enxaqueca em geral com FOP, para julgar a relevância ao subtipo.

<!-- review:begin log -->

## Registro de verificação

Abaixo está o registro de verificação desta página: afirmações conferidas com os dados oficiais de registro (dados abertos de medicamentos da ANVISA). As correções se limitam a fatos básicos; as previsões do modelo, os níveis de evidência e as conclusões não foram reescritos. A frase que dizia não haver dados sobre o mecanismo de ação foi substituída por um trecho da bula oficial ou da base de dados citada (com tradução não oficial).

| Data da verificação | Item | Ação | Fonte |
|------|------|------|------|
| 2026-11-06 | Removido: “Segundo os dados compilados, o clopidogrel consta como comercializado no Brasil, com 9 registros válidos e 11 cancelados” | Corrigido (revisado em 2026-11-24; versão anterior guardada no registro) | [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-11-19 | Frase “não há dados sobre o mecanismo de ação” substituída por trecho da bula dos EUA | Frase sobre a falta de dados do mecanismo de ação substituída por um trecho com fonte | [DailyMed: Plavix (clopidogrel) prescribing information, Sanofi-Aventis U.S. LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=de8b0b67-eb25-4684-83b5-7ad785314227) |
| 2026-11-24 | Removido: “A lista de registros pode estar incompleta, e os dados não trazem a relação detalhada de registros, nomes comerciais e formas farmacêuticas.” | Corrigido | [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-12-25 | Resumo dos fatos dos registros da ANVISA no Brasil (contagem sobre 30 registros vigentes) | Seção com fontes acrescentada | [ANVISA — dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-12-25 | Ensaios registrados no Brasil: 12 (selecionados no ClinicalTrials.gov pelo país do centro de pesquisa) | Seção com fontes acrescentada | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Aviso de isenção de responsabilidade

Este conteúdo é apenas para fins de pesquisa e não constitui aconselhamento médico.
É necessária validação clínica antes de qualquer aplicação clínica.

---


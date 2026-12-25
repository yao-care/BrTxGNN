---
layout: default
title: Prilocaine
parent: Apenas Predição do Modelo (L5)
nav_order: 549
drugbank_id: DB00750
evidence_level: L5
indication_count: 10
last_modified_at: 2026-11-24
description: "Prilocaine: nova indicação prevista, Conjuntivite papilar (papillary conjunctivitis) (nível de evidência L5). Indicação original: Anestésicos locais"
monitor_inn: "Prilocaine"
predicted_indications: ["papillary conjunctivitis", "manic bipolar affective disorder", "bronchitis", "migraine disorder", "neuralgia", "migraine with brainstem aura", "atopic eczema", "allergic asthma", "rhinitis", "rosacea conjunctivitis"]
---

# Prilocaine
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

## Prilocaína: De anestésico local para Conjuntivite Papilar (predição principal do modelo)
{: .text-alpha }

## Resumo em Uma Frase

Prilocaína é um anestésico local do tipo amida, registrado na ANVISA na classe dos "anestésicos" e "anestésicos locais".
O modelo TxGNN prevê que pode ser eficaz para **conjuntivite papilar (papillary conjunctivitis)**, mas não há nenhum ensaio clínico nem publicação que apoie essa direção (**0 ensaios clínicos** e **0 publicações**).
Entre as 10 indicações previstas, a única com sinal minimamente plausível é a **neuralgia (neuralgia)**, com **2 ensaios clínicos** listados (apenas 1 diretamente relacionado) e **13 publicações**, em sua maioria sobre neuralgia pós-herpética com o creme EMLA.

## Visão Geral Rápida

| Item | Conteúdo |
|------|------|
| Indicação Original | Anestésicos locais |
| Nova Indicação Prevista (1ª colocada) | Conjuntivite papilar (papillary conjunctivitis) |
| Pontuação de Previsão TxGNN | 0,9978 |
| Nível de Evidência | L5 |
| Situação no Mercado Brasileiro | Comercializado (registros ativos: 5 de 14) |
| Número de Registros | 14 (ativos: 5) |
| Decisão Recomendada | Hold |

> Observação: a indicação em primeiro lugar no ranking do modelo não tem nenhuma evidência. A indicação com mais evidência é a neuralgia (nível L2 segundo a pontuação compilada, com ressalvas importantes; ver abaixo).

## Por que Esta Previsão é Razoável?

Segundo a seção “Mechanism of Action” da bula aprovada pela FDA dos EUA (Prescribing Information) para Prilocaine (tradução não oficial): “A prilocaína estabiliza a membrana neuronal ao inibir os fluxos iônicos necessários para o início e a condução dos impulsos, produzindo, desse modo, a ação anestésica local.” Texto original em inglês: "Prilocaine stabilizes the neuronal membrane by inhibiting the ionic fluxes required for the initiation and conduction of impulses, thereby effecting local anesthetic action." ([DailyMed: Citanest Plain (prilocaine hydrochloride) prescribing information, Dentsply Pharmaceutical Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=db23a56f-1e41-4843-9220-1b2e3059db41), versão de 2021-11-10; acessado em 2026-11-19). Segundo informações conhecidas, a prilocaína é um anestésico local do tipo amida que bloqueia canais de sódio dependentes de voltagem, e sua eficácia como anestésico local é estabelecida. Mecanisticamente, esse bloqueio poderia aliviar sintomas ligados à ativação de fibras nervosas, como dor ou desconforto.

Para **conjuntivite papilar**, o benefício se limitaria, no máximo, ao alívio do desconforto da superfície ocular. Não trataria a causa alérgica ou mecânica da inflamação, e o uso prolongado de anestésicos locais no olho é prejudicial à córnea. A previsão tem, portanto, baixa plausibilidade biológica e é puramente computacional.

Entre as demais previsões, a **neuralgia** é a mais coerente: a prilocaína, geralmente combinada com lidocaína (creme EMLA), atua nos nociceptores periféricos, e há relatos antigos de alívio na neuralgia pós-herpética. Contudo, isso é mais uma extensão da indicação anestésica existente do que um reposicionamento verdadeiro. Outras previsões (transtorno bipolar maníaco, bronquite, enxaqueca com aura do tronco encefálico, conjuntivite da rosácea) não têm base mecanística clara.

## Evidências de Ensaios Clínicos

A indicação em primeiro lugar (conjuntivite papilar) não tem ensaios clínicos registrados. Abaixo, os ensaios disponíveis para a indicação com maior volume de evidência (neuralgia):

| Número do Ensaio | Fase | Status | Participantes | Principais Achados |
|---------|------|------|------|---------|
| [NCT00916942](https://clinicaltrials.gov/study/NCT00916942) | Phase 2 | Concluído | 20 | Estudo aberto sobre creme de lidocaína 2,5%/prilocaína 2,5% como pré-tratamento do adesivo de capsaicina NGX-4010 em neuralgia pós-herpética. Avalia tolerabilidade, não eficácia contra a neuralgia; pequeno, sem controle e com efeito da combinação não atribuível à prilocaína isolada |
| [NCT06899438](https://clinicaltrials.gov/study/NCT06899438) | N/A | Concluído | 38 | Toxina botulínica A vs. prilocaína na síndrome dolorosa miofascial. Relevância baixa para a nova indicação |

Para enxaqueca, o único ensaio listado (NCT02403687, estudo observacional de AINEs tópicos, 300 participantes) não testa prilocaína e tem relevância não confirmada.

## Evidências da Literatura

Publicações mais relevantes para neuralgia (a literatura para as demais indicações é indireta ou sobre segurança):

| PMID | Ano | Tipo | Periódico | Principais Achados |
|------|-----|------|------|---------|
| [2616182](https://pubmed.ncbi.nlm.nih.gov/2616182/) | 1989 | Estudo clínico | Pain | EMLA 5% por 24 h em 12 pacientes com neuralgia pós-herpética refratária: melhora significativa da dor em 6 h, com perfil farmacocinético |
| [2493878](https://pubmed.ncbi.nlm.nih.gov/2493878/) | 1989 | Estudo clínico | BMJ | Creme de lignocaína-prilocaína em neuralgia pós-herpética (sem resumo disponível) |
| [22182397](https://pubmed.ncbi.nlm.nih.gov/22182397/) | 2011 | Estudo clínico | BMC Anesthesiology | Tolerabilidade do adesivo de capsaicina 8% após pré-tratamento com creme lidocaína/prilocaína em neuralgia pós-herpética |
| [8695081](https://pubmed.ncbi.nlm.nih.gov/8695081/) | 1996 | Relato de caso | J Clin Anesth | Tratamento bem-sucedido com EMLA de neuralgia pós-herpética resistente a outras terapias |
| [1430539](https://pubmed.ncbi.nlm.nih.gov/1430539/) | 1992 | Revisão | J Dermatol Surg Oncol | EMLA como anestésico tópico eficaz e seguro; cita uso em neuralgia pós-herpética entre outras indicações |
| [10342425](https://pubmed.ncbi.nlm.nih.gov/10342425/) | 1999 | Estudo experimental | Pain | Resultado negativo: EMLA não reduziu a dor da capsaicina tópica 1% em 9 voluntários saudáveis |
| [41777672](https://pubmed.ncbi.nlm.nih.gov/41777672/) | 2026 | Coorte retrospectiva | Front Aging Neurosci | EMLA isolado vs. bloqueio paravertebral + EMLA para tolerabilidade do adesivo de capsaicina 8% em neuralgia pós-herpética torácica |
| [7897165](https://pubmed.ncbi.nlm.nih.gov/7897165/) | 1995 | Relato de caso | J Allergy Clin Immunol | Dermatite alérgica de contato induzida por EMLA, com papel da prilocaína como imunógeno |

Alertas de segurança vindos da literatura de outras indicações: em dermatite atópica, a pele com barreira comprometida aumenta a absorção sistêmica, com relato de convulsões e metemoglobinemia em criança após EMLA ([27397059](https://pubmed.ncbi.nlm.nih.gov/27397059/)), além de alergia de contato e púrpura. Para enxaqueca, a única publicação listada ([37400308](https://pubmed.ncbi.nlm.nih.gov/37400308/), 2023) trata de função microvascular em mulheres com SOP e não testa prilocaína.

<!-- review:begin br-lt-20261225-prilocaine-1 -->

## Ensaios clínicos registrados no Brasil

Esta tabela lista os ensaios clínicos intervencionais registrados no ClinicalTrials.gov que indicam Prilocaine como intervenção estudada e que têm pelo menos um centro de pesquisa no Brasil. Ela não é a mesma coisa que a seção “Evidências de Ensaios Clínicos” desta página: aquela seção trata dos ensaios das indicações previstas pelo modelo, sem filtro de país, enquanto esta tabela responde se o medicamento tem ensaios registrados no Brasil. Os títulos dos ensaios e os nomes dos centros são transcritos do registro e não foram traduzidos. O registro de um ensaio não é evidência de que o medicamento funcione para aquela indicação e não altera o nível de evidência nem a recomendação desta página.

| Número de registro | Título do ensaio | Fase | Situação | Participantes | Centro de pesquisa no Brasil | Período |
|------|------|------|------|------|------|------|
| [NCT00932542](https://clinicaltrials.gov/study/NCT00932542) | Eutectic Mixture for Hemorrhoidectomy Postoperative | Phase 2/3 | Unknown | 144 | Clínica Reis Neto | 2010-04 – 2012-11 |
| [NCT03366246](https://clinicaltrials.gov/study/NCT03366246) | Efficacy of a Topical Anesthetic Containing Lidocaine and Prilocaine in Treatment With CO2 Fractional Laser | Phase 3 | Completed | 120 | Clinica Gobbato de Medicina e Dermatologia | 2014-06-07 – 2014-07-25 |
| [NCT03441841](https://clinicaltrials.gov/study/NCT03441841) | Pharmacokinetic Study of Nanoencapsulated Gel of Lidocaine, Prilocaine and Combination of Lidocaine and Prilocaine | Phase 1 | Completed | 48 | Galeno Desenvolvimento de Pesquisas Clinicas Ltda. - ME | 2016-02-28 – 2016-05-06 |
| [NCT01073371](https://clinicaltrials.gov/study/NCT01073371) | Anesthetic Efficacy of Liposomal Prilocaine in Maxillary Infiltration Anesthesia | Phase 1 | Completed | 32 | Piracicaba Dental School | 2008-07 – 2009-11 |

Fonte: ClinicalTrials.gov (filtro AREA[LocationCountry]Brazil AND AREA[StudyType]INTERVENTIONAL); 4 registros encontrados, 4 exibidos, em ordem de fase e número de participantes. Consultado em 2026-12-25.

<!-- review:end br-lt-20261225-prilocaine-1 -->

## Informações de Comercialização no Brasil

O medicamento é comercializado no Brasil: há registros válidos e cancelados (números atualizados no resumo rápido).

<!-- review:begin br-lic-20261124b-prilocaine-1 -->

> **Correção de verificação (2026-11-24)**: Texto original: “os 5 registros existentes (5 de 5) estão válidos” Corrigido conforme os dados abertos de medicamentos da ANVISA: o número ou a situação dos registros informado não correspondia aos dados; o texto não traz mais números fixos, e os números atualizados estão no resumo rápido e na tabela de registros desta página. Fonte: [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv).

<!-- review:end br-lic-20261124b-prilocaine-1 -->

<!-- licenses:begin -->

| Registro | Produto | Empresa detentora | Situação |
|------|------|------|------|
| 100850244 | BARITEKAL HIPERBÁRICA | LABORATORIOS B. BRAUN S/A | Ativo |
| 101770028 | PRILONEST | DFL INDÚSTRIA E COMÉRCIO S/A | Ativo |
| 102980033 | MEDICAÍNA | CRISTÁLIA PRODUTOS QUÍMICOS FARMACÊUTICOS LTDA. | Ativo |
| 102980330 | CITOCAINA | CRISTÁLIA PRODUTOS QUÍMICOS FARMACÊUTICOS LTDA. | Ativo |
| 137640156 | EMLA | ASPEN PHARMA INDÚSTRIA FARMACÊUTICA LTDA | Ativo |
| 100430602 | PRILOCAINA + FELIPRESSINA | EUROFARMA LABORATORIOS S.A. | Cancelado |
| 102350911 | LIDOCAÍNA + PRILOCAÍNA | EMS S/A | Cancelado |
| 105830609 | LIDOCAÍNA + PRILOCAÍNA | GERMED FARMACEUTICA LTDA | Cancelado |
| 109930004 | PRILOSTESINA 3% | DLA PHARMACEUTICAL LTDA | Cancelado |
| 109930013 | CITANEST 3% COM OCTAPRESSIN | DLA PHARMACEUTICAL LTDA | Cancelado |
| 116180087 | EMLA | ASTRAZENECA DO BRASIL LTDA | Cancelado |
| 135690496 | LIDOCAÍNA + PRILOCAÍNA | EMS SIGMA PHARMA LTDA | Cancelado |
| 149010001 | CITANEST 3% COM OCTAPRESSIN | DENTSPLY IND.COM. LTDA | Cancelado |
| 167730044 | LIDOCAÍNA + PRILOCAÍNA | LEGRAND PHARMA INDÚSTRIA FARMACÊUTICA LTDA | Cancelado |

<!-- licenses:end -->

<!-- review:begin br-lic-20261124b-prilocaine-2 -->

> **Correção de verificação (2026-11-24)**: Texto original: “Os 5 registros brasileiros (5 de 5) estão válidos.” Corrigido: a premissa sobre o número ou a situação dos registros não correspondia aos dados abertos de medicamentos da ANVISA; o restante do texto não foi alterado, e os números atualizados estão no resumo rápido. Fonte: [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv).

<!-- review:end br-lic-20261124b-prilocaine-2 -->

<!-- review:begin br-lf-20261225-prilocaine-1 -->

## Resumo dos fatos dos registros no Brasil

Esta tabela é gerada pelo programa a partir dos dados abertos de medicamentos da ANVISA usados neste relatório. Os dados de Prilocaine têm 14 registros: 5 vigente(s) e 9 cancelado(s). Os números da tabela contam apenas os registros vigentes, e o texto da coluna de itens é transcrito da ANVISA, sem tradução.

| Categoria | Item (como consta na ANVISA) | Registros vigentes |
|------|------|------|
| Classe terapêutica | ANESTESICOS LOCAIS | 4 |
| Classe terapêutica | ANESTESICOS | 1 |
| Categoria regulatória | Similar | 3 |
| Categoria regulatória | Novo | 2 |
| Composição | Associação | 4 |
| Composição | Monofármaco | 1 |
| Empresa detentora | 44734671000151 - CRISTÁLIA PRODUTOS QUÍMICOS FARMACÊUTICOS LTDA. | 2 |
| Empresa detentora | 31673254000102 - LABORATORIOS B. BRAUN S/A | 1 |
| Empresa detentora | 33112665000146 - DFL INDÚSTRIA E COMÉRCIO S/A | 1 |
| Empresa detentora | 02433631000120 - ASPEN PHARMA INDÚSTRIA FARMACÊUTICA LTDA | 1 |

Fonte: dados abertos de medicamentos da ANVISA, conforme os dados usados neste relatório; contagem sobre 5 registros vigentes. O programa recalcula esta tabela sempre que os dados de registro mudam. Consultado em 2026-12-25.

<!-- review:end br-lf-20261225-prilocaine-1 -->

## Considerações de Segurança

- **Contraindicações segundo o grafo de conhecimento do modelo** (relações fármaco-doença, não texto de bula): doenças hipertensivas, epilepsia, doença renal, doença hepática, doença da vesícula biliar, diabetes mellitus e cetoacidose diabética, doença arterial coronariana e infarto do miocárdio, hemoglobinopatias, parada cardíaca súbita, doenças do sistema de condução cardíaco e bloqueio atrioventricular, insuficiência respiratória, glaucoma de ângulo fechado, miastenia gravis e doenças da junção neuromuscular, deficiência de butirilcolinesterase, doenças cardiovasculares, hipertireoidismo e doença de Graves.
- **Interações medicamentosas** (22 registradas; principais):
  - **Gravidade maior**: metoclopramida, sulfassalazina, nitrito de amila, rasburicase, ácido nitroso, óxido nítrico (risco aditivo de metemoglobinemia em vários casos), cloroquina, primaquina, quinina, tafenoquina, lidocaína (sistêmica e tópica), benzocaína tópica, dapsona (sistêmica e tópica), cinchocaína tópica, nitrato de prata tópico, sulfadiazina de prata tópica.
  - **Gravidade moderada**: morfina lipossomal.
  - **Gravidade menor**: hialuronidase.
- **Riscos adicionais descritos na literatura**: metemoglobinemia e toxicidade do sistema nervoso central (convulsões) com absorção sistêmica, especialmente em crianças e em pele com barreira comprometida; alergia de contato à prilocaína.

Os dados de advertências e contraindicações da bula da ANVISA não estavam disponíveis; consulte a bula para informações completas de segurança.

## Conclusão e Próximos Passos

**Decisão: Hold**

**Justificativa:**
- A indicação com maior pontuação (conjuntivite papilar) tem apenas previsão computacional, sem estudos, e com baixa plausibilidade biológica. Para neuralgia, a evidência é limitada a estudos pequenos e antigos com a combinação lidocaína/prilocaína, que não permitem atribuir o efeito à prilocaína e representam uma extensão da indicação anestésica, não um reposicionamento verdadeiro.

**Para prosseguir, é necessário:**
- Obter e analisar a bula da ANVISA (advertências e contraindicações), lacuna que impede a triagem de segurança.
- Obter dados detalhados do mecanismo de ação.
- Se houver interesse em neuralgia, tratá-la como pergunta de pesquisa: revisão sistemática e ensaio controlado moderno que isole o efeito da prilocaína (ou justifique a combinação), com plano de monitoramento de metemoglobinemia.
- Verificar a viabilidade regulatória, e definir via de administração e forma farmacêutica adequadas.
- Para conjuntivite papilar e demais indicações sem evidência, não priorizar investimento sem nova justificativa mecanística.

<!-- review:begin br-lic-20261106-prilocaine-1 -->

> **Correção de verificação (2026-11-06)**: Texto original: “Verificar a viabilidade regulatória, dado que não há registro válido de prilocaína no Brasil, e definir via de administração e forma farmacêutica adequadas.” Removido: a afirmação de que os registros estariam cancelados, vencidos ou inválidos não correspondia aos dados de registro (dados abertos de medicamentos da ANVISA, em 2026-11-06). Os números atualizados de registros estão no resumo rápido e nas informações de comercialização. Fonte: [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv).

<!-- review:end br-lic-20261106-prilocaine-1 -->

<!-- review:begin log -->

## Registro de verificação

Abaixo está o registro de verificação desta página: afirmações conferidas com os dados oficiais de registro (dados abertos de medicamentos da ANVISA). As correções se limitam a fatos básicos; as previsões do modelo, os níveis de evidência e as conclusões não foram reescritos. A frase que dizia não haver dados sobre o mecanismo de ação foi substituída por um trecho da bula oficial ou da base de dados citada (com tradução não oficial).

| Data da verificação | Item | Ação | Fonte |
|------|------|------|------|
| 2026-11-06 | Removido: “dado que não há registro válido de prilocaína no Brasil” | Corrigido (revisado em 2026-11-24; versão anterior guardada no registro) | [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-11-19 | Frase “não há dados sobre o mecanismo de ação” substituída por trecho da bula dos EUA | Frase sobre a falta de dados do mecanismo de ação substituída por um trecho com fonte | [DailyMed: Citanest Plain (prilocaine hydrochloride) prescribing information, Dentsply Pharmaceutical Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=db23a56f-1e41-4843-9220-1b2e3059db41) |
| 2026-11-24 | “os 5 registros existentes (5 de 5) estão válidos” → “há registros válidos e cancelados (números atualizados no resumo rápido)” | Corrigido | [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-11-24 | Removido: “Os 5 registros brasileiros (5 de 5) estão válidos.” | Corrigido | [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-12-25 | Resumo dos fatos dos registros da ANVISA no Brasil (contagem sobre 5 registros vigentes) | Seção com fontes acrescentada | [ANVISA — dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-12-25 | Ensaios registrados no Brasil: 4 (selecionados no ClinicalTrials.gov pelo país do centro de pesquisa) | Seção com fontes acrescentada | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Aviso de isenção de responsabilidade

Este conteúdo é apenas para fins de pesquisa e não constitui aconselhamento médico.
É necessária validação clínica antes de qualquer aplicação clínica.

---


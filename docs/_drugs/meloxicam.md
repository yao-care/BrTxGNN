---
layout: default
title: Meloxicam
parent: Apenas Predição do Modelo (L5)
nav_order: 440
evidence_level: L5
indication_count: 8
last_modified_at: 2026-11-24
monitor_inn: "MELOXICAM"
predicted_indications: ["acromesomelic dysplasia, Hunter-Thompson type", "brachyolmia-amelogenesis imperfecta syndrome", "myosclerosis", "brachyolmia", "pseudoachondroplasia", "rheumatoid nodulosis", "WHIM syndrome", "colobomatous microphthalmia-rhizomelic dysplasia syndrome"]
description: "Meloxicam: nova indicação prevista, Displasia acromesomélica tipo Hunter-Thompson (acromesomelic dysplasia, Hunter-Thompson type) (nível de evidência L5). Indicação original: Não consta nos dados loc…"
---

# Meloxicam
{: .fs-9 }

Nível de evidência: **L5** | Indicações previstas: **8** 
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

## Meloxicam: Displasia acromesomélica tipo Hunter-Thompson (acromesomelic dysplasia, Hunter-Thompson type)
{: .text-alpha }

## Resumo em Uma Frase

Meloxicam é um anti-inflamatório não esteroidal (AINE) com preferência pela COX-2, originalmente usado em condições articulares como artrite reumatoide, osteoartrite e artrite idiopática juvenil.
O modelo TxGNN prevê que pode ser eficaz para **displasia acromesomélica tipo Hunter-Thompson (acromesomelic dysplasia, Hunter-Thompson type)**,
mas atualmente há **0 ensaios clínicos** e **0 publicações** apoiando esta direção; trata-se apenas de uma previsão do modelo.

## Visão Geral Rápida

| Item | Conteúdo |
|------|------|
| Indicação Original | Não consta nos dados locais |
| Nova Indicação Prevista | Displasia acromesomélica tipo Hunter-Thompson (acromesomelic dysplasia, Hunter-Thompson type) |
| Pontuação de Previsão TxGNN | 0.9992 |
| Nível de Evidência | L5 |
| Situação no Mercado Brasileiro | Comercializado (registros ativos: 28 de 77) |
| Número de Registros | 77 (ativos: 28) |
| Decisão Recomendada | Hold |

## Por que Esta Previsão é Razoável?

Segundo a seção “Mechanism of Action” da bula aprovada pela FDA dos EUA (Prescribing Information) para Meloxicam (tradução não oficial): “O meloxicam tem propriedades analgésicas, anti-inflamatórias e antipiréticas. O mecanismo de ação do Zybic™, assim como o de outros AINEs, não é completamente compreendido, mas envolve a inibição da ciclo-oxigenase (COX-1 e COX-2).” Texto original em inglês: "Meloxicam has analgesic, anti-inflammatory, and antipyretic properties. The mechanism of action of Zybic™, like that of other NSAIDs, is not completely understood but involves inhibition of cyclooxygenase (COX-1 and COX-2)." ([DailyMed: Zybic (meloxicam) prescribing information, Redmont Pharmaceuticals, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=a1c2d65f-ebb1-48bf-8fa1-c216f7d570ec), versão de 2026-09-25; acessado em 2026-11-19). Segundo informações conhecidas, o meloxicam é um AINE com preferência pela COX-2, que reduz a produção de prostaglandinas e, assim, alivia inflamação e dor articular. Sua eficácia em doenças articulares inflamatórias é conhecida.

A displasia acromesomélica tipo Hunter-Thompson é uma displasia esquelética rara, causada por mutações de perda de função em CDMP1/GDF5, que comprometem a formação da cartilagem (condrogênese). Não há mecanismo plausível pelo qual o meloxicam corrija esse defeito do fator de crescimento. No máximo, poderia oferecer alívio sintomático inespecífico da dor.

A pontuação alta (0,9992) provavelmente reflete a proximidade na rede do conhecimento com fenótipos esqueléticos e articulares, e não um vínculo terapêutico real. Esta previsão deve ser tratada com cautela.

## Outras Previsões do Modelo

Entre as 10 principais previsões, quase todas carecem de ensaios clínicos e literatura:

| Posição | Indicação prevista | Pontuação | Nível | Comentário |
|------|------|------|------|------|
| 2 | Síndrome braquiolmia-amelogênese imperfeita | 0,9992 | L5 | Sem mecanismo COX-2 conhecido |
| 3 | Miosclerose | 0,9990 | L5 | Possível alívio da dor, sem evidência de modificação da doença |
| 4 | Braquiolmia | 0,9989 | L5 | Sem fator inflamatório a ser alvo |
| 5 | Pseudoacondroplasia | 0,9981 | L5 | AINEs são usados para dor articular, mas sem evidência específica |
| 7 | Nodulose reumatoide | 0,9951 | L5 | Plausibilidade indireta via artrite reumatoide |
| 9 | Síndrome WHIM | 0,9938 | L5 | Sem relação com a via CXCR4 |
| 10 | Síndrome de microftalmia colobomatosa-displasia rizomélica | 0,9936 | L5 | Sem mecanismo plausível |

A previsão mais próxima de uma hipótese coerente é a AIJ poliarticular FR-positiva (posição 8), por estar dentro da família da indicação já conhecida.

## Evidências de Ensaios Clínicos

Atualmente não há ensaios clínicos relacionados registrados.

## Evidências da Literatura

Atualmente não há literatura relacionada para a indicação principal.

Para a previsão de posição 8 (AIJ poliarticular FR-positiva), há uma publicação indireta:

| PMID | Ano | Tipo | Periódico | Principais Achados |
|------|-----|------|------|---------|
| [25057265](https://pubmed.ncbi.nlm.nih.gov/25057265/) | 2014 | Coorte/estudo de segurança (classe AINE) | Pediatric Rheumatology Online Journal | Registro de fase 4 que avaliou a segurança de longo prazo e dados de desenvolvimento em pacientes com AIJ tratados com celecoxibe ou AINEs não seletivos |

<!-- review:begin br-lt-20261225-meloxicam-1 -->

## Ensaios clínicos registrados no Brasil

Esta tabela lista os ensaios clínicos intervencionais registrados no ClinicalTrials.gov que indicam Meloxicam como intervenção estudada e que têm pelo menos um centro de pesquisa no Brasil. Ela não é a mesma coisa que a seção “Evidências de Ensaios Clínicos” desta página: aquela seção trata dos ensaios das indicações previstas pelo modelo, sem filtro de país, enquanto esta tabela responde se o medicamento tem ensaios registrados no Brasil. Os títulos dos ensaios e os nomes dos centros são transcritos do registro e não foram traduzidos. O registro de um ensaio não é evidência de que o medicamento funcione para aquela indicação e não altera o nível de evidência nem a recomendação desta página.

| Número de registro | Título do ensaio | Fase | Situação | Participantes | Centro de pesquisa no Brasil | Período |
|------|------|------|------|------|------|------|
| [NCT00042068](https://clinicaltrials.gov/study/NCT00042068) | A Multi-Center Trial to Compare Three Doses of Meloxicam and Placebo in Patients With Rheumatoid Arthritis | Phase 3 | Completed | 1000 | Av Anhanguera 6479 · Rua Ramiro Barcelos 2350 · Boehringer Ingelheim Investigational Site e mais 1 | 2002-06 – 2003-07 |
| [NCT01147289](https://clinicaltrials.gov/study/NCT01147289) | Efficacy and Safety of Injectable Association of Dexamethasone, Dipyrone and Hydrocobalamin in Lumbar Sciatic Pain | Phase 3 | Completed | 280 | CEDOES · Sociedade Beneficente São Camilo · Instituto De Pesquisa Clínica De Campinas IPECC e mais 3 | 2011-02 – 2012-04 |
| [NCT00034853](https://clinicaltrials.gov/study/NCT00034853) | Meloxicam [Mobic] in Juvenile Rheumatoid Arthritis (JRA) | Phase 3 | Completed | 180 | 107.235.61 · 107.235.62 · 107.235.60 | 2000-12 |
| [NCT01587508](https://clinicaltrials.gov/study/NCT01587508) | Study Comparing A New Drug Containing The Combination Meloxicam And Cyclobenzaprine In The Treatment Of Acute Lumbago | Phase 3 | Withdrawn | 0 | CIP Pesquisas Médicas Ltda · Clínica de Ortopedia e Fraturas de Goiânia · Santa Casa de Misericórdia de Belo Horizonte e mais 8 | 2013-05 – 2013-05 |

Fonte: ClinicalTrials.gov (filtro AREA[LocationCountry]Brazil AND AREA[StudyType]INTERVENTIONAL); 4 registros encontrados, 4 exibidos, em ordem de fase e número de participantes. Consultado em 2026-12-25.

<!-- review:end br-lt-20261225-meloxicam-1 -->

## Informações de Comercialização no Brasil

<!-- licenses:begin -->

| Registro | Produto | Empresa detentora | Situação |
|------|------|------|------|
| 100430037 | MELOXICAM | EUROFARMA LABORATORIOS S.A. | Ativo |
| 100430039 | MELOXICAM | EUROFARMA LABORATORIOS S.A. | Ativo |
| 100431151 | MELOCOX | EUROFARMA LABORATORIOS S.A. | Ativo |
| 100431152 | MELOCOX | EUROFARMA LABORATORIOS S.A. | Ativo |
| 100431462 | MELOCOX ODT | EUROFARMA LABORATORIOS S.A. | Ativo |
| 102350527 | MELOXICAM | EMS S/A | Ativo |
| 102980289 | BIOFLAC | CRISTÁLIA PRODUTOS QUÍMICOS FARMACÊUTICOS LTDA. | Ativo |
| 103700257 | MEVAMOX | LABORATÓRIO TEUTO BRASILEIRO S/A | Ativo |
| 103700530 | MELOXICAM | LABORATÓRIO TEUTO BRASILEIRO S/A | Ativo |
| 103900180 | INICOX DP | FARMOQUÍMICA S/A | Ativo |
| 104400195 | MOVOXICAM | CELLERA FARMACEUTICA S.A. | Ativo |
| 104400213 | MELOXICAM | CELLERA FARMACEUTICA S.A. | Ativo |
| 104810064 | DIADEN | 1FARMA INDUSTRIA FARMACEUTICA LTDA | Ativo |
| 105830818 | MELOXICAM | GERMED FARMACEUTICA LTDA | Ativo |
| 118190434 | MELOXICAM | MULTILAB INDUSTRIA E COMERCIO DE PRODUTOS FARMACEU | Ativo |
| 125680305 | MELOXICAM | PRATI DONADUZZI & CIA LTDA | Ativo |
| 125680377 | HILAM | PRATI DONADUZZI & CIA LTDA | Ativo |
| 141070032 | ARTRITEC | PHARLAB INDÚSTRIA FARMACÊUTICA S.A. | Ativo |
| 141070633 | MELOXICAM | PHARLAB INDÚSTRIA FARMACÊUTICA S.A. | Ativo |
| 143810208 | MELOXICAM | CIMED INDUSTRIA S.A | Ativo |
| 154230233 | MELOXICAM | GEOLAB INDÚSTRIA FARMACÊUTICA S/A | Ativo |
| 155840065 | MELOXICAM | BRAINFARMA INDÚSTRIA QUÍMICA E FARMACÊUTICA S.A | Ativo |
| 155840368 | LOXAM | BRAINFARMA INDÚSTRIA QUÍMICA E FARMACÊUTICA S.A | Ativo |
| 156490001 | MELOXICAM | UNICHEM FARMACÊUTICA DO BRASIL LTDA | Ativo |
| 156510002 | MELOXICAM | ZYDUS NIKKHO FARMACÊUTICA LTDA | Ativo |
| 167730455 | MELOXICAM | LEGRAND PHARMA INDÚSTRIA FARMACÊUTICA LTDA | Ativo |
| 167730522 | MELOXIGRAN | LEGRAND PHARMA INDÚSTRIA FARMACÊUTICA LTDA | Ativo |
| 183260111 | MELOXICAM | SANOFI MEDLEY FARMACÊUTICA LTDA. | Ativo |
| 100330078 | FLEXICAN | LIBBS FARMACÊUTICA LTDA | Cancelado |
| 100430955 | MELOCOX | EUROFARMA LABORATORIOS S.A. | Cancelado |

A tabela mostra até 30 registros (os ativos primeiro), de 77 registros nos dados. A lista completa está na consulta de medicamentos da ANVISA (https://consultas.anvisa.gov.br/#/medicamentos/).

<!-- licenses:end -->

<!-- review:begin br-lf-20261225-meloxicam-1 -->

## Resumo dos fatos dos registros no Brasil

Esta tabela é gerada pelo programa a partir dos dados abertos de medicamentos da ANVISA usados neste relatório. Os dados de Meloxicam têm 77 registros: 28 vigente(s) e 49 cancelado(s). Os números da tabela contam apenas os registros vigentes, e o texto da coluna de itens é transcrito da ANVISA, sem tradução.

| Categoria | Item (como consta na ANVISA) | Registros vigentes |
|------|------|------|
| Classe terapêutica | ANTINFLAMATORIOS | 24 |
| Classe terapêutica | ANTINFLAMATORIOS ANTIREUMATICOS | 3 |
| Classe terapêutica | AGENTES ANTI-INFLAMATÓRIOS | 1 |
| Categoria regulatória | Genérico | 16 |
| Categoria regulatória | Similar | 10 |
| Categoria regulatória | Novo | 2 |
| Composição | Monofármaco | 28 |
| Empresa detentora | 61190096000192 - EUROFARMA LABORATORIOS S.A. | 5 |
| Empresa detentora | 17159229000176 - LABORATÓRIO TEUTO BRASILEIRO S/A | 2 |
| Empresa detentora | 33173097000274 - CELLERA FARMACEUTICA S.A. | 2 |
| Empresa detentora | 73856593000166 - PRATI DONADUZZI & CIA LTDA | 2 |
| Empresa detentora | 02501297000102 - PHARLAB INDÚSTRIA FARMACÊUTICA S.A. | 2 |
| Empresa detentora | mais 13 itens | 15 |

Fonte: dados abertos de medicamentos da ANVISA, conforme os dados usados neste relatório; contagem sobre 28 registros vigentes. O programa recalcula esta tabela sempre que os dados de registro mudam. Consultado em 2026-12-25.

<!-- review:end br-lf-20261225-meloxicam-1 -->

## Considerações de Segurança

- **Contraindicações (do grafo de conhecimento, não do texto da bula):** hipertensão, doença renal e insuficiência renal, insuficiência cardíaca congestiva, doenças cardiovasculares e cardíacas, infarto do miocárdio, trombose coronariana, acidente vascular cerebral e doenças cerebrovasculares, infarto cerebral, úlcera péptica ativa, gastrite, distúrbios da coagulação, anemia e hemoglobinopatias, diabetes mellitus e cetoacidose diabética, hiperlipidemia (incluindo familiar), abuso/dependência de substâncias e piureter.
- **Interações Medicamentosas:** 100 interações registradas; entre as exibidas, a maioria é de gravidade moderada:
  - Corticosteroides (hidrocortisona, triamcinolona, dexametasona, betametasona, budesonida)
  - Ácido acetilsalicílico
  - Antidiabéticos (metformina, clorpropamida, glimepirida)
  - Mesalazina e balsalazida
  - Aprepitanto
  - Vancomicina e canamicina
  - Citrato e bicarbonato de potássio
  - Laxantes e preparos intestinais (ácido picossulfúrico, polietilenoglicol com eletrólitos, sulfato de sódio)
  - Interação de gravidade leve: linaclotida

## Conclusão e Próximos Passos

**Decisão: Hold**

**Justificativa:**
A previsão é apenas do modelo (L5), sem ensaios clínicos nem literatura. As contraindicações cardiovasculares, renais e gastrointestinais também pesam contra uma nova indicação sem benefício claro.

**Para prosseguir, é necessário:**
- Obter e analisar a bula da ANVISA (advertências e contraindicações), ainda ausente nos dados compilados
- Obter dados do mecanismo de ação (MOA) no DrugBank
- Realizar estudos pré-clínicos ou de mecanismo que justifiquem uma relação entre COX-2/prostaglandinas e a patologia
- Priorizar, se houver interesse, a hipótese mais coerente (AIJ poliarticular FR-positiva), com revisão de estudos específicos do meloxicam
- Avaliar a viabilidade regulatória

<!-- review:begin br-lic-20261106-meloxicam-1 -->

> **Correção de verificação (2026-11-06)**: Texto original: “Avaliar a viabilidade regulatória, já que não há registro vigente no Brasil” Removido: a afirmação de que os registros estariam cancelados, vencidos ou inválidos não correspondia aos dados de registro (dados abertos de medicamentos da ANVISA, em 2026-11-06). Os números atualizados de registros estão no resumo rápido e nas informações de comercialização. Fonte: [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv).

<!-- review:end br-lic-20261106-meloxicam-1 -->

<!-- review:begin log -->

## Registro de verificação

Abaixo está o registro de verificação desta página: afirmações conferidas com os dados oficiais de registro (dados abertos de medicamentos da ANVISA). As correções se limitam a fatos básicos; as previsões do modelo, os níveis de evidência e as conclusões não foram reescritos. A frase que dizia não haver dados sobre o mecanismo de ação foi substituída por um trecho da bula oficial ou da base de dados citada (com tradução não oficial).

| Data da verificação | Item | Ação | Fonte |
|------|------|------|------|
| 2026-11-06 | Removido: “já que não há registro vigente no Brasil” | Corrigido (revisado em 2026-11-24; versão anterior guardada no registro) | [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-11-19 | Frase “não há dados sobre o mecanismo de ação” substituída por trecho da bula dos EUA | Frase sobre a falta de dados do mecanismo de ação substituída por um trecho com fonte | [DailyMed: Zybic (meloxicam) prescribing information, Redmont Pharmaceuticals, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=a1c2d65f-ebb1-48bf-8fa1-c216f7d570ec) |
| 2026-12-25 | Resumo dos fatos dos registros da ANVISA no Brasil (contagem sobre 28 registros vigentes) | Seção com fontes acrescentada | [ANVISA — dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-12-25 | Ensaios registrados no Brasil: 4 (selecionados no ClinicalTrials.gov pelo país do centro de pesquisa) | Seção com fontes acrescentada | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Aviso de isenção de responsabilidade

Este conteúdo é apenas para fins de pesquisa e não constitui aconselhamento médico.
É necessária validação clínica antes de qualquer aplicação clínica.

---


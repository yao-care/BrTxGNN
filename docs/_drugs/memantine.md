---
layout: default
title: Memantine
parent: Apenas Predição do Modelo (L5)
nav_order: 442
drugbank_id: DB01043
evidence_level: L5
indication_count: 4
last_modified_at: 2026-11-24
monitor_inn: "Memantine"
predicted_indications: ["pulmonary hypertension", "migraine disorder", "kyphoscoliotic heart disease", "migraine with brainstem aura"]
description: "Memantine: nova indicação prevista, Hipertensão pulmonar (pulmonary hypertension) (nível de evidência L5). Indicação original: OUTROS PRODUTOS QUE ATUAM SOBRE O SISTEMA NERVOSO"
---

# Memantine
{: .fs-9 }

Nível de evidência: **L5** | Indicações previstas: **4** 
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

## Memantine: Hipertensão pulmonar (pulmonary hypertension)
{: .text-alpha }

## Resumo em Uma Frase

Memantina (cloridrato de memantina) foi registrada na ANVISA na categoria genérica de "outros produtos que atuam sobre o sistema nervoso". É um antagonista do receptor NMDA, conhecido no uso clínico para doenças neurológicas.
O modelo TxGNN prevê que pode ser eficaz para **hipertensão pulmonar (pulmonary hypertension)**, mas essa previsão tem apenas **2 publicações** sem relação direta com o fármaco e **nenhum ensaio clínico**.
A direção melhor sustentada pelos dados é a **enxaqueca (migraine disorder)**, com **1 ensaio clínico de Fase 3 concluído** e **18 publicações**. Por isso, o título do relatório destaca a enxaqueca.

> **Nota sobre a escolha da indicação:** a primeira previsão do TxGNN (hipertensão pulmonar) tem evidência de nível L5. A segunda previsão (enxaqueca) tem a evidência mais robusta entre as 10 previsões. Este relatório apresenta as duas, com foco na enxaqueca.

## Visão Geral Rápida

| Item | Conteúdo |
|------|------|
| Indicação Original | OUTROS PRODUTOS QUE ATUAM SOBRE O SISTEMA NERVOSO; OUTROS MEDICAMENTOS QUE ATUAM SOBRE O SISTEMA NERVOSO |
| Nova Indicação Prevista (1ª do ranking) | Hipertensão pulmonar (pulmonary hypertension) |
| Nova Indicação com Maior Evidência (2ª do ranking) | Pulmonary hypertension |
| Pontuação de Previsão TxGNN | 0.9954 |
| Nível de Evidência | Hipertensão pulmonar: L5; enxaqueca: L1 |
| Situação no Mercado Brasileiro | Comercializado (registros ativos: 41 de 58) |
| Número de Registros | 58 (ativos: 41) |
| Decisão Recomendada | Hipertensão pulmonar: Hold; enxaqueca: Proceed with Guardrails |

## Por que Esta Previsão é Razoável?

Segundo a seção “Mechanism of Action” da bula aprovada pela FDA dos EUA (Prescribing Information) para Memantine (tradução não oficial): “Foi levantada a hipótese de que a ativação persistente dos receptores N-metil-D-aspartato (NMDA) do sistema nervoso central pelo aminoácido excitatório glutamato contribua para a sintomatologia da doença de Alzheimer. Postula-se que a memantina exerça seu efeito terapêutico por meio de sua ação como antagonista não competitivo (de canal aberto) dos receptores NMDA, de afinidade baixa a moderada, que se liga preferencialmente aos canais catiônicos operados pelos receptores NMDA.” Texto original em inglês: "Persistent activation of central nervous system N-methyl-D-aspartate (NMDA) receptors by the excitatory amino acid glutamate has been hypothesized to contribute to the symptomatology of Alzheimer’s disease. Memantine is postulated to exert its therapeutic effect through its action as a low to moderate affinity uncompetitive (open-channel) NMDA receptor antagonist which binds preferentially to the NMDA receptor-operated cation channels." ([DailyMed: memantine hydrochloride prescribing information, REMEDYREPACK INC.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=0e6977ef-6a0a-4bd9-b500-6ceb15abbd5e), versão de 2026-11-11; acessado em 2026-11-19). Segundo informações conhecidas, a memantina é um antagonista não competitivo do receptor NMDA de glutamato, e seu uso neurológico foi estabelecido. Mecanisticamente, pode ser aplicável a condições em que o glutamato tem papel importante.

**Enxaqueca:** a depressão cortical alastrante e a sensibilização central mediadas por glutamato estão implicadas na enxaqueca. Ao bloquear o receptor NMDA, a memantina pode reduzir esses processos. Revisões sobre antagonistas de NMDA como agentes antienxaqueca, uma metanálise de ensaios randomizados e uma revisão sistemática sobre prevenção de cefaleias primárias apoiam essa lógica. Porém, um comentário na revista *Headache* resume a situação como "grande promessa, pouca evidência".

**Hipertensão pulmonar:** a expressão de receptores NMDA na vasculatura pulmonar foi proposta como contribuinte para o remodelamento vascular, o que torna o antagonismo de NMDA teoricamente plausível. Contudo, os dois artigos recuperados não tratam de memantina nessa doença: um aborda a regulação da sensibilidade à insulina e do metabolismo lipídico pelo receptor NMDA, e o outro é um estudo farmacocinético de um composto distinto (MN-08, derivado nitrato da memantina). A pontuação alta do modelo não tem respaldo em evidência clínica ou pré-clínica direta.

## Evidências de Ensaios Clínicos

**Enxaqueca (migraine disorder):**

| Número do Ensaio | Fase | Status | Participantes | Principais Achados |
|---------|------|------|------|---------|
| [NCT04698525](https://clinicaltrials.gov/study/NCT04698525) | Phase 3 | Concluído | 33 | Memantina vs. valproato de sódio na profilaxia da enxaqueca episódica (2019-2020). Avaliação direta da indicação, mas a amostra pequena limita o poder estatístico. |

Para hipertensão pulmonar, atualmente não há ensaios clínicos relacionados registrados.

## Evidências da Literatura

**Enxaqueca (principais publicações, de um total de 18):**

| PMID | Ano | Tipo | Periódico | Principais Achados |
|------|-----|------|------|---------|
| [33961371](https://pubmed.ncbi.nlm.nih.gov/33961371/) | 2021 | Metanálise de RCTs | Clin Neuropharmacol | Avalia memantina vs. placebo em enxaqueca; a eficácia é considerada controversa |
| [35467554](https://pubmed.ncbi.nlm.nih.gov/35467554/) | 2022 | Metanálise de RCTs | Clin Neuropharmacol | Efetividade e segurança da memantina vs. placebo em cefaleia |
| [34352118](https://pubmed.ncbi.nlm.nih.gov/34352118/) | 2021 | Revisão sistemática | Headache | Eficácia e segurança da memantina na profilaxia da enxaqueca episódica |
| [25159002](https://pubmed.ncbi.nlm.nih.gov/25159002/) | 2014 | Revisão sistemática | Ann Pharmacother | Dados de eficácia e segurança da memantina na prevenção de cefaleias primárias |
| [40978493](https://pubmed.ncbi.nlm.nih.gov/40978493/) | 2025 | Metanálise em rede | Front Pharmacol | Comparação de eficácia e segurança de preventivos orais da enxaqueca em adultos |
| [36869904](https://pubmed.ncbi.nlm.nih.gov/36869904/) | 2023 | Revisão | Naunyn-Schmiedebergs Arch Pharmacol | Memantina e cetamina como possíveis agentes antienxaqueca |
| [34510445](https://pubmed.ncbi.nlm.nih.gov/34510445/) | 2021 | Comentário/Revisão | Headache | "Grande promessa, pouca evidência" para memantina na enxaqueca |
| [17901918](https://pubmed.ncbi.nlm.nih.gov/17901918/) | 2007 | Estudo retrospectivo | J Headache Pain | Série de 60 casos com memantina como preventivo de enxaqueca |
| [39467289](https://pubmed.ncbi.nlm.nih.gov/39467289/) | 2024 | Diretriz clínica | Ann Intern Med | Diretriz VA/DoD 2023 para tratamento e prevenção de enxaqueca e cefaleia tensional |
| [29508147](https://pubmed.ncbi.nlm.nih.gov/29508147/) | 2018 | Revisão | Neurotherapeutics | Glutamato e seus receptores como alvos terapêuticos na enxaqueca |

**Hipertensão pulmonar (2 publicações, ambas indiretas):**

| PMID | Ano | Tipo | Periódico | Principais Achados |
|------|-----|------|------|---------|
| [33500723](https://pubmed.ncbi.nlm.nih.gov/33500723/) | 2021 | Pré-clínico/mecanístico | Theranostics | O eixo glutamato/NMDAR regula a sensibilidade à insulina e o metabolismo lipídico; menciona o papel do eixo em hipertensão arterial pulmonar |
| [41739394](https://pubmed.ncbi.nlm.nih.gov/41739394/) | 2026 | Fase 1 (PK/segurança) | Clin Drug Investig | Estudo do MN-08, derivado nitrato da memantina, em voluntários saudáveis chineses; composto distinto |

**Outras previsões de destaque (resumo):**
- **Enxaqueca com aura do tronco encefálico (L3):** sem ensaios específicos; há um RCT em enxaqueca sem aura (PMID 26638119) e revisões, com evidência extrapolada.
- **Enxaqueca com ou sem aura, suscetibilidade (L2):** entrada de suscetibilidade genética; a evidência clínica é melhor atribuída à indicação "enxaqueca".
- **Cardiopatia cifoescoliótica (L5):** sem ensaios nem literatura.

<!-- review:begin br-lt-20261225-memantine-1 -->

## Ensaios clínicos registrados no Brasil

Esta tabela lista os ensaios clínicos intervencionais registrados no ClinicalTrials.gov que indicam Memantine como intervenção estudada e que têm pelo menos um centro de pesquisa no Brasil. Ela não é a mesma coisa que a seção “Evidências de Ensaios Clínicos” desta página: aquela seção trata dos ensaios das indicações previstas pelo modelo, sem filtro de país, enquanto esta tabela responde se o medicamento tem ensaios registrados no Brasil. Os títulos dos ensaios e os nomes dos centros são transcritos do registro e não foram traduzidos. O registro de um ensaio não é evidência de que o medicamento funcione para aquela indicação e não altera o nível de evidência nem a recomendação desta página.

| Número de registro | Título do ensaio | Fase | Situação | Participantes | Centro de pesquisa no Brasil | Período |
|------|------|------|------|------|------|------|
| [NCT00757978](https://clinicaltrials.gov/study/NCT00757978) | Memantine as Adjunctive Therapy for Schizophrenia Negative Symptoms | Phase 4 | Completed | 22 | Hospital de Clinicas de Porto Alegre | 2006-01 – 2008-03 |
| [NCT02304302](https://clinicaltrials.gov/study/NCT02304302) | Down Syndrome Memantine Follow-up Study | Phase 2 | Completed | 160 | Sociedade Beneficente Israelita Brasileira Albert Einstein | 2014-10 – 2020-07-22 |
| [NCT02630888](https://clinicaltrials.gov/study/NCT02630888) | Efficacy of Memantine add-on in the Treatment of Bipolar Disorder (Type I) Nonresponders or Partial Responders Patients | Phase 2 | Unknown | 44 | Institute of Psychiatry, University of Sao Paulo | 2014-08 – 2020-09 |

Fonte: ClinicalTrials.gov (filtro AREA[LocationCountry]Brazil AND AREA[StudyType]INTERVENTIONAL); 3 registros encontrados, 3 exibidos, em ordem de fase e número de participantes. Consultado em 2026-12-25.

<!-- review:end br-lt-20261225-memantine-1 -->

## Informações de Comercialização no Brasil

O medicamento é comercializado. Principais registros:

<!-- review:begin br-lic-20261106-memantine-1 -->

> **Correção de verificação (2026-11-06)**: Texto original: “Há 20 registros **válidos**; o medicamento é comercializado.” Removido: o número ou a situação dos registros informado não correspondia aos dados de registro (dados abertos de medicamentos da ANVISA, em 2026-11-06). Os números atualizados de registros estão no resumo rápido e nas informações de comercialização. Fonte: [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv).

<!-- review:end br-lic-20261106-memantine-1 -->

<!-- review:begin br-lic-20261112-memantine-1 -->

> **Correção de verificação (2026-11-24)**: Texto original: “Principais registros (5 de 20):” Removido: a frase descrevia quantos registros a tabela antiga mostrava; a tabela de registros desta seção agora é gerada por programa a partir dos dados abertos de medicamentos da ANVISA (os ativos primeiro), e os números atualizados estão no resumo rápido. Fonte: [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv).

<!-- review:end br-lic-20261112-memantine-1 -->

<!-- licenses:begin -->

| Registro | Produto | Empresa detentora | Situação |
|------|------|------|------|
| 100330159 | ZIDER | LIBBS FARMACÊUTICA LTDA | Ativo |
| 100330216 | ZIDER | LIBBS FARMACÊUTICA LTDA | Ativo |
| 100431040 | HEIMER | EUROFARMA LABORATORIOS S.A. | Ativo |
| 100431134 | CLORIDRATO DE MEMANTINA | EUROFARMA LABORATORIOS S.A. | Ativo |
| 100470579 | CLORIDRATO DE MEMANTINA | SANDOZ DO BRASIL INDÚSTRIA FARMACÊUTICA LTDA | Ativo |
| 100681175 | CLORIDRATO DE MEMANTINA | NOVARTIS BIOCIENCIAS S.A | Ativo |
| 101180592 | ALOIS | APSEN FARMACEUTICA S/A | Ativo |
| 101180614 | CLORIDRATO DE MEMANTINA | APSEN FARMACEUTICA S/A | Ativo |
| 101180615 | ALOIS | APSEN FARMACEUTICA S/A | Ativo |
| 101180627 | CLORIDRATO DE DONEPEZILA + CLORIDRATO DE MEMANTINA | APSEN FARMACEUTICA S/A | Ativo |
| 101180628 | ALOIS DUO | APSEN FARMACEUTICA S/A | Ativo |
| 101180645 | ALOIS DUO PACK | APSEN FARMACEUTICA S/A | Ativo |
| 102351324 | MORIALE ODT | EMS S/A | Ativo |
| 102351380 | MORIALE DUO | EMS S/A | Ativo |
| 102351385 | CLORIDRATO DE DONEPEZILA + CLORIDRATO DE MEMANTINA | EMS S/A | Ativo |
| 102351403 | CLORIDRATO DE MEMANTINA | EMS S/A | Ativo |
| 102980577 | LÁBREA DUO | CRISTÁLIA PRODUTOS QUÍMICOS FARMACÊUTICOS LTDA. | Ativo |
| 103700595 | CLORIDRATO DE MEMANTINA | LABORATÓRIO TEUTO BRASILEIRO S/A | Ativo |
| 103700597 | MEMORALL | LABORATÓRIO TEUTO BRASILEIRO S/A | Ativo |
| 104750050 | EBIX | LUNDBECK BRASIL LTDA | Ativo |
| 105250086 | MEALZ | TORRENT DO BRASIL LTDA | Ativo |
| 105250104 | CLORIDRATO DE MEMANTINA | TORRENT DO BRASIL LTDA | Ativo |
| 105250127 | EPÉZ DUO | TORRENT DO BRASIL LTDA | Ativo |
| 105730046 | COMFECT DUO | ACHÉ LABORATÓRIOS FARMACÊUTICOS S.A | Ativo |
| 105730467 | DONILA DUO | ACHÉ LABORATÓRIOS FARMACÊUTICOS S.A | Ativo |
| 105730502 | VIE | ACHÉ LABORATÓRIOS FARMACÊUTICOS S.A | Ativo |
| 105730570 | CLORIDRATO DE MEMANTINA | ACHÉ LABORATÓRIOS FARMACÊUTICOS S.A | Ativo |
| 105730736 | CLORIDRATO DE DONEPEZILA + CLORIDRATO DE MEMANTINA | ACHÉ LABORATÓRIOS FARMACÊUTICOS S.A | Ativo |
| 105831018 | CLORIDRATO DE MEMANTINA | GERMED FARMACEUTICA LTDA | Ativo |
| 109740286 | KAMPPI | BIOLAB SANUS FARMACÊUTICA LTDA | Ativo |

A tabela mostra até 30 registros (os ativos primeiro), de 58 registros nos dados. A lista completa está na consulta de medicamentos da ANVISA (https://consultas.anvisa.gov.br/#/medicamentos/).

<!-- licenses:end -->

<!-- review:begin br-lf-20261225-memantine-1 -->

## Resumo dos fatos dos registros no Brasil

Esta tabela é gerada pelo programa a partir dos dados abertos de medicamentos da ANVISA usados neste relatório. Os dados de Memantine têm 58 registros: 41 vigente(s) e 17 cancelado(s). Os números da tabela contam apenas os registros vigentes, e o texto da coluna de itens é transcrito da ANVISA, sem tradução.

| Categoria | Item (como consta na ANVISA) | Registros vigentes |
|------|------|------|
| Classe terapêutica | OUTROS PRODUTOS QUE ATUAM SOBRE O SISTEMA NERVOSO | 38 |
| Classe terapêutica | OUTROS MEDICAMENTOS QUE ATUAM SOBRE O SISTEMA NERVOSO | 2 |
| Categoria regulatória | Genérico | 21 |
| Categoria regulatória | Similar | 14 |
| Categoria regulatória | Novo | 6 |
| Composição | Monofármaco | 29 |
| Composição | Associação | 12 |
| Empresa detentora | 62462015000129 - APSEN FARMACEUTICA S/A | 6 |
| Empresa detentora | 60659463002992 - ACHÉ LABORATÓRIOS FARMACÊUTICOS S.A | 5 |
| Empresa detentora | 57507378000365 - EMS S/A | 4 |
| Empresa detentora | 33078528000132 - TORRENT DO BRASIL LTDA | 3 |
| Empresa detentora | 61230314000175 - LIBBS FARMACÊUTICA LTDA | 2 |
| Empresa detentora | mais 14 itens | 21 |

Fonte: dados abertos de medicamentos da ANVISA, conforme os dados usados neste relatório; contagem sobre 41 registros vigentes. O programa recalcula esta tabela sempre que os dados de registro mudam. Consultado em 2026-12-25.

<!-- review:end br-lf-20261225-memantine-1 -->

## Considerações de Segurança

- **Contraindicações segundo o grafo de conhecimento (TxGNN/PrimeKG, não é texto de bula):** doença hepática, doença da vesícula biliar e comprometimento da função renal.
- **Interações medicamentosas:** foram identificadas 100 interações no total; entre as 20 listadas, as de gravidade **moderada** envolvem anticolinérgicos/antiespasmódicos: hioscina (hiosciamina), atropina, glicopirrônio, clidínio, diciclomina, metescopolamina, propantelina, escopolamina, tróspio e mepenzolato. Interações **leves** incluem ranitidina, metformina, cimetidina e citrato de potássio. Há ainda interações de gravidade não classificada com glimepirida, doxiciclina, lansoprazol, loperamida, famotidina e ácido acetilsalicílico.
- Para advertências e contraindicações da bula, consulte a bula; esses dados ainda não foram obtidos.

## Conclusão e Próximos Passos

**Decisão:**
- **Hipertensão pulmonar (1ª previsão): Hold**
- **Enxaqueca (2ª previsão): Proceed with Guardrails**

**Justificativa:**
- Hipertensão pulmonar: a pontuação do modelo é alta (0,9954), mas não há ensaios nem literatura direta; o único elo é teórico (NMDA na vasculatura pulmonar).
- Enxaqueca: há um ensaio de Fase 3 concluído e várias metanálises e revisões sistemáticas. Porém, o ensaio é pequeno (33 participantes), a eficácia segue descrita como controversa e há poucos ensaios robustos.

<!-- review:begin br-lic-20261106-memantine-2 -->

> **Correção de verificação (2026-11-06)**: Texto original: “Porém, o ensaio é pequeno (33 participantes), a eficácia segue descrita como controversa e há poucos ensaios robustos. Além disso, não há registro válido no Brasil, e os dados de segurança da bula estão ausentes.” Removido: a afirmação de que os registros estariam cancelados, vencidos ou inválidos não correspondia aos dados de registro (dados abertos de medicamentos da ANVISA, em 2026-11-06). Os números atualizados de registros estão no resumo rápido e nas informações de comercialização. Fonte: [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv).

<!-- review:end br-lic-20261106-memantine-2 -->

**Para prosseguir, é necessário:**
- Obter e analisar a bula na ANVISA (advertências e contraindicações), etapa bloqueante para a triagem de segurança.
- Complementar os dados de mecanismo de ação (consulta ao DrugBank).
- Para enxaqueca: examinar os resultados completos do NCT04698525 e as metanálises (PMID 33961371 e 35467554) e planejar ensaio de maior porte, com plano de monitoramento de segurança (função renal e hepática, interações com anticolinérgicos).
- Para hipertensão pulmonar: gerar evidência pré-clínica direta com memantina antes de qualquer avanço.

<!-- review:begin br-lic-20261106-memantine-3 -->

> **Correção de verificação (2026-11-06)**: Texto original: “Complementar os dados de mecanismo de ação (consulta ao DrugBank). / Avaliar a situação regulatória: o medicamento é comercializado e há 20 registros válidos, de modo que seria preciso verificar a via de acesso para a nova indicação.” Removido: o número ou a situação dos registros informado não correspondia aos dados de registro (dados abertos de medicamentos da ANVISA, em 2026-11-06). Os números atualizados de registros estão no resumo rápido e nas informações de comercialização. Fonte: [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv).

<!-- review:end br-lic-20261106-memantine-3 -->

<!-- review:begin log -->

## Registro de verificação

Abaixo está o registro de verificação desta página: afirmações conferidas com os dados oficiais de registro (dados abertos de medicamentos da ANVISA). As correções se limitam a fatos básicos; as previsões do modelo, os níveis de evidência e as conclusões não foram reescritos. A frase que dizia não haver dados sobre o mecanismo de ação foi substituída por um trecho da bula oficial ou da base de dados citada (com tradução não oficial).

| Data da verificação | Item | Ação | Fonte |
|------|------|------|------|
| 2026-11-06 | Removido: “Há 20 registros **válidos**; o” | Corrigido (revisado em 2026-11-24; versão anterior guardada no registro) | [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-11-06 | Removido: “Além disso, não há registro válido no Brasil, e os dados de segurança da bula estão ausentes” | Corrigido (revisado em 2026-11-24; versão anterior guardada no registro) | [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-11-06 | Removido: “Avaliar a situação regulatória: o medicamento é comercializado e há 20 registros válidos, de modo que seria preciso verificar a via de acess” | Corrigido (revisado em 2026-11-24; versão anterior guardada no registro) | [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-11-24 | “Principais registros (5 de 20):” → “Principais registros:” | Corrigido (revisado em 2026-11-24; versão anterior guardada no registro) | [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-11-19 | Frase “não há dados sobre o mecanismo de ação” substituída por trecho da bula dos EUA | Frase sobre a falta de dados do mecanismo de ação substituída por um trecho com fonte | [DailyMed: memantine hydrochloride prescribing information, REMEDYREPACK INC.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=0e6977ef-6a0a-4bd9-b500-6ceb15abbd5e) |
| 2026-12-25 | Resumo dos fatos dos registros da ANVISA no Brasil (contagem sobre 41 registros vigentes) | Seção com fontes acrescentada | [ANVISA — dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-12-25 | Ensaios registrados no Brasil: 3 (selecionados no ClinicalTrials.gov pelo país do centro de pesquisa) | Seção com fontes acrescentada | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Aviso de isenção de responsabilidade

Este conteúdo é apenas para fins de pesquisa e não constitui aconselhamento médico.
É necessária validação clínica antes de qualquer aplicação clínica.

---


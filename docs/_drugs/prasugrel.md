---
layout: default
title: Prasugrel
parent: Apenas Predição do Modelo (L5)
nav_order: 543
drugbank_id: DB06209
evidence_level: L5
indication_count: 9
last_modified_at: 2026-11-24
monitor_inn: "Prasugrel"
predicted_indications: ["pulmonary hypertension", "migraine disorder", "migraine with brainstem aura", "kyphoscoliotic heart disease", "rheumatoid arthritis", "homozygous familial hypercholesterolemia", "hypoalphalipoproteinemia", "brachydactyly-syndactyly syndrome", "leprosy"]
description: "Prasugrel: nova indicação prevista, Hipertensão Pulmonar (pulmonary hypertension) (nível de evidência L5). No Brasil, registros na ANVISA: 2 (ativos: 1)"
---

# Prasugrel
{: .fs-9 }

Nível de evidência: **L5** | Indicações previstas: **9** 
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

## Prasugrel: Hipertensão Pulmonar (pulmonary hypertension)
{: .text-alpha }

## Resumo em Uma Frase

Prasugrel é um antiagregante plaquetário (antagonista do receptor P2Y12), originalmente usado no tratamento da síndrome coronariana aguda.
O modelo TxGNN prevê que pode ser eficaz para **Hipertensão Pulmonar (Pulmonary Hypertension)**, mas atualmente há **0 ensaios clínicos** e **2 publicações** (que não tratam diretamente dessa doença) associados a esta previsão. A indicação com maior respaldo na literatura entre as previstas é a **enxaqueca**, discutida adiante.

## Visão Geral Rápida

| Item | Conteúdo |
|------|------|
| Indicação Original | Não consta nos dados locais |
| Nova Indicação Prevista | Hipertensão Pulmonar (pulmonary hypertension) |
| Pontuação de Previsão TxGNN | 0.9988 |
| Nível de Evidência | L5 |
| Situação no Mercado Brasileiro | Comercializado (registros ativos: 1 de 2) |
| Número de Registros | 2 (ativos: 1) |
| Decisão Recomendada | Hold |

## Por que Esta Previsão é Razoável?

Segundo a seção “Mechanism of Action” da bula aprovada pela FDA dos EUA (Prescribing Information) para Prasugrel (tradução não oficial): “O prasugrel é um inibidor da ativação e da agregação plaquetárias por meio da ligação irreversível de seu metabólito ativo à classe P2Y 12 de receptores de ADP nas plaquetas.” Texto original em inglês: "Prasugrel is an inhibitor of platelet activation and aggregation through the irreversible binding of its active metabolite to the P2Y 12 class of ADP receptors on platelets." ([DailyMed: Effient (prasugrel hydrochloride) prescribing information, Cosette Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=69ea2d58-5353-4222-b61f-cab976fa7e5e), versão de 2022-09-07; acessado em 2026-11-19). Segundo informações conhecidas, o prasugrel é um antagonista do receptor P2Y12 que inibe a agregação plaquetária, e sua eficácia na síndrome coronariana aguda é estabelecida.

Na hipertensão pulmonar, a ativação plaquetária e a trombose *in situ* contribuem para o remodelamento vascular pulmonar. Existe, portanto, um elo plausível, porém não comprovado, entre a ação antiplaquetária e a nova indicação.

A pontuação elevada do TxGNN é apenas uma previsão computacional. Os dois artigos recuperados tratam da adesão ao clopidogrel na síndrome coronariana aguda e do efeito de terapias prévias sobre a mortalidade por COVID-19; nenhum aborda a hipertensão pulmonar.

### Outras indicações previstas de interesse

- **Enxaqueca (rank 2, pontuação 0,9988, nível L3):** é a previsão com mais respaldo. A hipótese é que microêmbolos paradoxais ou mediadores derivados de plaquetas, em pessoas com forame oval patente (FOP), desencadeiem crises, e que inibidores de P2Y12 reduzam esses gatilhos. Há uma revisão retrospectiva de tienopiridinas em pacientes com enxaqueca e FOP e um piloto aberto com ticagrelor (mesma classe, não prasugrel). Os ensaios listados avaliam fechamento de FOP, não o prasugrel.
- Para o segundo, há ainda um estudo pré-clínico de 2026 em camundongos (epilepsia induzida por pentilenotetrazol), que não modela enxaqueca.
- **Cardiopatia cifoescoliótica, artrite reumatoide, hipercolesterolemia familiar homozigótica, hipoalfalipoproteinemia, síndrome braquidactilia-sindactilia e hanseníase:** sem ensaios ou literatura, e sem mecanismo plausível ou com mecanismo muito frágil. São previsões puramente computacionais (L5).

## Evidências de Ensaios Clínicos

Atualmente não há ensaios clínicos relacionados registrados para hipertensão pulmonar.

Para a enxaqueca (indicação alternativa), os registros encontrados foram:

| Número do Ensaio | Fase | Status | Participantes | Principais Achados |
|---------|------|------|------|---------|
| [NCT07629635](https://clinicaltrials.gov/study/NCT07629635) | Phase 3 | Recrutando | 32 | Terapia dirigida ao FOP para cessação de enxaqueca; o texto cita o prasugrel como medicamento antiplaquetário que reduziu crises em alguns pacientes. Não é evidência direta do fármaco; é preciso verificar se há braço antiplaquetário |
| [NCT04100135](https://clinicaltrials.gov/study/NCT04100135) | Não se aplica | Encerrado | 7 | Estudo de dispositivo (oclusor septal GORE® CARDIOFORM) para alívio da enxaqueca; não avalia prasugrel e traz evidência mínima |

## Evidências da Literatura

Para hipertensão pulmonar (artigos recuperados, sem relação direta com a doença):

| PMID | Ano | Tipo | Periódico | Principais Achados |
|------|-----|------|------|---------|
| [21241206](https://pubmed.ncbi.nlm.nih.gov/21241206/) | 2011 | Coorte | Current Medical Research and Opinion | Fatores associados ao uso e à adesão ao clopidogrel em pacientes com síndrome coronariana aguda submetidos a ICP |
| [34713782](https://pubmed.ncbi.nlm.nih.gov/34713782/) | 2021 | Coorte | Kardiologiia | Influência da terapia prévia para comorbidades sobre o risco de morte por COVID-19 (registro ACTIV) |

Para enxaqueca (indicação alternativa):

| PMID | Ano | Tipo | Periódico | Principais Achados |
|------|-----|------|------|---------|
| [30478066](https://pubmed.ncbi.nlm.nih.gov/30478066/) | 2018 | Coorte retrospectiva | Neurology | Revisão da experiência clínica com tienopiridinas (uso off-label) em pacientes com enxaqueca e FOP |
| [30478067](https://pubmed.ncbi.nlm.nih.gov/30478067/) | 2018 | Piloto aberto | Neurology | Ticagrelor em enxaqueca refratária com FOP; motivado pela redução dos sintomas com clopidogrel e prasugrel em alguns pacientes |
| [42722054](https://pubmed.ncbi.nlm.nih.gov/42722054/) | 2026 | Pré-clínico (camundongo) | European Journal of Pharmacology | Prasugrel com efeito neuroprotetor no modelo de epilepsia por pentilenotetrazol; não modela enxaqueca |

<!-- review:begin br-lt-20261225-prasugrel-1 -->

## Ensaios clínicos registrados no Brasil

Esta tabela lista os ensaios clínicos intervencionais registrados no ClinicalTrials.gov que indicam Prasugrel como intervenção estudada e que têm pelo menos um centro de pesquisa no Brasil. Ela não é a mesma coisa que a seção “Evidências de Ensaios Clínicos” desta página: aquela seção trata dos ensaios das indicações previstas pelo modelo, sem filtro de país, enquanto esta tabela responde se o medicamento tem ensaios registrados no Brasil. Os títulos dos ensaios e os nomes dos centros são transcritos do registro e não foram traduzidos. O registro de um ensaio não é evidência de que o medicamento funcione para aquela indicação e não altera o nível de evidência nem a recomendação desta página.

| Número de registro | Título do ensaio | Fase | Situação | Participantes | Centro de pesquisa no Brasil | Período |
|------|------|------|------|------|------|------|
| [NCT05247385](https://clinicaltrials.gov/study/NCT05247385) | Platelet Aggregation and Adenosine Levels Among Patients Taking Ticagrelor or Prasugrel | Phase 4 | Completed | 87 | Heart Institute (InCor) / University of São Paulo | 2017-03-20 – 2021-12-20 |
| [NCT02215993](https://clinicaltrials.gov/study/NCT02215993) | Sampling P2Y12 Receptor Inhibition With Prasugrel and Ticagrelor in Patients Submitted to Thrombolysis | Phase 4 | Completed | 50 | Federal University of São Paulo | 2013-07 – 2014-10 |
| [NCT05767723](https://clinicaltrials.gov/study/NCT05767723) | Platelet Sub-study of the Neomindset Trial | Phase 4 | Active Not Recruiting | 48 | Hospital Israelita Albert Einstein | 2023-02-06 – 2025-06-30 |
| [NCT00699998](https://clinicaltrials.gov/study/NCT00699998) | A Comparison of Prasugrel and Clopidogrel in Acute Coronary Syndrome Subjects | Phase 3 | Completed | 9326 | For additional information regarding investigative sites for this trial, contact 1-877-CTLILLY (1-877-285-4559, 1-317-615-4559) Mon - Fri from 9 AM to 5 PM Eastern Time (UTC/GMT - 5 hours, EST), or speak with your personal physician. | 2008-06 – 2012-04 |
| [NCT01830543](https://clinicaltrials.gov/study/NCT01830543) | A Study Exploring Two Strategies of Rivaroxaban (JNJ39039039; BAY-59-7939) and One of Oral Vitamin K Antagonist in Patients With Atrial Fibrillation W… | Phase 3 | Completed | 2124 | Belo Horizonte · Blumenau · Brasília e mais 11 | 2013-05-10 – 2016-07-28 |
| [NCT01794000](https://clinicaltrials.gov/study/NCT01794000) | A Study of Prasugrel in Pediatric Participants With Sickle Cell Disease (SCD) | Phase 3 | Terminated | 341 | For additional information regarding investigative sites for this trial, contact 1-877-CTLILLY (1-877-285-4559, 1-317-615-4559) Mon - Fri from 9 AM to 5 PM Eastern Time (UTC/GMT - 5 hours, EST), or speak with your personal physician. | 2013-04 – 2015-12 |
| [NCT03469856](https://clinicaltrials.gov/study/NCT03469856) | Acetyl Salicylic Elimination Trial: The ASET Pilot Study | N/A | Unknown | 200 | Heart Institute - InCor | 2018-02-22 – 2019-08-15 |

Fonte: ClinicalTrials.gov (filtro AREA[LocationCountry]Brazil AND AREA[StudyType]INTERVENTIONAL); 7 registros encontrados, 7 exibidos, em ordem de fase e número de participantes. Consultado em 2026-12-25.

<!-- review:end br-lt-20261225-prasugrel-1 -->

## Informações de Comercialização no Brasil

<!-- licenses:begin -->

| Registro | Produto | Empresa detentora | Situação |
|------|------|------|------|
| 104540178 | EFFIENT | DAIICHI SANKYO BRASIL FARMACÊUTICA LTDA | Ativo |
| 112600183 | EFFIENT | ELI LILLY DO BRASIL LTDA | Cancelado |

<!-- licenses:end -->

<!-- review:begin br-lf-20261225-prasugrel-1 -->

## Resumo dos fatos dos registros no Brasil

Esta tabela é gerada pelo programa a partir dos dados abertos de medicamentos da ANVISA usados neste relatório. Os dados de Prasugrel têm 2 registros: 1 vigente(s) e 1 cancelado(s). Os números da tabela contam apenas os registros vigentes, e o texto da coluna de itens é transcrito da ANVISA, sem tradução.

| Categoria | Item (como consta na ANVISA) | Registros vigentes |
|------|------|------|
| Classe terapêutica | ANTIAGREGANTE PLAQUETARIO | 1 |
| Categoria regulatória | Novo | 1 |
| Composição | Monofármaco | 1 |
| Empresa detentora | 60874187000184 - DAIICHI SANKYO BRASIL FARMACÊUTICA LTDA | 1 |

Fonte: dados abertos de medicamentos da ANVISA, conforme os dados usados neste relatório; contagem sobre 1 registro vigente. O programa recalcula esta tabela sempre que os dados de registro mudam. Consultado em 2026-12-25.

<!-- review:end br-lf-20261225-prasugrel-1 -->

## Considerações de Segurança

- **Contraindicações segundo o grafo de conhecimento (não é texto de bula):** insuficiência hepática, distúrbios hipotensivos, doenças da coagulação, AVC e doenças cerebrovasculares, suscetibilidade a AVC isquêmico, infarto cerebral, lesões/traumatismos, púrpura trombocitopênica, hemorragia intracraniana, ataque isquêmico transitório e insuficiência vertebrobasilar.
- **Interações medicamentosas** (100 registradas; principais exemplos):
  - **Maior gravidade:** deferasirox e ibritumomabe tiuxetana.
  - **Moderada:** ácido acetilsalicílico, morfina, ópio, fenfluramina, dexfenfluramina e sibutramina.
  - **Leve:** inibidores de bomba de prótons (omeprazol, esomeprazol, pantoprazol, lansoprazol, dexlansoprazol, rabeprazol), antagonistas H2 (famotidina, ranitidina, cimetidina, nizatidina) e bupropiona.

Consulte a bula para advertências e contraindicações oficiais; o risco hemorrágico inerente a um antiplaquetário potente deve ser considerado em qualquer nova indicação.

## Conclusão e Próximos Passos

**Decisão: Hold**

**Justificativa:**
- Para hipertensão pulmonar, a previsão é apenas computacional (L5), sem ensaios e com literatura não relacionada. A bula da ANVISA não foi obtida. A enxaqueca associada ao FOP é a direção mais promissora (L3), mas o apoio vem de estudos de classe, retrospectivos e pequenos, e pode ser tratada como pergunta de pesquisa.

<!-- review:begin br-lic-20261106-prasugrel-1 -->

> **Correção de verificação (2026-11-06)**: Texto original: “O prasugrel não tem registro no Brasil, e a bula da ANVISA não foi obtida.” Removido: a afirmação de que os registros estariam cancelados, vencidos ou inválidos não correspondia aos dados de registro (dados abertos de medicamentos da ANVISA, em 2026-11-06). Os números atualizados de registros estão no resumo rápido e nas informações de comercialização. Fonte: [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv).

<!-- review:end br-lic-20261106-prasugrel-1 -->

**Para prosseguir, é necessário:**
- Obter e analisar a bula da ANVISA (advertências e contraindicações) e confirmar a situação regulatória do prasugrel no Brasil.
- Complementar os dados de mecanismo de ação (por exemplo, via DrugBank).
- Para hipertensão pulmonar: estudos pré-clínicos ou observacionais que sustentem o elo entre antagonismo de P2Y12 e remodelamento vascular pulmonar.
- Para enxaqueca: verificar se o NCT07629635 inclui braço antiplaquetário e extrair dados específicos do prasugrel na revisão retrospectiva (PMID 30478066).
- Avaliação do equilíbrio entre risco hemorrágico e benefício em populações sem doença coronariana.

<!-- review:begin log -->

## Registro de verificação

Abaixo está o registro de verificação desta página: afirmações conferidas com os dados oficiais de registro (dados abertos de medicamentos da ANVISA). As correções se limitam a fatos básicos; as previsões do modelo, os níveis de evidência e as conclusões não foram reescritos. A frase que dizia não haver dados sobre o mecanismo de ação foi substituída por um trecho da bula oficial ou da base de dados citada (com tradução não oficial).

| Data da verificação | Item | Ação | Fonte |
|------|------|------|------|
| 2026-11-06 | Removido: “O prasugrel não tem registro no Brasil, e a” | Corrigido (revisado em 2026-11-24; versão anterior guardada no registro) | [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-11-19 | Frase “não há dados sobre o mecanismo de ação” substituída por trecho da bula dos EUA | Frase sobre a falta de dados do mecanismo de ação substituída por um trecho com fonte | [DailyMed: Effient (prasugrel hydrochloride) prescribing information, Cosette Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=69ea2d58-5353-4222-b61f-cab976fa7e5e) |
| 2026-12-25 | Resumo dos fatos dos registros da ANVISA no Brasil (contagem sobre 1 registro vigente) | Seção com fontes acrescentada | [ANVISA — dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-12-25 | Ensaios registrados no Brasil: 7 (selecionados no ClinicalTrials.gov pelo país do centro de pesquisa) | Seção com fontes acrescentada | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Aviso de isenção de responsabilidade

Este conteúdo é apenas para fins de pesquisa e não constitui aconselhamento médico.
É necessária validação clínica antes de qualquer aplicação clínica.

---


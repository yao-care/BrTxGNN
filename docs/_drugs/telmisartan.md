---
layout: default
title: Telmisartan
parent: Apenas Predição do Modelo (L5)
nav_order: 609
evidence_level: L5
indication_count: 9
last_modified_at: 2026-12-21
monitor_inn: "Telmisartan"
predicted_indications: ["Prinzmetal angina", "brain stem infarction", "ABri amyloidosis", "cerebral artery occlusion", "pulmonary hypertension with unclear multifactorial mechanism", "pulmonary hypertension owing to lung disease and/or hypoxia", "malignant hypertensive renal disease", "intracerebral hemorrhage", "Braddock syndrome"]
description: "Telmisartan: nova indicação prevista, Prinzmetal angina (nível de evidência L5). No Brasil, registros na ANVISA: 49 (ativos: 23)"
---

# Telmisartan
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

## Telmisartan: Prinzmetal angina
{: .text-alpha }

## Resumo em Uma Frase

Telmisartana é um bloqueador do receptor de angiotensina II tipo 1 (BRA), originalmente usado no tratamento da hipertensão arterial e na prevenção de acidente vascular cerebral (AVC).
O modelo TxGNN prevê que pode ser eficaz para **Oclusão de Artéria Cerebral (Cerebral Artery Occlusion)**, a indicação prevista com maior volume de evidências entre as candidatas de maior pontuação. Atualmente há **3 ensaios clínicos** (de baixo valor informativo) e **20 publicações** (quase todas pré-clínicas) apoiando esta direção.

> Observação: a indicação de maior pontuação do modelo é a angina de Prinzmetal (0,9998), mas sem nenhuma evidência real. Este relatório foca em oclusão de artéria cerebral, que tem a maior base de evidências entre as candidatas. A hemorragia intracerebral, com evidência de nível L2, é discutida na conclusão.

## Visão Geral Rápida

| Item | Conteúdo |
|------|------|
| Indicação Original | Não consta nos dados locais |
| Nova Indicação Prevista | Prinzmetal angina |
| Pontuação de Previsão TxGNN | 0.9998 |
| Nível de Evidência | L5 (atribuído de forma conservadora; apoio majoritariamente pré-clínico e indireto) |
| Situação no Mercado Brasileiro | Comercializado (registros ativos: 23 de 49) |
| Número de Registros | 49 (ativos: 23) |
| Decisão Recomendada | Hold |

## Por que Esta Previsão é Razoável?

Segundo a seção “Mechanism of Action” da bula aprovada pela FDA dos EUA (Prescribing Information) para Telmisartan (tradução não oficial): “A angiotensina II é formada a partir da angiotensina I em uma reação catalisada pela enzima conversora de angiotensina (ECA, cininase II). A angiotensina II é o principal agente pressor do sistema renina-angiotensina, com efeitos que incluem vasoconstrição, estimulação da síntese e liberação de aldosterona, estimulação cardíaca e reabsorção renal de sódio. […] Telmisartana bloqueia os efeitos vasoconstritores e secretores de aldosterona da angiotensina II ao bloquear seletivamente a ligação da angiotensina II ao receptor AT 1 em muitos tecidos, como o músculo liso vascular e a glândula adrenal.” Texto original em inglês: "Angiotensin II is formed from angiotensin I in a reaction catalyzed by angiotensin-converting enzyme (ACE, kininase II). Angiotensin II is the principal pressor agent of the reninangiotensin system, with effects that include vasoconstriction, stimulation of synthesis and release of aldosterone, cardiac stimulation, and renal reabsorption of sodium. […] Telmisartan blocks the vasoconstrictor and aldosterone-secreting effects of angiotensin II by selectively blocking the binding of angiotensin II to the AT 1 receptor in many tissues, such as vascular smooth muscle and the adrenal gland." ([DailyMed: telmisartan prescribing information, PD-Rx Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=56a72ddf-c2a2-45ce-91b1-1fcfbff52c10), versão de 2026-11-02; acessado em 2026-11-19). Segundo informações conhecidas, a telmisartana bloqueia o receptor AT1 da angiotensina II e tem atividade agonista parcial sobre o PPARγ, o que lhe rendeu o apelido de "metabosartan". Sua eficácia na hipertensão arterial é estabelecida.

A hipertensão e o AVC compartilham a mesma fisiopatologia vascular, e a oclusão de artéria cerebral é uma causa direta de infarto cerebral. A pontuação vem do modelo TxGNN (deep learning) e pode refletir semelhanças que o modelo aprendeu entre doenças relacionadas, não evidência biológica.

A literatura pré-clínica indica que a telmisartana reduz o volume de infarto cerebral, o estresse oxidativo e a neuroinflamação em modelos de oclusão da artéria cerebral média em roedores. Os mecanismos descritos incluem inibição de Egr-1 mediada por PPARγ, modulação da via Nrf2/HO-1 e sinergia com nimodipina. Esses achados vêm de animais e ainda não foram confirmados em humanos.

## Evidências de Ensaios Clínicos

| Número do Ensaio | Fase | Status | Participantes | Principais Achados |
|---------|------|------|------|---------|
| [NCT01075698](https://clinicaltrials.gov/study/NCT01075698) | Phase 4 | Concluído | 1228 | Telmisartana vs. terapia habitual na prevenção de doença cardiovascular em hipertensos de alto risco; relevância indireta para o risco cerebrovascular |
| [NCT03783754](https://clinicaltrials.gov/study/NCT03783754) | NA | Encerrado | 4 | Subestudo de RM do TRIDENT (pílula tripla anti-hipertensiva após hemorragia intracerebral); amostra pequena demais para gerar dados úteis |
| [NCT03785067](https://clinicaltrials.gov/study/NCT03785067) | Phase 3 | Encerrado | 1 | Subestudo cognitivo do TRIDENT; apenas 1 participante, sem dados interpretáveis |

## Evidências da Literatura

Todas as publicações abaixo são estudos pré-clínicos em animais, sem ensaios clínicos randomizados específicos para oclusão de artéria cerebral.

| PMID | Ano | Tipo | Periódico | Principais Achados |
|------|-----|------|------|---------|
| [19604102](https://pubmed.ncbi.nlm.nih.gov/19604102/) | 2009 | Pré-clínico (animal) | J Neurotrauma | Telmisartana reduziu o volume de infarto cerebral e os níveis de cPLA2 peri-infarto na oclusão da artéria cerebral média em ratos |
| [24650592](https://pubmed.ncbi.nlm.nih.gov/24650592/) | 2014 | Pré-clínico (animal) | Pharmacol Biochem Behav | Dose não hipotensiva de telmisartana com nimodipina teve efeito neuroprotetor sinérgico, reduzindo citocinas cerebrais |
| [28699721](https://pubmed.ncbi.nlm.nih.gov/28699721/) | 2016 | Pré-clínico (animal) | Indian J Exp Biol | Comparou tratamento pré e pós-isquemia com telmisartana e nimodipina em isquemia cerebral experimental |
| [32992165](https://pubmed.ncbi.nlm.nih.gov/32992165/) | 2020 | Pré-clínico (animal) | J Stroke Cerebrovasc Dis | A ativação de PPARγ pela telmisartana inibiu Egr-1 e reduziu a lesão cerebral em modelo de AVC isquêmico |
| [21901125](https://pubmed.ncbi.nlm.nih.gov/21901125/) | 2011 | Pré-clínico (animal) | PLoS One | Telmisartana, ramipril e a combinação foram comparados na prevenção de AVC e na neuroproteção em modelos de ratos |
| [41341617](https://pubmed.ncbi.nlm.nih.gov/41341617/) | 2025 | Pré-clínico (animal) | Toxicol Rep | Atenuação da neurotoxicidade da isquemia-reperfusão cerebral via Nrf2/HO-1 |
| [25245484](https://pubmed.ncbi.nlm.nih.gov/25245484/) | 2014 | Pré-clínico (animal) | J Stroke Cerebrovasc Dis | Telmisartana reduziu respostas inflamatórias cerebrais em SHR-SR após oclusão transitória da artéria cerebral média |
| [24780412](https://pubmed.ncbi.nlm.nih.gov/24780412/) | 2014 | Pré-clínico (animal) | J Stroke Cerebrovasc Dis | Redução do estresse oxidativo e do acúmulo de α-sinucleína fosforilada em ratos após oclusão transitória |
| [25307428](https://pubmed.ncbi.nlm.nih.gov/25307428/) | 2014 | Pré-clínico (animal) | J Stroke Cerebrovasc Dis | Melhora de moléculas relacionadas à síndrome metabólica a longo prazo (IR, PPAR-γ, AT1R) |
| [20498620](https://pubmed.ncbi.nlm.nih.gov/20498620/) | 2010 | Pré-clínico (animal) | J Hypertens | Dose baixa de telmisartana preveniu dano cerebral isquêmico com ativação de PPARγ em camundongos diabéticos |

<!-- review:begin br-lt-20261225-telmisartan-1 -->

## Ensaios clínicos registrados no Brasil

Esta tabela lista os ensaios clínicos intervencionais registrados no ClinicalTrials.gov que indicam Telmisartan como intervenção estudada e que têm pelo menos um centro de pesquisa no Brasil. Ela não é a mesma coisa que a seção “Evidências de Ensaios Clínicos” desta página: aquela seção trata dos ensaios das indicações previstas pelo modelo, sem filtro de país, enquanto esta tabela responde se o medicamento tem ensaios registrados no Brasil. Os títulos dos ensaios e os nomes dos centros são transcritos do registro e não foram traduzidos. O registro de um ensaio não é evidência de que o medicamento funcione para aquela indicação e não altera o nível de evidência nem a recomendação desta página.

| Número de registro | Título do ensaio | Fase | Situação | Participantes | Centro de pesquisa no Brasil | Período |
|------|------|------|------|------|------|------|
| [NCT00153101](https://clinicaltrials.gov/study/NCT00153101) | Effectiveness and Safety of Ramipril Alone Compared With Telmisartan Alone and in Combination With Ramipril in Patients at High Risk for Cardiovascula… | Phase 4 | Completed | 31546 | 502.373.405 Boehringer Ingelheim Investigational Site · 502.373.412 Boehringer Ingelheim Investigational Site · 502.373.426 Boehringer Ingelheim Investigational Site e mais 23 | 2001-11 |
| [NCT00168857](https://clinicaltrials.gov/study/NCT00168857) | A Prospective, Randomised, Double-blind, Double-dummy, Forced-titration, Multicentre, Parallel Group, One Year Treatment Trial to Compare Telmisartan… | Phase 4 | Completed | 860 | Universidade Federal do Pará · Boehringer Ingelheim Investigational Site · Faculdade de Medicina Universidade Federal de Juiz de Fora | 2003-07-09 |
| [NCT00865020](https://clinicaltrials.gov/study/NCT00865020) | Efficacy and Safety of Aliskiren 300 mg Compared to Telmisartan 80 mg After 1 Week of Treatment Withdrawal | Phase 4 | Completed | 822 | Investigative Site | 2009-03 – 2010-06 |
| [NCT02699645](https://clinicaltrials.gov/study/NCT02699645) | Triple Therapy Prevention of Recurrent Intracerebral Disease EveNts Trial | Phase 3 | Completed | 1671 | Hospital das Clínicas de Botucatu · Instituto Flumignano de Medicina · Hospital Geral de Fortaleza e mais 7 | 2017-09-28 – 2025-08-27 |
| [NCT00281580](https://clinicaltrials.gov/study/NCT00281580) | Telmisartan (Micardis) and Amlodipine (Norvasc) - Factorial Design Study for the Treatment of Hypertension | Phase 3 | Completed | 1461 | 1235.1.115 Universidade Federal do Pará · 1235.1.102 Liga de Hipertensão Arterial · 1235.1.101 Clínica Médica e mais 2 | 2006-04 |

Fonte: ClinicalTrials.gov (filtro AREA[LocationCountry]Brazil AND AREA[StudyType]INTERVENTIONAL); 5 registros encontrados, 5 exibidos, em ordem de fase e número de participantes. Consultado em 2026-12-25.

<!-- review:end br-lt-20261225-telmisartan-1 -->

## Informações de Comercialização no Brasil

<!-- licenses:begin -->

| Registro | Produto | Empresa detentora | Situação |
|------|------|------|------|
| 100431544 | TELMISARTANA + HIDROCLOROTIAZIDA | EUROFARMA LABORATORIOS S.A. | Ativo |
| 102351074 | TELMISARTANA | EMS S/A | Ativo |
| 102351228 | TELMISARTANA+HIDROCLOROTIAZIDA | EMS S/A | Ativo |
| 103670110 | MICARDIS | BOEHRINGER INGELHEIM DO BRASIL QUÍMICA E FARMACÊUT | Ativo |
| 103670134 | MICARDIS HCT | BOEHRINGER INGELHEIM DO BRASIL QUÍMICA E FARMACÊUT | Ativo |
| 103670166 | MICARDIS ANLO | BOEHRINGER INGELHEIM DO BRASIL QUÍMICA E FARMACÊUT | Ativo |
| 103700794 | TELMISARTANA + HIDROCLOROTIAZIDA | LABORATÓRIO TEUTO BRASILEIRO S/A | Ativo |
| 105250099 | TELMISARTANA + HIDROCLOROTIAZIDA | TORRENT DO BRASIL LTDA | Ativo |
| 105250101 | TELD HCT | TORRENT DO BRASIL LTDA | Ativo |
| 105730162 | BRATELM HCT | ACHÉ LABORATÓRIOS FARMACÊUTICOS S.A | Ativo |
| 105830912 | TELMISARTANA+HIDROCLOROTIAZIDA | GERMED FARMACEUTICA LTDA | Ativo |
| 105831029 | TELMISARTANA | GERMED FARMACEUTICA LTDA | Ativo |
| 118190352 | MISACOR HCT | MULTILAB INDUSTRIA E COMERCIO DE PRODUTOS FARMACEU | Ativo |
| 118190456 | TELMISARTANA+HIDROCLOROTIAZIDA | MULTILAB INDUSTRIA E COMERCIO DE PRODUTOS FARMACEU | Ativo |
| 123520224 | TELMISARTANA | RANBAXY FARMACÊUTICA LTDA | Ativo |
| 125680323 | TELMISARTANA | PRATI DONADUZZI & CIA LTDA | Ativo |
| 135170053 | TELMISARTANA | ALTHAIA S.A. INDUSTRIA FARMACEUTICA | Ativo |
| 135690706 | BRAMICAR | EMS SIGMA PHARMA LTDA | Ativo |
| 135690729 | BRAMICAR HCT | EMS SIGMA PHARMA LTDA | Ativo |
| 155370096 | TELMISARTANA + HIDROCLOROTIAZIDA | ACCORD FARMACÊUTICA LTDA | Ativo |
| 155840668 | TELMISARTANA + HIDROCLOROTIAZIDA | BRAINFARMA INDÚSTRIA QUÍMICA E FARMACÊUTICA S.A | Ativo |
| 167730566 | TELMISARTANA+HIDROCLOROTIAZIDA | LEGRAND PHARMA INDÚSTRIA FARMACÊUTICA LTDA | Ativo |
| 167730581 | TELMIGRAN HCT | LEGRAND PHARMA INDÚSTRIA FARMACÊUTICA LTDA | Ativo |
| 100250101 | PRITOR | GLAXO WELLCOME S/A | Cancelado |
| 100250114 | PRITOR HCT | GLAXO WELLCOME S/A | Cancelado |
| 101070180 | PRITOR HCT | GLAXOSMITHKLINE BRASIL LTDA | Cancelado |
| 101070184 | PRITOR | GLAXOSMITHKLINE BRASIL LTDA | Cancelado |
| 102351090 | TELMISART | EMS S/A | Cancelado |
| 102351220 | TELMISART | EMS S/A | Cancelado |
| 104920236 | TELMISARTANA + HIDROCLOROTIAZIDA | BIOLAB FARMA GENERICOS LTDA | Cancelado |

A tabela mostra até 30 registros (os ativos primeiro), de 49 registros nos dados. A lista completa está na consulta de medicamentos da ANVISA (https://consultas.anvisa.gov.br/#/medicamentos/).

<!-- licenses:end -->

<!-- review:begin br-lf-20261225-telmisartan-1 -->

## Resumo dos fatos dos registros no Brasil

Esta tabela é gerada pelo programa a partir dos dados abertos de medicamentos da ANVISA usados neste relatório. Os dados de Telmisartan têm 49 registros: 23 vigente(s) e 26 cancelado(s). Os números da tabela contam apenas os registros vigentes, e o texto da coluna de itens é transcrito da ANVISA, sem tradução.

| Categoria | Item (como consta na ANVISA) | Registros vigentes |
|------|------|------|
| Classe terapêutica | ANTI-HIPERTENSIVOS-ASSOCIACOES MEDICAMENTOSAS | 16 |
| Classe terapêutica | ANTI-HIPERTENSIVOS | 6 |
| Classe terapêutica | ANTIDEPRESSIVOS | 1 |
| Categoria regulatória | Genérico | 14 |
| Categoria regulatória | Similar | 6 |
| Categoria regulatória | Novo | 3 |
| Composição | Associação | 16 |
| Composição | Monofármaco | 7 |
| Empresa detentora | 60831658000177 - BOEHRINGER INGELHEIM DO BRASIL QUÍMICA E FARMACÊUTICA LTDA. | 3 |
| Empresa detentora | 57507378000365 - EMS S/A | 2 |
| Empresa detentora | 33078528000132 - TORRENT DO BRASIL LTDA | 2 |
| Empresa detentora | 45992062000165 - GERMED FARMACEUTICA LTDA | 2 |
| Empresa detentora | 92265552000905 - MULTILAB INDUSTRIA E COMERCIO DE PRODUTOS FARMACEUTICOS LTDA | 2 |
| Empresa detentora | mais 10 itens | 12 |

Fonte: dados abertos de medicamentos da ANVISA, conforme os dados usados neste relatório; contagem sobre 23 registros vigentes. O programa recalcula esta tabela sempre que os dados de registro mudam. Consultado em 2026-12-25.

<!-- review:end br-lf-20261225-telmisartan-1 -->

## Considerações de Segurança

Não há dados de advertências e contraindicações da bula nos dados compilados; consulte a bula para essas informações.

- **Contraindicações e condições de risco (grafo de conhecimento, não texto de bula)**: insuficiência hepática, doença hepática, colestase (incluindo formas intra-hepáticas familiares e recorrente benigna), encefalopatia/coma hepático, doença renal, anúria, obstrução da artéria renal, pancreatite, doença da vesícula biliar, lúpus eritematoso sistêmico, diabetes mellitus e cetoacidose diabética, gota e hiperuricemia, hipocalemia (deficiência de potássio), hipercalcemia, nefrocalcinose, hiperparatireoidismo, distúrbios do metabolismo do fósforo e hipotensão.
- **Interações Medicamentosas** (100 interações registradas; principais):
  - **Maiores (Major)**: citrato de potássio e bicarbonato de potássio, com risco de hipercalemia.
  - **Moderadas**: corticosteroides (hidrocortisona, dexametasona, betametasona, budesonida, triancinolona), ácido acetilsalicílico, morfina, bupropiona, inibidores de SGLT2 (canagliflozina, dapagliflozina, empagliflozina), exenatida, insulinas, dronabinol e preparos de limpeza intestinal (ácido picossulfúrico, sulfato de sódio, polietilenoglicol).

## Conclusão e Próximos Passos

**Decisão: Hold**

**Justificativa:**
- Para oclusão de artéria cerebral, o apoio é quase todo pré-clínico, e os três ensaios clínicos associados são indiretos ou com amostras mínimas (1 a 4 participantes).

**Observação sobre outras indicações previstas:**
- **Hemorragia intracerebral** tem o maior nível de evidência (L2): o ensaio TRIDENT (Phase 3, 1671 participantes, concluído) e uma publicação de 2026 no NEJM testaram uma pílula única com três anti-hipertensivos em baixa dose. Porém, o efeito não pode ser atribuído à telmisartana isolada, e o resultado principal não consta nos dados compilados.
- As demais indicações (angina de Prinzmetal, infarto de tronco encefálico, amiloidose ABri, hipertensão pulmonar, hipertensão maligna renal/renovascular e síndrome de Braddock) têm apenas previsão do modelo (L5) ou apoio indireto (L4), sem ensaios clínicos.

**Para prosseguir, é necessário:**
- Obter e analisar a bula aprovada (advertências e contraindicações) para liberar a triagem de segurança.
- Complementar os dados de mecanismo de ação (MOA), por exemplo, consultando o DrugBank.
- Obter o resultado principal do TRIDENT e avaliar a contribuição específica da telmisartana na combinação.
- Buscar evidência clínica humana direta (ensaios de fase 2/3) em AVC isquêmico/oclusão arterial cerebral.
- Verificar a situação regulatória no Brasil.

<!-- review:begin br-lic-20261106-telmisartan-1 -->

> **Correção de verificação (2026-11-06)**: Texto original: “Verificar a situação regulatória no Brasil, já que não há registro vigente nos dados compilados.” Removido: a afirmação de que os registros estariam cancelados, vencidos ou inválidos não correspondia aos dados de registro (dados abertos de medicamentos da ANVISA, em 2026-11-06). Os números atualizados de registros estão no resumo rápido e nas informações de comercialização. Fonte: [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv).

<!-- review:end br-lic-20261106-telmisartan-1 -->

<!-- review:begin log -->

## Registro de verificação

Abaixo está o registro de verificação desta página: afirmações conferidas com os dados oficiais de registro (dados abertos de medicamentos da ANVISA). As correções se limitam a fatos básicos; as previsões do modelo, os níveis de evidência e as conclusões não foram reescritos. A frase que dizia não haver dados sobre o mecanismo de ação foi substituída por um trecho da bula oficial ou da base de dados citada (com tradução não oficial).

| Data da verificação | Item | Ação | Fonte |
|------|------|------|------|
| 2026-11-06 | Removido: “já que não há registro vigente nos dados compilados” | Corrigido (revisado em 2026-11-24; versão anterior guardada no registro) | [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-11-19 | Frase “não há dados sobre o mecanismo de ação” substituída por trecho da bula dos EUA | Frase sobre a falta de dados do mecanismo de ação substituída por um trecho com fonte | [DailyMed: telmisartan prescribing information, PD-Rx Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=56a72ddf-c2a2-45ce-91b1-1fcfbff52c10) |
| 2026-12-25 | Resumo dos fatos dos registros da ANVISA no Brasil (contagem sobre 23 registros vigentes) | Seção com fontes acrescentada | [ANVISA — dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-12-25 | Ensaios registrados no Brasil: 5 (selecionados no ClinicalTrials.gov pelo país do centro de pesquisa) | Seção com fontes acrescentada | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Aviso de isenção de responsabilidade

Este conteúdo é apenas para fins de pesquisa e não constitui aconselhamento médico.
É necessária validação clínica antes de qualquer aplicação clínica.

---


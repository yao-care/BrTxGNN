---
layout: default
title: Bupivacaine
parent: Apenas Predição do Modelo (L5)
nav_order: 162
drugbank_id: DB00297
evidence_level: L5
indication_count: 4
last_modified_at: 2026-11-24
description: "Bupivacaine: nova indicação prevista, Acrodermatite crônica atrófica (Acrodermatitis chronica atrophicans) (nível de evidência L5). Indicação original: Anestésicos locais"
monitor_inn: "BUPIVACAINE"
predicted_indications: ["acrodermatitis chronica atrophicans", "neonatal dermatomyositis", "secondary interstitial lung disease specific to childhood associated with a connective tissue disease", "amyopathic dermatomyositis"]
---

# Bupivacaine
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

## Bupivacaína: De anestésico local para acrodermatite crônica atrófica
{: .text-alpha }

## Resumo em Uma Frase

Bupivacaína é um anestésico local, originalmente usado em anestesia (classe "Anestésicos Locais" na ANVISA).
O modelo TxGNN prevê que pode ser eficaz para **Acrodermatite Crônica Atrófica (Acrodermatitis chronica atrophicans)**,
mas atualmente há **0 ensaios clínicos** e **0 publicações** apoiando esta direção; trata-se apenas de uma previsão computacional.

## Visão Geral Rápida

| Item | Conteúdo |
|------|------|
| Indicação Original | Anestésicos locais |
| Nova Indicação Prevista | Acrodermatite crônica atrófica (Acrodermatitis chronica atrophicans) |
| Pontuação de Previsão TxGNN | 0,9923 |
| Nível de Evidência | L5 |
| Situação no Mercado Brasileiro | Comercializado (registros ativos: 12 de 23) |
| Número de Registros | 23 (ativos: 12) |
| Decisão Recomendada | Hold |

## Por que Esta Previsão é Razoável?

Segundo a seção “Mechanism of Action” da bula aprovada pela FDA dos EUA (Prescribing Information) para Bupivacaine (tradução não oficial): “Os anestésicos locais bloqueiam a geração e a condução dos impulsos nervosos, presumivelmente por aumentarem o limiar de excitação elétrica no nervo, por retardarem a propagação do impulso nervoso e por reduzirem a velocidade de elevação do potencial de ação. Em geral, a progressão da anestesia está relacionada ao diâmetro, à mielinização e à velocidade de condução das fibras nervosas afetadas.” Texto original em inglês: "Local anesthetics block the generation and the conduction of nerve impulses presumably by increasing the threshold for electrical excitation in the nerve, by slowing the propagation of the nerve impulse, and by reducing the rate of rise of the action potential. In general, the progression of anesthesia is related to the diameter, myelination, and conduction velocity of affected nerve fibers." ([DailyMed: Exparel (bupivacaine) prescribing information, Pacira Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=bb5a9e59-0f51-11df-8a39-0800200c9a66), versão de 2026-11-09; acessado em 2026-11-19). Segundo informações conhecidas, a bupivacaína é um anestésico local que bloqueia canais de sódio, e sua eficácia como anestésico está estabelecida.

A acrodermatite crônica atrófica é uma manifestação cutânea tardia da infecção por *Borrelia*, tratada com antibióticos. A bupivacaína não tem ação antimicrobiana nem modificadora da doença. No máximo, poderia ter papel sintomático na dor neuropática, o que é especulativo e sem suporte nos dados disponíveis.

A pontuação alta (0,9923) vem do modelo TxGNN (deep learning) e pode refletir semelhanças que o modelo aprendeu entre doenças relacionadas, e não evidência biológica nem um vínculo farmacológico verificado. Sem dados de mecanismo, não é possível validar uma ponte mecanística plausível.

**Outras previsões do modelo (todas sem ensaios ou literatura, nível L5, Hold):**

| Posição | Indicação prevista | Pontuação TxGNN | Observação |
|------|------|------|------|
| 2 | Dermatomiosite neonatal | 0,9915 | Bloqueio de canais de sódio não atua na vasculopatia imunomediada; miotoxicidade em altas concentrações locais é preocupação em população miopática, sobretudo neonatos |
| 3 | Doença pulmonar intersticial secundária da infância associada a doença do tecido conjuntivo | 0,9911 | Doença guiada por desregulação imune e fibrose; risco de cardiotoxicidade sistêmica em crianças |
| 4 | Dermatomiosite amiopática | 0,9903 | Sem mecanismo estabelecido sobre a doença cutânea dirigida por interferon; miotoxicidade a considerar |

<!-- review:begin br-lt-20261225-bupivacaine-1 -->

## Ensaios clínicos registrados no Brasil

Esta tabela lista os ensaios clínicos intervencionais registrados no ClinicalTrials.gov que indicam Bupivacaine como intervenção estudada e que têm pelo menos um centro de pesquisa no Brasil. Ela não é a mesma coisa que a seção “Evidências de Ensaios Clínicos” desta página: aquela seção trata dos ensaios das indicações previstas pelo modelo, sem filtro de país, enquanto esta tabela responde se o medicamento tem ensaios registrados no Brasil. Os títulos dos ensaios e os nomes dos centros são transcritos do registro e não foram traduzidos. O registro de um ensaio não é evidência de que o medicamento funcione para aquela indicação e não altera o nível de evidência nem a recomendação desta página.

| Número de registro | Título do ensaio | Fase | Situação | Participantes | Centro de pesquisa no Brasil | Período |
|------|------|------|------|------|------|------|
| [NCT02124005](https://clinicaltrials.gov/study/NCT02124005) | Evaluation of the Minimum Effective Concentration of Bupivacaine (EC50) in Femoral Block for Analgesia by Ultrasound After Knee Surgery | Phase 4 | Completed | 45 | Universidade Federal de São Paulo | 2013-07 – 2015-09 |
| [NCT02953210](https://clinicaltrials.gov/study/NCT02953210) | Laparoscopic Cholecystectomy: General Anesthesia With Opioid Versus General Opioid Free Anesthesia | Phase 4 | Unknown | 40 | Faculdade de Ciências Médicas da Santa Casa de São Paulo | 2016-11 – 2017-03 |
| [NCT03883763](https://clinicaltrials.gov/study/NCT03883763) | Hyperbaric Novabupi® in Spinal Anesthesia in Lower Limbs Vascular Surgery | Phase 3 | Unknown | 120 | CEPEC | 2022-04-01 – 2023-11-30 |
| [NCT01303107](https://clinicaltrials.gov/study/NCT01303107) | Comparative Mixture of Non-racemic and Racemic Enantiomers of Bupivacaine in Cesarean | Phase 3 | Withdrawn | 0 | Irmandade da Santa Casa da Misericórdia de Santos · Irmandade da Santa Casa de Misericóridia de São Paulo | – |
| [NCT01308047](https://clinicaltrials.gov/study/NCT01308047) | Comparing Heavy Levobupivacaine With Enantiomeric Excess of 50% and Heavy Racemic Bupivacaine. | Phase 3 | Withdrawn | 0 | Hospital Sepaco · Irmandade da Santa Casa de Misericórdia de São Paulo | – |
| [NCT01994967](https://clinicaltrials.gov/study/NCT01994967) | Phase III, Evaluate Noninferiority Between Levobupivacaine and Bupivacaine in Spinal Anesthesia. | Phase 3 | Withdrawn | 0 | IMIP - Instituto de Medicina Integral Prof. Fernando Figueira · Hospital Ernesto Dornelles · Hospital de Base de São José do Rio Preto /SP e mais 2 | 2016-11 – 2017-01 |
| [NCT00672347](https://clinicaltrials.gov/study/NCT00672347) | Clonidine and Morphine in Caudal Anesthesia | Phase 1/2 | Completed | 80 | Santa Casa de Belo Horizonte Hospital | 2008-07 – 2009-09 |
| [NCT01244932](https://clinicaltrials.gov/study/NCT01244932) | Minimum Effective Volume of Local Anesthetic Using Ultrasound for Brachial Plexus Block | Phase 2 | Completed | 33 | Luiz Fernando dos Reis Falcao | 2009-09 – 2011-06 |
| [NCT01667315](https://clinicaltrials.gov/study/NCT01667315) | Minimum Effective Volume of 0.375% Bupivacaine in Interscalene Brachial Plexus Block | Phase 2 | Unknown | 33 | Federal University of Sao Paulo | 2012-08 – 2013-09 |
| [NCT01015807](https://clinicaltrials.gov/study/NCT01015807) | Transversus Abdominis Plane (TAP) Block for Cesarean Section | N/A | Completed | 90 | Hospital e Maternidade Santa Joana | 2009-11 – 2012-08 |
| [NCT02666794](https://clinicaltrials.gov/study/NCT02666794) | Plasmatic Catecholamines: Randomized Controlled Trial Comparing Epidural Versus Combined Spinal-epidural | N/A | Completed | 50 | Shirley Andrade Santos | 2017-07-12 – 2020-10-16 |
| [NCT00810563](https://clinicaltrials.gov/study/NCT00810563) | Does Bupivacaine in Laparoscopic Portals Reduce Post Surgery Pain in Tubal Ligation by Electrocoagulation? | N/A | Unknown | 46 | Hospital de Clínicas de Porto Alegre | 2008-08 – 2009-08 |

Fonte: ClinicalTrials.gov (filtro AREA[LocationCountry]Brazil AND AREA[StudyType]INTERVENTIONAL); 20 registros encontrados, 12 exibidos, em ordem de fase e número de participantes. Consultado em 2026-12-25.

<!-- review:end br-lt-20261225-bupivacaine-1 -->

## Informações de Comercialização no Brasil

A indicação aprovada em todos é "Anestésicos locais". Principais registros:

<!-- review:begin br-lic-20261106-bupivacaine-1 -->

> **Correção de verificação (2026-11-06)**: Texto original: “Todos os 12 registros estão válidos (12 de 12). A indicação aprovada em todos é "Anestésicos locais".” Removido: o número ou a situação dos registros informado não correspondia aos dados de registro (dados abertos de medicamentos da ANVISA, em 2026-11-06). Os números atualizados de registros estão no resumo rápido e nas informações de comercialização. Fonte: [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv).

<!-- review:end br-lic-20261106-bupivacaine-1 -->

<!-- licenses:begin -->

| Registro | Produto | Empresa detentora | Situação |
|------|------|------|------|
| 102980053 | NEOCAINA | CRISTÁLIA PRODUTOS QUÍMICOS FARMACÊUTICOS LTDA. | Ativo |
| 102980077 | NEOCAINA PESADA | CRISTÁLIA PRODUTOS QUÍMICOS FARMACÊUTICOS LTDA. | Ativo |
| 102980350 | NEOCAÍNA COM VASOCONSTRITOR | CRISTÁLIA PRODUTOS QUÍMICOS FARMACÊUTICOS LTDA. | Ativo |
| 103870053 | CLORIDRATO DE BUPIVACAÍNA | HYPOFARMA - INSTITUTO DE HYPODERMIA E FARMÁCIA LTD | Ativo |
| 103870055 | CLORIDRATO DE BUPIVACAÍNA HIPERBÁRICA | HYPOFARMA - INSTITUTO DE HYPODERMIA E FARMÁCIA LTD | Ativo |
| 103870087 | HYPOBUP H | HYPOFARMA - INSTITUTO DE HYPODERMIA E FARMÁCIA LTD | Ativo |
| 103870088 | HYPOBUP | HYPOFARMA - INSTITUTO DE HYPODERMIA E FARMÁCIA LTD | Ativo |
| 104970185 | BUPSTESIC | UNIÃO QUÍMICA FARMACÊUTICA NACIONAL S/A | Ativo |
| 104970207 | BUPSTESIC COM VASO | UNIÃO QUÍMICA FARMACÊUTICA NACIONAL S/A | Ativo |
| 104971448 | BUPICAN | UNIÃO QUÍMICA FARMACÊUTICA NACIONAL S/A | Ativo |
| 113430108 | TRADINOL | HIPOLABOR FARMACEUTICA LTDA | Ativo |
| 113430168 | CLORIDRATO DE BUPIVACAÍNA + GLICOSE | HIPOLABOR FARMACEUTICA LTDA | Ativo |
| 101770026 | LONGACAINA | DFL INDÚSTRIA E COMÉRCIO S/A | Cancelado |
| 102350366 | EPHICAINA | EMS S/A | Cancelado |
| 104650115 | DORCAÍNA | LABORATÓRIO NEO QUÍMICA COMÉRCIO E INDÚSTRIA LTDA | Cancelado |
| 105530014 | CLORIDRATO DE BUPIVACAÍNA | ABBOTT LABORATÓRIOS DO BRASIL LTDA | Cancelado |
| 105530215 | BUPIVA ABBOTT PESADA | ABBOTT LABORATÓRIOS DO BRASIL LTDA | Cancelado |
| 105530257 | CLORIDRATO DE BUPIVACAINA | ABBOTT LABORATÓRIOS DO BRASIL LTDA | Cancelado |
| 109930007 | CIRUCAÍNA 0,5 % | DLA PHARMACEUTICAL LTDA | Cancelado |
| 116180099 | MARCAINA COM EPINEFRINA | ASTRAZENECA DO BRASIL LTDA | Cancelado |
| 116180100 | MARCAINA | ASTRAZENECA DO BRASIL LTDA | Cancelado |
| 142770032 | BUPICAN | CLARIS PRODUTOS FARMACÊUTICOS DO BRASIL LTDA | Cancelado |
| 172870296 | DORCAÍNA | HYPERA S.A. | Cancelado |

<!-- licenses:end -->

<!-- review:begin br-lf-20261225-bupivacaine-1 -->

## Resumo dos fatos dos registros no Brasil

Esta tabela é gerada pelo programa a partir dos dados abertos de medicamentos da ANVISA usados neste relatório. Os dados de Bupivacaine têm 23 registros: 12 vigente(s) e 11 cancelado(s). Os números da tabela contam apenas os registros vigentes, e o texto da coluna de itens é transcrito da ANVISA, sem tradução.

| Categoria | Item (como consta na ANVISA) | Registros vigentes |
|------|------|------|
| Classe terapêutica | ANESTESICOS LOCAIS | 12 |
| Categoria regulatória | Similar | 9 |
| Categoria regulatória | Genérico | 3 |
| Composição | Monofármaco | 7 |
| Composição | Associação | 5 |
| Empresa detentora | 17174657000178 - HYPOFARMA - INSTITUTO DE HYPODERMIA E FARMÁCIA LTDA | 4 |
| Empresa detentora | 44734671000151 - CRISTÁLIA PRODUTOS QUÍMICOS FARMACÊUTICOS LTDA. | 3 |
| Empresa detentora | 60665981000118 - UNIÃO QUÍMICA FARMACÊUTICA NACIONAL S/A | 3 |
| Empresa detentora | 19570720000110 - HIPOLABOR FARMACEUTICA LTDA | 2 |

Fonte: dados abertos de medicamentos da ANVISA, conforme os dados usados neste relatório; contagem sobre 12 registros vigentes. O programa recalcula esta tabela sempre que os dados de registro mudam. Consultado em 2026-12-25.

<!-- review:end br-lf-20261225-bupivacaine-1 -->

## Considerações de Segurança

- **Contraindicações no grafo de conhecimento (não extraídas de bula)**: o grafo de conhecimento do TxGNN associa a bupivacaína a diversas condições de risco, entre elas: hipertensão, insuficiência hepática, doença renal, epilepsia, DPOC, insuficiência respiratória, doenças cardíacas (infarto do miocárdio, doença arterial coronariana, fibrilação atrial, doença de condução cardíaca, parada cardíaca súbita), diabetes e cetoacidose diabética, hipotireoidismo, hemoglobinopatias, glaucoma de ângulo fechado, hiperplasia prostática benigna e doença inflamatória intestinal. Esses itens devem ser confirmados na bula.
- **Interações Medicamentosas**: foram identificadas 56 interações. Entre as listadas, de gravidade **moderada**: aprepitanto e morfina (lipossomal). Outras, com gravidade não classificada: pantoprazol, omeprazol, lansoprazol, vancomicina, atropina, triancinolona, prednisona, sinvastatina, hidrocortisona, cloreto de potássio, prednisolona, ranitidina, ondansetrona, metronidazol, famotidina, naloxona, metoclopramida e dexametasona.
- **Risco específico às indicações previstas**: possível miotoxicidade em altas concentrações locais e cardiotoxicidade sistêmica, especialmente relevantes em populações pediátricas e miopáticas.

## Conclusão e Próximos Passos

**Decisão: Hold**

**Justificativa:**
- Não há ensaios clínicos nem literatura para nenhuma das indicações previstas (nível L5). A pontuação do TxGNN é apenas uma previsão do modelo de deep learning, sem mecanismo plausível, e há preocupações de segurança em populações específicas. O medicamento está comercializado no Brasil, com 12 registros válidos de 23.

**Para prosseguir, é necessário:**
- Obter e analisar a bula da ANVISA (advertências e contraindicações), pois a triagem de segurança não pode avançar sem ela
- Obter dados de mecanismo de ação (por exemplo, via DrugBank) para avaliar qualquer vínculo mecanístico
- Realizar estudos pré-clínicos ou revisão da literatura que sustentem alguma das indicações previstas
- Avaliar a compatibilidade de vias de administração e a situação regulatória, dado que o medicamento está comercializado, com 12 registros válidos de 23

<!-- review:begin log -->

## Registro de verificação

Abaixo está o registro de verificação desta página: afirmações conferidas com os dados oficiais de registro (dados abertos de medicamentos da ANVISA). As correções se limitam a fatos básicos; as previsões do modelo, os níveis de evidência e as conclusões não foram reescritos. A frase que dizia não haver dados sobre o mecanismo de ação foi substituída por um trecho da bula oficial ou da base de dados citada (com tradução não oficial).

| Data da verificação | Item | Ação | Fonte |
|------|------|------|------|
| 2026-11-06 | Removido: “Todos os 12 registros estão válidos (12 de 12)” | Corrigido (revisado em 2026-11-24; versão anterior guardada no registro) | [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-11-19 | Frase “não há dados sobre o mecanismo de ação” substituída por trecho da bula dos EUA | Frase sobre a falta de dados do mecanismo de ação substituída por um trecho com fonte | [DailyMed: Exparel (bupivacaine) prescribing information, Pacira Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=bb5a9e59-0f51-11df-8a39-0800200c9a66) |
| 2026-12-25 | Resumo dos fatos dos registros da ANVISA no Brasil (contagem sobre 12 registros vigentes) | Seção com fontes acrescentada | [ANVISA — dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-12-25 | Ensaios registrados no Brasil: 12 (selecionados no ClinicalTrials.gov pelo país do centro de pesquisa) | Seção com fontes acrescentada | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Aviso de isenção de responsabilidade

Este conteúdo é apenas para fins de pesquisa e não constitui aconselhamento médico.
É necessária validação clínica antes de qualquer aplicação clínica.

---


---
layout: default
title: Rocurônio Bromide
parent: Apenas Predição do Modelo (L5)
nav_order: 835
evidence_level: L5
indication_count: 9
drugbank_id: DB00728
monitor_inn: "Rocuronium"
predicted_indications: ["migraine disorder", "migraine with brainstem aura", "cauda equina syndrome", "atrophoderma vermiculata", "ulerythema ophryogenesis", "obsolete neurogenic bladder (disease)", "irritable bowel syndrome", "sciatic neuropathy", "headache disorder"]
last_modified_at: 2026-12-23
description: "Rocurônio Bromide: nova indicação prevista, Transtorno de enxaqueca (migraine disorder) (nível de evidência L5). Indicação original: BLOQUEADOR NEUROMUSCULAR"
---

# Rocurônio Bromide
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

## Rocurônio Bromide: Transtorno de enxaqueca (migraine disorder)
{: .text-alpha }

## Resumo em Uma Frase

O brometo de rocurônio é um bloqueador neuromuscular usado em anestesia.
O modelo TxGNN prevê que ele possa ser eficaz para **transtorno de enxaqueca (migraine disorder)**, mas essa previsão tem apoio muito frágil: há apenas **1 ensaio clínico** de relevância incidental (um estudo geral de farmacocinética pediátrica) e **nenhuma publicação** sobre a doença prevista.

## Visão Geral Rápida

| Item | Conteúdo |
|------|------|
| Indicação Original | BLOQUEADOR NEUROMUSCULAR |
| Nova Indicação Prevista | Transtorno de enxaqueca (migraine disorder) |
| Pontuação de Previsão TxGNN | 0.9990 |
| Nível de Evidência | L5 |
| Situação no Mercado Brasileiro | Comercializado (registros ativos: 10 de 10) |
| Número de Registros | 10 (ativos: 10) |
| Decisão Recomendada | Hold |

## Por que Esta Previsão é Razoável?

Segundo a seção “Mechanism of Action” da bula aprovada pela FDA dos EUA (Prescribing Information) para Rocurônio Bromide (tradução não oficial): “O brometo de rocurônio é um agente bloqueador neuromuscular não despolarizante com início de ação rápido a intermediário, dependendo da dose, e duração intermediária. Ele atua competindo pelos receptores colinérgicos na placa motora terminal. Essa ação é antagonizada por inibidores da acetilcolinesterase, como a neostigmina e o edrofônio.” Texto original em inglês: "Rocuronium bromide is a nondepolarizing neuromuscular blocking agent with a rapid to intermediate onset depending on dose and intermediate duration. It acts by competing for cholinergic receptors at the motor end-plate. This action is antagonized by acetylcholinesterase inhibitors, such as neostigmine and edrophonium." ([DailyMed: rocuronium bromide prescribing information, Hospira, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=309aeb1b-8022-4df7-8194-ae6529e3395c), versão de 2026-12-04; acessado em 2026-12-21). Pelo conhecimento farmacológico geral, o rocurônio é um bloqueador neuromuscular não despolarizante: atua como antagonista competitivo dos receptores nicotínicos de acetilcolina na junção neuromuscular, causando relaxamento da musculatura esquelética.

Não há um elo mecanístico plausível com a fisiopatologia da enxaqueca, que envolve CGRP, ativação trigeminovascular e depressão alastrante cortical. A pontuação alta do TxGNN parece ser um artefato do modelo, e não um sinal biológico. Além disso, a via de administração parenteral e o uso restrito a ambiente hospitalar tornam inviável um uso crônico para uma doença como a enxaqueca.

## Evidências de Ensaios Clínicos

| Número do Ensaio | Fase | Status | Participantes | Principais Achados |
|---------|------|------|------|---------|
| [NCT01431326](https://clinicaltrials.gov/study/NCT01431326) | N/A | Concluído | 3520 | Estudo geral de farmacocinética de medicamentos pouco estudados em crianças, dentro do cuidado padrão. Não testa o rocurônio para enxaqueca e não tem desfecho de eficácia para a doença. |

## Evidências da Literatura

Atualmente não há literatura relacionada.

<!-- review:begin br-lt-20261225-rocurônio_bromide-1 -->

## Ensaios clínicos registrados no Brasil

Esta tabela lista os ensaios clínicos intervencionais registrados no ClinicalTrials.gov que indicam Rocurônio Bromide como intervenção estudada e que têm pelo menos um centro de pesquisa no Brasil. Ela não é a mesma coisa que a seção “Evidências de Ensaios Clínicos” desta página: aquela seção trata dos ensaios das indicações previstas pelo modelo, sem filtro de país, enquanto esta tabela responde se o medicamento tem ensaios registrados no Brasil. Os títulos dos ensaios e os nomes dos centros são transcritos do registro e não foram traduzidos. O registro de um ensaio não é evidência de que o medicamento funcione para aquela indicação e não altera o nível de evidência nem a recomendação desta página.

| Número de registro | Título do ensaio | Fase | Situação | Participantes | Centro de pesquisa no Brasil | Período |
|------|------|------|------|------|------|------|
| [NCT07650552](https://clinicaltrials.gov/study/NCT07650552) | Fentanyl With or Without Rocuronium for Tracheal Intubation in Newborns | Phase 4 | Not Yet Recruiting | 150 | Maternidade Ana Braga - UTI Neonatal | 2027-03-01 – 2029-06-01 |
| [NCT02953210](https://clinicaltrials.gov/study/NCT02953210) | Laparoscopic Cholecystectomy: General Anesthesia With Opioid Versus General Opioid Free Anesthesia | Phase 4 | Unknown | 40 | Faculdade de Ciências Médicas da Santa Casa de São Paulo | 2016-11 – 2017-03 |
| [NCT03043157](https://clinicaltrials.gov/study/NCT03043157) | Rocuronium Effective Dose for Laparoscopic Cholecystectomy | Phase 3 | Completed | 30 | Hospital das Forças armadas | 2017-02-15 – 2017-03-02 |

Fonte: ClinicalTrials.gov (filtro AREA[LocationCountry]Brazil AND AREA[StudyType]INTERVENTIONAL); 3 registros encontrados, 3 exibidos, em ordem de fase e número de participantes. Consultado em 2026-12-25.

<!-- review:end br-lt-20261225-rocurônio_bromide-1 -->

## Informações de Comercialização no Brasil

<!-- licenses:begin -->

| Registro | Produto | Situação |
|------|------|------|
| 100410216 | BROMETO DE ROCURÔNIO | Ativo |
| 100431010 | BROMETO DE ROCURÔNIO | Ativo |
| 100850245 | BLOQUERON | Ativo |
| 101710096 | ESMERON | Ativo |
| 102980304 | ROCURON | Ativo |
| 104971459 | UNIREZ | Ativo |
| 155620049 | BROMETO DE ROCURONIO | Ativo |
| 188300056 | BROMETO DE ROCURÔNIO | Ativo |
| 193570004 | MISCK | Ativo |
| 193570007 | BROMETO DE ROCURÔNIO | Ativo |

<!-- licenses:end -->

<!-- review:begin br-lf-20261225-rocurônio_bromide-1 -->

## Resumo dos fatos dos registros no Brasil

Esta tabela é gerada pelo programa a partir dos dados abertos de medicamentos da ANVISA usados neste relatório. Os dados de Rocurônio Bromide têm 10 registros: 10 vigente(s) e 0 cancelado(s). Os números da tabela contam apenas os registros vigentes, e o texto da coluna de itens é transcrito da ANVISA, sem tradução.

| Categoria | Item (como consta na ANVISA) | Registros vigentes |
|------|------|------|
| Classe terapêutica | BLOQUEADOR NEUROMUSCULAR | 10 |

Fonte: dados abertos de medicamentos da ANVISA, conforme os dados usados neste relatório; contagem sobre 10 registros vigentes. O programa recalcula esta tabela sempre que os dados de registro mudam. Consultado em 2026-12-25.

<!-- review:end br-lf-20261225-rocurônio_bromide-1 -->

## Conclusão e Próximos Passos

**Decisão: Hold**

**Justificativa:**
A previsão é puramente computacional: não há estudo que avalie o rocurônio na enxaqueca, não há plausibilidade mecanística e o perfil de uso (bloqueio neuromuscular parenteral em ambiente hospitalar) é incompatível com o tratamento dessa doença. Como nenhum estudo citado investiga diretamente a enxaqueca, o nível de evidência é L5.

**Para prosseguir, é necessário:**
- Dados de mecanismo de ação e uma hipótese biológica que conecte o bloqueio neuromuscular à fisiopatologia da enxaqueca
- Obtenção e análise da bula aprovada pela ANVISA (advertências e contraindicações), ainda não disponíveis nos dados compilados
- Estudos pré-clínicos que sustentem qualquer plausibilidade antes de considerar ensaios em humanos

<!-- review:begin log -->

## Registro de verificação

Abaixo está o registro de verificação desta página: afirmações conferidas com os dados oficiais de registro (dados abertos de medicamentos da ANVISA). As correções se limitam a fatos básicos; as previsões do modelo, os níveis de evidência e as conclusões não foram reescritos. A frase que dizia não haver dados sobre o mecanismo de ação foi substituída por um trecho da bula oficial ou da base de dados citada (com tradução não oficial).

| Data da verificação | Item | Ação | Fonte |
|------|------|------|------|
| 2026-12-21 | Frase “não há dados sobre o mecanismo de ação” substituída por trecho da bula dos EUA | Frase sobre a falta de dados do mecanismo de ação substituída por um trecho com fonte | [DailyMed: rocuronium bromide prescribing information, Hospira, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=309aeb1b-8022-4df7-8194-ae6529e3395c) |
| 2026-12-25 | Resumo dos fatos dos registros da ANVISA no Brasil (contagem sobre 10 registros vigentes) | Seção com fontes acrescentada | [ANVISA — dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-12-25 | Ensaios registrados no Brasil: 3 (selecionados no ClinicalTrials.gov pelo país do centro de pesquisa) | Seção com fontes acrescentada | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Aviso de isenção de responsabilidade

Este conteúdo é apenas para fins de pesquisa e não constitui aconselhamento médico.
É necessária validação clínica antes de qualquer aplicação clínica.

---


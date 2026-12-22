---
layout: default
title: Cyclobenzaprine Hydrochloride
parent: Evidência Moderada (L3-L4)
nav_order: 270
evidence_level: L3
indication_count: 3
drugbank_id: DB00924
monitor_inn: "Cyclobenzaprine"
predicted_indications: ["myofascial pain syndrome", "neuralgia", "papillary conjunctivitis"]
last_modified_at: 2026-12-22
description: "Cyclobenzaprine Hydrochloride: nova indicação prevista, síndrome da dor miofascial (myofascial pain syndrome) (nível de evidência L3). Indicação original: RELAXANTES MUSCULARES"
---

# Cyclobenzaprine Hydrochloride
{: .fs-9 }

Nível de evidência: **L3** | Indicações previstas: **3** 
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

## Cyclobenzaprine Hydrochloride: síndrome da dor miofascial (myofascial pain syndrome)
{: .text-alpha }

## Resumo em Uma Frase

A ciclobenzaprina é um relaxante muscular de ação central, estruturalmente relacionado aos antidepressivos tricíclicos.
O modelo TxGNN prevê que ela pode ser eficaz para a **síndrome da dor miofascial (myofascial pain syndrome)**.
Atualmente há **10 ensaios clínicos** (a maioria em fibromialgia, portanto indiretos) e **5 publicações** associados a esta direção.

## Visão Geral Rápida

| Item | Conteúdo |
|------|------|
| Indicação Original | RELAXANTES MUSCULARES |
| Nova Indicação Prevista | síndrome da dor miofascial (myofascial pain syndrome) |
| Pontuação de Previsão TxGNN | 0.9909 |
| Nível de Evidência | L3 |
| Situação no Mercado Brasileiro | Comercializado (registros ativos: pelo menos 20) |
| Número de Registros | pelo menos 20 |
| Decisão Recomendada | Proceed with Guardrails |

## Por que Esta Previsão é Razoável?

Segundo a seção “Mechanism of Action” da bula aprovada pela FDA dos EUA (Prescribing Information) para Cyclobenzaprine Hydrochloride (tradução não oficial): “A ciclobenzaprina alivia o espasmo do músculo esquelético de origem local sem interferir na função muscular. A ciclobenzaprina não demonstrou ser eficaz no espasmo muscular devido a doença do sistema nervoso central. Em modelos animais, a ciclobenzaprina reduziu ou aboliu a hiperatividade do músculo esquelético.” Texto original em inglês: "Cyclobenzaprine relieves skeletal muscle spasm of local origin without interfering with muscle function. Cyclobenzaprine has not been shown to be effective in muscle spasm due to central nervous system disease. In animal models, cyclobenzaprine reduced or abolished skeletal muscle hyperactivity." ([DailyMed: Amrix (cyclobenzaprine hydrochloride) prescribing information, Cephalon, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=3902123b-1365-ac3c-0934-afff9eeeb1bd), versão de 2024-04-30; acessado em 2026-12-21). Com base na farmacologia geral, a ciclobenzaprina atua principalmente no tronco encefálico, com antagonismo de receptores 5-HT2 e atividade anti-histamínica e anticolinérgica, o que reduz a atividade motora somática tônica.

Na dor miofascial, o espasmo muscular e o chamado ciclo dor-espasmo são componentes importantes do quadro. Um fármaco que reduz o tônus muscular por via central pode, em teoria, interromper esse ciclo e aliviar a dor. Essa ligação mecanística vem da farmacologia geral, e não de um registro de mecanismo nos dados compilados, e a pontuação alta do TxGNN é apenas uma previsão do modelo.

Importante: a maior parte dos ensaios disponíveis avaliou a formulação sublingual de ciclobenzaprina (TNX-102 SL) em fibromialgia, uma condição de dor musculoesquelética crônica distinta, de modo que a evidência para dor miofascial é indireta. Os estudos de literatura que tratam diretamente de dor miofascial são poucos e pequenos.

## Evidências de Ensaios Clínicos

| Número do Ensaio | Fase | Status | Participantes | Principais Achados |
|---------|------|------|------|---------|
| [NCT05273749](https://clinicaltrials.gov/study/NCT05273749) | Phase 3 | Concluído | 457 | TNX-102 SL 5,6 mg à noite vs placebo por 14 semanas em fibromialgia (evidência indireta) |
| [NCT04172831](https://clinicaltrials.gov/study/NCT04172831) | Phase 3 | Concluído | 503 | TNX-102 SL 5,6 mg vs placebo por 14 semanas em fibromialgia (indireta) |
| [NCT04508621](https://clinicaltrials.gov/study/NCT04508621) | Phase 3 | Concluído | 514 | TNX-102 SL 5,6 mg vs placebo por 14 semanas em fibromialgia (indireta) |
| [NCT02436096](https://clinicaltrials.gov/study/NCT02436096) | Phase 3 | Concluído | 519 | TNX-102 SL 2,8 mg vs placebo por 12 semanas em fibromialgia (indireta) |
| [NCT01903265](https://clinicaltrials.gov/study/NCT01903265) | Phase 2/3 | Concluído | 205 | TNX-102 SL 2,8 mg vs placebo por 12 semanas em fibromialgia (indireta) |
| [NCT02829814](https://clinicaltrials.gov/study/NCT02829814) | Phase 3 | Encerrado | 51 | TNX-102 SL 2,8 mg vs placebo; encerrado precocemente, com poder estatístico limitado |
| [NCT02589275](https://clinicaltrials.gov/study/NCT02589275) | Phase 3 | Concluído | 375 | Extensão aberta de 3 meses; segurança e tolerabilidade em fibromialgia |
| [NCT02015234](https://clinicaltrials.gov/study/NCT02015234) | Phase 3 | Concluído | 158 | Extensão aberta de 12 meses; segurança de longo prazo em fibromialgia |
| [NCT01041495](https://clinicaltrials.gov/study/NCT01041495) | Phase 4 | Encerrado | 37 | Ciclobenzaprina ER (Amrix) como terapia adjuvante para fadiga e dor muscular na fibromialgia; muito pequeno |
| [NCT04704297](https://clinicaltrials.gov/study/NCT04704297) | Phase 4 | Recrutando | 180 | Injeção em pontos-gatilho na dor miofascial lombar; a intervenção não é a ciclobenzaprina |

## Evidências da Literatura

| PMID | Ano | Tipo | Periódico | Principais Achados |
|------|-----|------|------|---------|
| [24822235](https://pubmed.ncbi.nlm.nih.gov/24822235/) | 2014 | RCT | J Oral Facial Pain Headache | Ciclobenzaprina ou tizanidina somadas a educação e autocuidado vs placebo em pacientes com dor miofascial e dor mandibular ao despertar |
| [12764337](https://pubmed.ncbi.nlm.nih.gov/12764337/) | 2003 | RCT | Ann Emerg Med | Ciclobenzaprina associada a ibuprofeno vs ibuprofeno isolado em distensão miofascial aguda no pronto-socorro |
| [11889661](https://pubmed.ncbi.nlm.nih.gov/11889661/) | 2002 | RCT | J Orofac Pain | Clonazepam ou ciclobenzaprina vs placebo, somados a medidas não farmacológicas, na dor mandibular ao despertar |
| [20673246](https://pubmed.ncbi.nlm.nih.gov/20673246/) | 2011 | RCT | Pain Pract | Acupuntura vs injeção em ponto-gatilho combinada com ciclobenzaprina e dipirona na dor miofascial |
| [3464212](https://pubmed.ncbi.nlm.nih.gov/3464212/) | 1986 | Revisão | Am J Med | Descrição clínica da fibrosite (hoje fibromialgia), com dor musculoesquelética e pontos dolorosos |

## Informações de Comercialização no Brasil

A lista pode ser parcial: há pelo menos 20 registros e todos os 20 listados estão válidos, todos de produtos de ciclobenzaprina isolada.

<!-- licenses:begin -->

| Registro | Produto | Situação |
|------|------|------|
| 100431164 | MUSCULARE | Ativo |
| 101180129 | MIOSAN | Ativo |
| 101180646 | MIOSAN ODT | Ativo |
| 102351381 | CLORIDRATO DE CICLOBENZAPRINA | Ativo |
| 104810108 | CLORIDRATO DE CICLOBENZAPRINA | Ativo |
| 105350215 | CLORIDRATO DE CICLOBENZAPRINA | Ativo |
| 105730293 | MIRTAX | Ativo |
| 105730572 | CLORIDRATO DE CICLOBENZAPRINA | Ativo |
| 105830995 | CLORIDRATO DE CICLOBENZAPRINA | Ativo |
| 118190408 | CLORIDRATO DE CICLOBENZAPRINA | Ativo |
| 122140093 | MITRUL | Ativo |
| 125680280 | CLORIDRATO DE CICLOBENZAPRINA | Ativo |
| 143810174 | CLORIDRATO DE CICLOBENZAPRINA | Ativo |
| 151670057 | CLORIDRATO DE CICLOBENZAPRINA | Ativo |
| 154230237 | CLORIDRATO DE CICLOBENZAPRINA | Ativo |
| 154230279 | MIEBRA | Ativo |
| 155840043 | CLORIDRATO DE CICLOBENZAPRINA | Ativo |
| 167730107 | MIOFIBRAX | Ativo |
| 167730671 | CLORIDRATO DE CICLOBENZAPRINA | Ativo |
| 178170792 | CIZAX | Ativo |

Os dados contêm apenas parte dos registros; a lista pode estar incompleta.

<!-- licenses:end -->

## Considerações de Segurança

Consulte a bula para informações de segurança.

Observação: a ciclobenzaprina tem atividade anticolinérgica e anti-histamínica, o que pode causar sonolência e boca seca, e a bula deve ser consultada antes de qualquer uso em nova indicação.

## Conclusão e Próximos Passos

**Decisão: Proceed with Guardrails**

**Justificativa:**
- Existem quatro ensaios de Phase 3 controlados por placebo e concluídos com ciclobenzaprina sublingual, além de ensaios clínicos randomizados pequenos que a testaram em quadros de dor miofascial. Porém, a maior parte dos ensaios é em fibromialgia e nenhum estudo de Phase 3 avalia diretamente a síndrome da dor miofascial, de modo que a evidência é indireta e o grau de certeza é limitado.

**Para prosseguir, é necessário:**
- Ensaio controlado (idealmente Phase 2/3) com ciclobenzaprina especificamente em síndrome da dor miofascial, com desfechos de dor e função.
- Confirmação da condição estudada em cada ensaio do programa TNX-102 SL.
- Dados de mecanismo de ação validados (por exemplo, a partir do DrugBank).
- Revisão das advertências, contraindicações e interações da bula aprovada pela ANVISA, ainda não disponíveis nos dados compilados.
- Avaliação de segurança em populações vulneráveis (idosos e usuários de outros fármacos serotoninérgicos ou anticolinérgicos).

<!-- review:begin log -->

## Registro de verificação

Abaixo, o registro de verificação desta página. A frase que dizia não haver dados sobre o mecanismo de ação foi substituída por um trecho da bula oficial ou da base de dados citada (com tradução não oficial); as previsões do modelo, os níveis de evidência e as conclusões não foram reescritos.

| Data da verificação | Item | Ação | Fonte |
|------|------|------|------|
| 2026-12-21 | Frase “não há dados sobre o mecanismo de ação” substituída por trecho da bula dos EUA | Frase sobre a falta de dados do mecanismo de ação substituída por um trecho com fonte | [DailyMed: Amrix (cyclobenzaprine hydrochloride) prescribing information, Cephalon, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=3902123b-1365-ac3c-0934-afff9eeeb1bd) |

<!-- review:end log -->

## Aviso de isenção de responsabilidade

Este conteúdo é apenas para fins de pesquisa e não constitui aconselhamento médico.
É necessária validação clínica antes de qualquer aplicação clínica.

---


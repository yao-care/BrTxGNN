---
layout: default
title: Olmesartan
parent: Apenas Predição do Modelo (L5)
nav_order: 485
evidence_level: L5
indication_count: 10
last_modified_at: 2026-12-01
description: "Olmesartan: nova indicação prevista, Angina de Prinzmetal (Prinzmetal angina) (nível de evidência L5). Indicação original: Não disponível nos dados compilados"
monitor_inn: "Olmesartan"
predicted_indications: ["Prinzmetal angina", "hypotrichosis simplex of the scalp", "migraine disorder", "alopecia", "pulmonary hypertension", "congenital hypotrichosis milia", "diffuse alopecia areata", "migraine with brainstem aura", "kyphoscoliotic heart disease", "open-angle glaucoma"]
---

# Olmesartan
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

## Olmesartana: Da hipertensão arterial à Angina de Prinzmetal
{: .text-alpha }

## Resumo em Uma Frase

Olmesartana é um bloqueador do receptor de angiotensina II (AT1), classe usada classicamente no tratamento da hipertensão arterial. Não há registro de indicação original no Brasil nos dados compiladros para este relatório.
O modelo TxGNN prevê que pode ser eficaz para **Angina de Prinzmetal (Prinzmetal angina)**, porém atualmente com **0 ensaios clínicos** e **0 publicações** apoiando esta direção específica (apenas previsão do modelo).

> Observação: a indicação original não consta nos dados compilados. A menção à hipertensão baseia-se no conhecimento geral sobre a classe do fármaco.

<!-- review:begin br-lic-20261124c-olmesartan-1 -->

> **Correção de verificação (2026-11-24)**: Texto original: “a indicação original não consta nos dados compilados (nenhum registro na ANVISA).” Corrigido conforme os dados abertos de medicamentos da ANVISA: o medicamento tem registros no Brasil (válidos e cancelados), listados na tabela da seção de informações de comercialização; os números atualizados estão no resumo rápido. Só foi retirada a premissa errada; o restante do texto não foi alterado. Fonte: [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv).

<!-- review:end br-lic-20261124c-olmesartan-1 -->

---

## Visão Geral Rápida

| Item | Conteúdo |
|------|------|
| Indicação Original | Não disponível nos dados compilados |
| Nova Indicação Prevista | Angina de Prinzmetal (Prinzmetal angina) |
| Pontuação de Previsão TxGNN | 0,9984 |
| Nível de Evidência | L5 |
| Situação no Mercado Brasileiro | Comercializado (registros ativos: pelo menos 11) |
| Número de Registros | pelo menos 20 |
| Decisão Recomendada | Hold |

<!-- review:begin br-lic-20261201p-olmesartan-1 -->

> **Correção de verificação (2026-12-01)**: Texto original: “Indicação Original / Não disponível nos dados compilados (sem registro na ANVISA)” Removidos números ou situação fixos dos registros (revisão de 2026-12-01): mudam com os dados semanais da ANVISA; os números e a situação atualizados estão no resumo rápido e na tabela de registros da seção de comercialização. Fonte: [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv).

<!-- review:end br-lic-20261201p-olmesartan-1 -->

---

## Por que Esta Previsão é Razoável?

Segundo a seção “Mechanism of Action” da bula aprovada pela FDA dos EUA (Prescribing Information) para Olmesartan (tradução não oficial): “A angiotensina II é formada a partir da angiotensina I em uma reação catalisada pela enzima conversora de angiotensina (ECA, cininase II). A angiotensina II é o principal agente pressor do sistema renina-angiotensina, com efeitos que incluem vasoconstrição, estimulação da síntese e liberação de aldosterona, estimulação cardíaca e reabsorção renal de sódio. […] A olmesartana bloqueia os efeitos vasoconstritores da angiotensina II ao bloquear seletivamente a ligação da angiotensina II ao receptor AT 1 no músculo liso vascular.” Texto original em inglês: "Angiotensin II is formed from angiotensin I in a reaction catalyzed by angiotensin converting enzyme (ACE, kininase II). Angiotensin II is the principal pressor agent of the renin-angiotensin system, with effects that include vasoconstriction, stimulation of synthesis and release of aldosterone, cardiac stimulation and renal reabsorption of sodium. […] Olmesartan blocks the vasoconstrictor effects of angiotensin II by selectively blocking the binding of angiotensin II to the AT 1 receptor in vascular smooth muscle." ([DailyMed: Benicar (olmesartan medoxomil) prescribing information, Cosette Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=dc3f1fd4-5578-4c5d-be7b-12e3f8f3e7df), versão de 2025-09-23; acessado em 2026-12-01). Segundo informações conhecidas, a olmesartana é um bloqueador do receptor AT1 da angiotensina II. A angiotensina II contribui para a vasoconstrição, e o bloqueio desse receptor pode, em teoria, reduzir o tônus vascular.

A angina de Prinzmetal (variante) é causada por vasoespasmo coronariano. Por isso, existe um elo biológico plausível entre o bloqueio do AT1 e a redução do vasoespasmo. No entanto, trata-se apenas de uma previsão do modelo: não foram encontrados ensaios clínicos nem literatura sobre esta indicação.

Vale lembrar que os bloqueadores dos canais de cálcio e os nitratos continuam sendo o tratamento padrão para esta condição, o que limita o espaço para um novo uso da olmesartana.

---

## Evidências de Ensaios Clínicos

Atualmente não há ensaios clínicos relacionados registrados.

---

## Evidências da Literatura

Atualmente não há literatura relacionada.

---

<!-- review:begin br-lt-20261225-olmesartan-1 -->

## Ensaios clínicos registrados no Brasil

Esta tabela lista os ensaios clínicos intervencionais registrados no ClinicalTrials.gov que indicam Olmesartan como intervenção estudada e que têm pelo menos um centro de pesquisa no Brasil. Ela não é a mesma coisa que a seção “Evidências de Ensaios Clínicos” desta página: aquela seção trata dos ensaios das indicações previstas pelo modelo, sem filtro de país, enquanto esta tabela responde se o medicamento tem ensaios registrados no Brasil. Os títulos dos ensaios e os nomes dos centros são transcritos do registro e não foram traduzidos. O registro de um ensaio não é evidência de que o medicamento funcione para aquela indicação e não altera o nível de evidência nem a recomendação desta página.

| Número de registro | Título do ensaio | Fase | Situação | Participantes | Centro de pesquisa no Brasil | Período |
|------|------|------|------|------|------|------|
| [NCT00696436](https://clinicaltrials.gov/study/NCT00696436) | An Efficacy and Safety Study of Azilsartan Medoxomil Compared to Valsartan and Olmesartan in Participants With Essential Hypertension. | Phase 3 | Completed | 1291 | Belo Horizonte · Campinas · Fortaleza e mais 6 | 2008-04 – 2009-08 |
| [NCT00151775](https://clinicaltrials.gov/study/NCT00151775) | Assessment of Efficacy and Safety of Olmesartan Medoxomil in Children and Adolescent Patients With High Blood Pressure | Phase 2/3 | Completed | 362 | Campinas · Curitiba · Porto Alegre e mais 2 | 2005-05 – 2008-09 |

Fonte: ClinicalTrials.gov (filtro AREA[LocationCountry]Brazil AND AREA[StudyType]INTERVENTIONAL); 2 registros encontrados, 2 exibidos, em ordem de fase e número de participantes. Consultado em 2026-12-25.

<!-- review:end br-lt-20261225-olmesartan-1 -->

## Informações de Comercialização no Brasil

<!-- licenses:begin -->

| Registro | Produto | Empresa detentora | Situação |
|------|------|------|------|
| 100431290 | OLMESARTANA MEDOXOMILA | EUROFARMA LABORATORIOS S.A. | Ativo |
| 100431297 | HOLMES | EUROFARMA LABORATORIOS S.A. | Ativo |
| 100431367 | OLSAR | EUROFARMA LABORATORIOS S.A. | Ativo |
| 102351350 | OLMEDIX HCT | EMS S/A | Ativo |
| 104540175 | BENICARANLO | DAIICHI SANKYO BRASIL FARMACÊUTICA LTDA | Ativo |
| 105250058 | OLMECOR | TORRENT DO BRASIL LTDA | Ativo |
| 118190441 | HIPOXOMIL HCT | MULTILAB INDUSTRIA E COMERCIO DE PRODUTOS FARMACEU | Ativo |
| 118190452 | OLMESARTANA MEDOXOMILA+HIDROCLOROTIAZIDA | MULTILAB INDUSTRIA E COMERCIO DE PRODUTOS FARMACEU | Ativo |
| 125680349 | OLMESARTANA MEDOXOMILA | PRATI DONADUZZI & CIA LTDA | Ativo |
| 155370100 | OLMESARTANA MEDOXOMILA | ACCORD FARMACÊUTICA LTDA | Ativo |
| 167730648 | OLMEGRAN HCT | LEGRAND PHARMA INDÚSTRIA FARMACÊUTICA LTDA | Ativo |
| 102160169 | OLMETEC HCT | LABORATÓRIOS PFIZER LTDA | Cancelado |
| 102160222 | OLMETECANLO | LABORATÓRIOS PFIZER LTDA | Cancelado |
| 121100358 | OLMETEC HCT | PFIZER BRASIL LTDA | Cancelado |
| 126750291 | OLMESIP | NOVA QUIMICA FARMACÊUTICA S/A | Cancelado |
| 137640144 | OLMETRAT | ASPEN PHARMA INDÚSTRIA FARMACÊUTICA LTDA | Cancelado |
| 137640145 | OLMESARTANA MEDOXOMILA | ASPEN PHARMA INDÚSTRIA FARMACÊUTICA LTDA | Cancelado |
| 167730422 | OLMESARTANA MEDOXOMILA+BESILATO DE ANLODIPINO | LEGRAND PHARMA INDÚSTRIA FARMACÊUTICA LTDA | Cancelado |
| 183260279 | FLUXOCOR ANLO | SANOFI MEDLEY FARMACÊUTICA LTDA. | Cancelado |
| 194270030 | OLTANA H | MOMENTA FARMACÊUTICA LTDA. | Cancelado |

Os dados contêm apenas parte dos registros; a lista pode estar incompleta.

<!-- licenses:end -->

<!-- review:begin br-lf-20261225-olmesartan-1 -->

## Resumo dos fatos dos registros no Brasil

Esta tabela é gerada pelo programa a partir dos dados abertos de medicamentos da ANVISA usados neste relatório. Os dados de Olmesartan têm 20 registros: 11 vigente(s) e 9 cancelado(s). Os números da tabela contam apenas os registros vigentes, e o texto da coluna de itens é transcrito da ANVISA, sem tradução.

| Categoria | Item (como consta na ANVISA) | Registros vigentes |
|------|------|------|
| Classe terapêutica | ANTI-HIPERTENSIVOS | 6 |
| Classe terapêutica | ANTI-HIPERTENSIVOS-ASSOCIACOES MEDICAMENTOSAS | 5 |
| Categoria regulatória | Similar | 6 |
| Categoria regulatória | Genérico | 4 |
| Categoria regulatória | Novo | 1 |
| Empresa detentora | 61190096000192 - EUROFARMA LABORATORIOS S.A. | 3 |
| Empresa detentora | 92265552000905 - MULTILAB INDUSTRIA E COMERCIO DE PRODUTOS FARMACEUTICOS LTDA | 2 |
| Empresa detentora | 33078528000132 - TORRENT DO BRASIL LTDA | 1 |
| Empresa detentora | 73856593000166 - PRATI DONADUZZI & CIA LTDA | 1 |
| Empresa detentora | 60874187000184 - DAIICHI SANKYO BRASIL FARMACÊUTICA LTDA | 1 |
| Empresa detentora | mais 3 itens | 3 |

Fonte: dados abertos de medicamentos da ANVISA, conforme os dados usados neste relatório; contagem sobre 11 registros vigentes. O programa recalcula esta tabela sempre que os dados de registro mudam. Consultado em 2026-12-25.

<!-- review:end br-lf-20261225-olmesartan-1 -->

## Considerações de Segurança

- **Interações Medicamentosas**: foram identificadas 94 interações no total; as principais entre as listadas são:
  - **Gravidade maior**: cloreto de potássio e bicarbonato de potássio (risco de hipercalemia).
  - **Gravidade moderada**: diversas insulinas (humana, asparte, degludeca, detemir, glargina, glulisina, lispro e outras), exenatida, hidrocortisona, eluxadolina e polietilenoglicol com eletrólitos.

Para advertências e contraindicações, consulte a bula.

---

## Conclusão e Próximos Passos

**Decisão: Hold**

**Justificativa:**
- A previsão para angina de Prinzmetal baseia-se apenas no modelo (L5), sem ensaios clínicos nem publicações, e o tratamento padrão já é bem estabelecido.

<!-- review:begin br-lic-20261106-olmesartan-1 -->

> **Correção de verificação (2026-11-06)**: Texto original: “A previsão para angina de Prinzmetal baseia-se apenas no modelo (L5), sem ensaios clínicos nem publicações, e o tratamento padrão já é bem estabelecido. Além disso, o fármaco não possui registro no Brasil.” Removido: a afirmação de que os registros estariam cancelados, vencidos ou inválidos não correspondia aos dados de registro (dados abertos de medicamentos da ANVISA, em 2026-11-06). Fonte: [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv).

<!-- review:end br-lic-20261106-olmesartan-1 -->

**Para prosseguir, é necessário:**
- Dados do mecanismo de ação e da indicação original do fármaco
- Informações de bula (advertências e contraindicações) para a triagem de segurança
- Estudos pré-clínicos ou clínicos sobre olmesartana em vasoespasmo coronariano
- Esclarecimento da situação regulatória no Brasil

---

### Nota sobre outras previsões

Entre as demais indicações previstas, a **enxaqueca (migraine disorder)** é a que tem apoio mais consistente (nível L3: dois estudos de 2006 e uma revisão sistemática de 2019, com ARBs; a candesartana é o ARB mais bem sustentado). A **hipertensão pulmonar** tem apenas dados pré-clínicos em animais (L4). Ambas poderiam ser priorizadas como questões de pesquisa em uma avaliação futura, caso seja desejado reorientar a análise.

<!-- review:begin log -->

## Registro de verificação

Abaixo está o registro de verificação desta página: afirmações conferidas com os dados oficiais de registro (dados abertos de medicamentos da ANVISA). As correções se limitam a fatos básicos; as previsões do modelo, os níveis de evidência e as conclusões não foram reescritos. A frase que dizia não haver dados sobre o mecanismo de ação foi substituída por um trecho da bula oficial ou da base de dados citada (com tradução não oficial).

| Data da verificação | Item | Ação | Fonte |
|------|------|------|------|
| 2026-11-06 | Removido: “Além disso, o fármaco não possui registro no Brasil” | Corrigido | [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-11-24 | “a indicação original não consta nos dados compilados (nenhum registro na ANVISA).” → “a indicação original não consta nos dados compilados.” | Corrigido | [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-12-01 | „Não disponível nos dados compilados (sem registro na ANVISA)“ → „Não disponível nos dados compilados“ | Corrigido | [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-12-01 | Frase “não há dados sobre o mecanismo de ação” substituída por trecho da bula dos EUA | Frase sobre a falta de dados do mecanismo de ação substituída por um trecho com fonte | [DailyMed: Benicar (olmesartan medoxomil) prescribing information, Cosette Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=dc3f1fd4-5578-4c5d-be7b-12e3f8f3e7df) |
| 2026-12-25 | Resumo dos fatos dos registros da ANVISA no Brasil (contagem sobre 11 registros vigentes) | Seção com fontes acrescentada | [ANVISA — dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-12-25 | Ensaios registrados no Brasil: 2 (selecionados no ClinicalTrials.gov pelo país do centro de pesquisa) | Seção com fontes acrescentada | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Aviso de isenção de responsabilidade

Este conteúdo é apenas para fins de pesquisa e não constitui aconselhamento médico.
É necessária validação clínica antes de qualquer aplicação clínica.

---


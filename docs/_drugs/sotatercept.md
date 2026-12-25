---
layout: default
title: Sotatercept
parent: Apenas Predição do Modelo (L5)
nav_order: 597
evidence_level: L5
indication_count: 10
last_modified_at: 2026-11-24
description: "Sotatercept: nova indicação prevista, leucemia linfoblástica aguda (nível de evidência L5). Indicação original: Anti-hipertensivos para hipertensão arterial pulmonar"
monitor_inn: "sotatercept"
predicted_indications: ["acute lymphoblastic leukemia (disease)", "severe nonproliferative diabetic retinopathy", "diabetic retinopathy", "drug-induced osteoporosis", "diabetic cataract", "HER2 positive breast carcinoma", "transitional cell carcinoma", "prostatic urethra urothelial carcinoma", "kidney pelvis sarcomatoid transitional cell carcinoma", "infiltrating bladder urothelial carcinoma sarcomatoid variant"]
---

# Sotatercept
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

## Sotatercepte: Da hipertensão arterial pulmonar à leucemia linfoblástica aguda
{: .text-alpha }

## Resumo em Uma Frase

Sotatercepte (WINREVAIR) foi originalmente registrado na ANVISA como anti-hipertensivo para o tratamento da hipertensão arterial pulmonar.
O modelo TxGNN prevê que pode ser eficaz para **Leucemia Linfoblástica Aguda (acute lymphoblastic leukemia)**,
mas atualmente há **0 ensaios clínicos** e **0 publicações** nos dados compilados para este relatório apoiando esta direção. Trata-se de uma previsão exclusivamente computacional.

## Visão Geral Rápida

| Item | Conteúdo |
|------|------|
| Indicação Original | Anti-hipertensivos para hipertensão arterial pulmonar |
| Nova Indicação Prevista | Leucemia Linfoblástica Aguda (acute lymphoblastic leukemia) |
| Pontuação de Previsão TxGNN | 0,9978 |
| Nível de Evidência | L5 |
| Situação no Mercado Brasileiro | Comercializado (registros ativos: 1 de 1) |
| Número de Registros | 1 (ativos: 1) |
| Decisão Recomendada | Hold |

## Por que Esta Previsão é Razoável?

Segundo a seção “Mechanism of Action” da bula aprovada pela FDA dos EUA (Prescribing Information) para Sotatercept (tradução não oficial): “Sotatercepte-csrk, uma proteína de fusão recombinante receptor de ativina tipo IIA-Fc (ActRIIA-Fc), é um inibidor da sinalização da ativina que se liga à ativina A e a outros ligantes da superfamília do TGF- β. Como resultado, sotatercepte-csrk melhora o equilíbrio entre a sinalização pró-proliferativa (mediada por ActRIIA/Smad2/3) e antiproliferativa (mediada por BMPRII/Smad1/5/8) para modular a proliferação vascular.” Texto original em inglês: "Sotatercept-csrk, a recombinant activin receptor type IIA-Fc (ActRIIA-Fc) fusion protein, is an activin signaling inhibitor that binds to activin A and other TGF- β superfamily ligands. As a result, sotatercept-csrk improves the balance between the pro-proliferative (ActRIIA/Smad2/3-mediated) and anti-proliferative (BMPRII/Smad1/5/8-mediated) signaling to modulate vascular proliferation." ([DailyMed: Winrevair (sotatercept-csrk) prescribing information, Merck Sharp & Dohme LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=21693ee2-cd23-4137-ac67-066bb3a4a9b7), versão de 2026-09-21; acessado em 2026-11-19). Segundo informações conhecidas, o sotatercepte é uma proteína de fusão do receptor de activina tipo IIA com Fc (ActRIIA-Fc). Ele captura activinas e fatores de diferenciação de crescimento (GDFs), reequilibrando a sinalização BMP/activina, o que sustenta seu uso na hipertensão arterial pulmonar.

A ligação com a leucemia linfoblástica aguda é **especulativa**. A sinalização da família activina/TGF-beta pode influenciar a hematopoese, mas não há mecanismo direto estabelecido. A pontuação alta (0,9978) é apenas uma previsão do modelo, sem respaldo em ensaios ou publicações. Como o fármaco modula a diferenciação hematopoética, um sinal em neoplasia hematológica também precisaria ser avaliado quanto a possível **dano**, e não apenas benefício.

### Outras previsões do modelo (todas L5, Hold)

Todas as previsões abaixo têm pontuação do modelo TxGNN (deep learning) entre 0,9934 e 0,9978, sem ensaios clínicos nem literatura nos dados compilados:

| Posição | Doença prevista | Pontuação | Observação sobre plausibilidade |
|------|------|------|------|
| 2 | Retinopatia diabética não proliferativa grave | 0,9977 | Plausível, porém indireta (remodelação vascular mediada por activina/BMP); preocupação com sangramento e telangiectasias |
| 3 | Retinopatia diabética | 0,9972 | Categoria mais ampla, sobreposta à anterior; não é evidência independente |
| 4 | Osteoporose induzida por fármacos | 0,9965 | Biologicamente a mais coerente (activina regula a remodelação óssea; armadilhas de ligantes ActRIIA-Fc mostraram efeitos anabólicos ósseos em estudos pré-clínicos e iniciais); precisa ser verificada por busca dedicada |
| 5 | Catarata diabética | 0,9949 | Sem conexão mecanística clara; a pontuação vem do modelo TxGNN (deep learning) e pode refletir semelhanças aprendidas pelo modelo entre doenças relacionadas, não evidência biológica |
| 6 | Carcinoma de mama HER2 positivo | 0,9943 | Papel da sinalização de activina/TGF-beta é dependente de contexto; terapia-padrão anti-HER2 já bem estabelecida |
| 7–10 | Carcinoma urotelial e variantes (células transicionais, uretra prostática, pelve renal sarcomatoide, bexiga sarcomatoide) | 99,34–0,9939 | Sem mecanismo conhecido; previsões correlacionadas entre si, não independentes |

## Evidências de Ensaios Clínicos

Atualmente não há ensaios clínicos relacionados registrados.

## Evidências da Literatura

Atualmente não há literatura relacionada.

<!-- review:begin br-lt-20261225-sotatercept-1 -->

## Ensaios clínicos registrados no Brasil

Esta tabela lista os ensaios clínicos intervencionais registrados no ClinicalTrials.gov que indicam Sotatercept como intervenção estudada e que têm pelo menos um centro de pesquisa no Brasil. Ela não é a mesma coisa que a seção “Evidências de Ensaios Clínicos” desta página: aquela seção trata dos ensaios das indicações previstas pelo modelo, sem filtro de país, enquanto esta tabela responde se o medicamento tem ensaios registrados no Brasil. Os títulos dos ensaios e os nomes dos centros são transcritos do registro e não foram traduzidos. O registro de um ensaio não é evidência de que o medicamento funcione para aquela indicação e não altera o nível de evidência nem a recomendação desta página.

| Número de registro | Título do ensaio | Fase | Situação | Participantes | Centro de pesquisa no Brasil | Período |
|------|------|------|------|------|------|------|
| [NCT07218029](https://clinicaltrials.gov/study/NCT07218029) | A Clinical Study of Sotatercept (MK-7962) in People With Pulmonary Arterial Hypertension (MK-7962-038) | Phase 3 | Active Not Recruiting | 815 | Hospital Madre Teresa ( Site 1804) · Irmandade da Santa Casa de Misericórdia de Porto Alegre ( Site 1805) · Hospital Dia do Pulmao ( Site 1802) e mais 2 | 2021-05-12 – 2028-12-07 |
| [NCT04576988](https://clinicaltrials.gov/study/NCT04576988) | A Study of Sotatercept for the Treatment of Pulmonary Arterial Hypertension (MK-7962-003/A011-11)(STELLAR) | Phase 3 | Completed | 324 | Irmandade da Santa Casa de Misericordia de Porto Alegre ( Site 1805) · Hospital Dia do Pulmao ( Site 1802) · Instituto do Coracao - HC FMUSP ( Site 1803) | 2021-01-25 – 2022-12-06 |
| [NCT04811092](https://clinicaltrials.gov/study/NCT04811092) | Study of Sotatercept in Newly Diagnosed Intermediate- and High-Risk PAH Participants (MK-7962-005/A011-13) | Phase 3 | Terminated | 321 | Hospital Madre Teresa ( Site 1804) · Irmandade da Santa Casa de Misericordia de Porto Alegre ( Site 1805) · Hospital Sao Paulo ( Site 1806) e mais 1 | 2022-03-18 – 2025-04-03 |
| [NCT03496207](https://clinicaltrials.gov/study/NCT03496207) | A Study of Sotatercept for the Treatment of Pulmonary Arterial Hypertension (PAH) | Phase 2 | Completed | 106 | Hospital Madre Teresa · Irmandade Da Santa Casa de Misericordia de Porto Alegre · Hospital Dia do Pulmão e mais 3 | 2018-06-13 – 2022-03-09 |

Fonte: ClinicalTrials.gov (filtro AREA[LocationCountry]Brazil AND AREA[StudyType]INTERVENTIONAL); 4 registros encontrados, 4 exibidos, em ordem de fase e número de participantes. Consultado em 2026-12-25.

<!-- review:end br-lt-20261225-sotatercept-1 -->

## Informações de Comercialização no Brasil

<!-- licenses:begin -->

| Registro | Produto | Empresa detentora | Situação |
|------|------|------|------|
| 101710238 | WINREVAIR | MERCK SHARP & DOHME FARMACEUTICA LTDA. | Ativo |

<!-- licenses:end -->

<!-- review:begin br-lf-20261225-sotatercept-1 -->

## Resumo dos fatos dos registros no Brasil

Esta tabela é gerada pelo programa a partir dos dados abertos de medicamentos da ANVISA usados neste relatório. Os dados de Sotatercept têm 1 registro: 1 vigente(s) e 0 cancelado(s). Os números da tabela contam apenas os registros vigentes, e o texto da coluna de itens é transcrito da ANVISA, sem tradução.

| Categoria | Item (como consta na ANVISA) | Registros vigentes |
|------|------|------|
| Classe terapêutica | ANTI-HIPERTENSIVOS PARA HIPERTENSÃO ARTERIAL PULMONAR | 1 |
| Categoria regulatória | Biológico | 1 |
| Composição | Monofármaco | 1 |
| Empresa detentora | 03560974000118 - MERCK SHARP & DOHME FARMACEUTICA LTDA. | 1 |

Fonte: dados abertos de medicamentos da ANVISA, conforme os dados usados neste relatório; contagem sobre 1 registro vigente. O programa recalcula esta tabela sempre que os dados de registro mudam. Consultado em 2026-12-25.

<!-- review:end br-lf-20261225-sotatercept-1 -->

## Considerações de Segurança

- **Interações Medicamentosas**: a consulta não retornou interações registradas.
- Não há dados de advertências nem de contraindicações nos dados compilados. Consulte a bula para informações de segurança.
- Sinais de atenção teóricos, de acordo com o mecanismo: possível risco de sangramento e telangiectasias (relevante em contexto retiniano) e efeitos sobre a diferenciação hematopoética (relevante em neoplasias hematológicas). Estes pontos não foram confirmados por dados de bula.

## Conclusão e Próximos Passos

**Decisão: Hold**

**Justificativa:**
Todas as previsões estão no nível L5 (apenas previsão do modelo), sem ensaios clínicos nem publicações. Não há dados de segurança da bula, o que impede avançar para a triagem de segurança. Para leucemia linfoblástica aguda, há ainda a possibilidade de dano, além de ausência de mecanismo estabelecido.

<!-- review:begin br-lic-20261106-sotatercept-1 -->

> **Correção de verificação (2026-11-06)**: Texto original: “O registro brasileiro está cancelado e não há dados de segurança da bula, o que impede avançar para a triagem de segurança.” Removido: a afirmação de que os registros estariam cancelados, vencidos ou inválidos não correspondia aos dados de registro (dados abertos de medicamentos da ANVISA, em 2026-11-06). Os números atualizados de registros estão no resumo rápido e nas informações de comercialização. Fonte: [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv).

<!-- review:end br-lic-20261106-sotatercept-1 -->

**Para prosseguir, é necessário:**
- Obter e analisar a bula na ANVISA (advertências e contraindicações), lacuna que bloqueia a triagem de segurança.
- Obter dados do mecanismo de ação no DrugBank.
- Esclarecer a situação do registro no Brasil (situação e números atualizados no resumo rápido e na tabela de registros).
- Realizar busca dedicada de literatura e ensaios, priorizando osteoporose induzida por fármacos (mais coerente biologicamente), com possível reclassificação para L3–L4 se confirmada.
- Avaliar a compatibilidade de vias de administração (por exemplo, para indicações oculares) e a similaridade com a indicação original.
- Tratar as previsões de carcinoma urotelial e de retinopatia diabética como grupos correlacionados, e não como evidências independentes.

<!-- review:begin br-lic-20261201s-sotatercept-1 -->

> **Correção de verificação (2026-12-01)**: Texto original: “Esclarecer o motivo e a situação do cancelamento do registro no Brasil.” Removidos números ou situação fixos dos registros (revisão de 2026-12-01): mudam com os dados semanais da ANVISA; os números e a situação atualizados estão no resumo rápido e na tabela de registros da seção de comercialização. Fonte: [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv).

<!-- review:end br-lic-20261201s-sotatercept-1 -->

<!-- review:begin log -->

## Registro de verificação

Abaixo está o registro de verificação desta página: afirmações conferidas com os dados oficiais de registro (dados abertos de medicamentos da ANVISA). As correções se limitam a fatos básicos; as previsões do modelo, os níveis de evidência e as conclusões não foram reescritos. A frase que dizia não haver dados sobre o mecanismo de ação foi substituída por um trecho da bula oficial ou da base de dados citada (com tradução não oficial).

| Data da verificação | Item | Ação | Fonte |
|------|------|------|------|
| 2026-11-06 | Removido: “O registro brasileiro está cancelado e n” | Corrigido (revisado em 2026-11-24; versão anterior guardada no registro) | [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-11-19 | Frase “não há dados sobre o mecanismo de ação” substituída por trecho da bula dos EUA | Frase sobre a falta de dados do mecanismo de ação substituída por um trecho com fonte | [DailyMed: Winrevair (sotatercept-csrk) prescribing information, Merck Sharp & Dohme LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=21693ee2-cd23-4137-ac67-066bb3a4a9b7) |
| 2026-12-01 | „Esclarecer o motivo e a situação do cancelamento do registro no Brasil.“ → „Esclarecer a situação do registro no Brasil (situação e números atualizados no resumo rápi“ | Corrigido | [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-12-25 | Resumo dos fatos dos registros da ANVISA no Brasil (contagem sobre 1 registro vigente) | Seção com fontes acrescentada | [ANVISA — dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-12-25 | Ensaios registrados no Brasil: 4 (selecionados no ClinicalTrials.gov pelo país do centro de pesquisa) | Seção com fontes acrescentada | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Aviso de isenção de responsabilidade

Este conteúdo é apenas para fins de pesquisa e não constitui aconselhamento médico.
É necessária validação clínica antes de qualquer aplicação clínica.

---


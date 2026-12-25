---
layout: default
title: Posaconazole
parent: Apenas Predição do Modelo (L5)
nav_order: 535
evidence_level: L5
indication_count: 1
last_modified_at: 2026-11-24
description: "Posaconazole: nova indicação prevista, Pneumocistose (Pneumocystosis) (nível de evidência L5). Indicação original: Antimicóticos sistêmicos"
monitor_inn: "posaconazole"
predicted_indications: ["pneumocystosis"]
---

# Posaconazole
{: .fs-9 }

Nível de evidência: **L5** | Indicações previstas: **1** 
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

## Posaconazol: De antimicótico sistêmico à pneumocistose
{: .text-alpha }

## Resumo em Uma Frase

Posaconazol é um antifúngico triazólico, registrado no Brasil na categoria "antimicóticos sistêmicos" (NOXAFIL).
O modelo TxGNN prevê que pode ser eficaz para **pneumocistose (Pneumocystosis)**, mas há apenas **1 ensaio clínico** (que não testa o posaconazol diretamente) e **5 publicações** (todas de caráter geral) ligados a essa direção. Na prática, a previsão carece de apoio direto.

---

## Visão Geral Rápida

| Item | Conteúdo |
|------|------|
| Indicação Original | Antimicóticos sistêmicos |
| Nova Indicação Prevista | Pneumocistose (Pneumocystosis) |
| Pontuação de Previsão TxGNN | 0,9977 |
| Nível de Evidência | L5 |
| Situação no Mercado Brasileiro | Comercializado (registros ativos: 1 de 2) |
| Número de Registros | 2 (ativos: 1) |
| Decisão Recomendada | Hold |

---

## Por que Esta Previsão é Razoável?

Os dados compilados para este relatório não trazem o mecanismo de ação do fármaco. Pelo conhecimento geral, o posaconazol é um triazol que inibe a lanosterol 14-alfa-desmetilase (CYP51), bloqueando a síntese de ergosterol na membrana do fungo. Isso explica sua ação em infecções fúngicas invasivas, e é daí que provavelmente vem o sinal do modelo: a associação do fármaco com a classe dos antifúngicos.

Para a pneumocistose, porém, a lógica mecanística é fraca. *Pneumocystis jirovecii* difere da maioria dos fungos: sua membrana contém colesterol em vez de ergosterol e não possui a via típica de biossíntese de ergosterol. Assim, não se espera que os azóis funcionem, e a pontuação muito alta (0,9977) vem do modelo TxGNN (deep learning) e pode refletir semelhanças que o modelo aprendeu entre doenças relacionadas, não evidência biológica. O tratamento padrão é sulfametoxazol-trimetoprima, e azóis não são recomendados para pneumonia por *Pneumocystis*.

---

## Evidências de Ensaios Clínicos

| Número do Ensaio | Fase | Status | Participantes | Principais Achados |
|---------|------|------|------|---------|
| [NCT04368559](https://clinicaltrials.gov/study/NCT04368559) | Phase 3 | Concluído | 602 | Rezafungina intravenosa vs. regime antimicrobiano padrão na prevenção de doenças fúngicas invasivas em transplante alogênico de medula/sangue (estudo ReSPECT). O posaconazol não é o fármaco em investigação; no máximo participa como comparador ou profilaxia de base. Não fornece evidência direta para pneumocistose. |

---

## Evidências da Literatura

| PMID | Ano | Tipo | Periódico | Principais Achados |
|------|-----|------|------|---------|
| [41232547](https://pubmed.ncbi.nlm.nih.gov/41232547/) | 2026 | Revisão | The Lancet Infectious Diseases | Recomendações da Sociedade Britânica de Micologia Médica (atualização 2025) para o diagnóstico de doenças fúngicas graves. |
| [41362140](https://pubmed.ncbi.nlm.nih.gov/41362140/) | 2025 | Revisão | Zhonghua Jie He He Hu Xi Za Zhi | Diretrizes chinesas (edição 2025) para diagnóstico e manejo de doenças fúngicas pulmonares invasivas. |
| [26901377](https://pubmed.ncbi.nlm.nih.gov/26901377/) | 2016 | Revisão | Swiss Medical Weekly | Panorama de candidíase invasiva, aspergilose, criptococose e pneumonia por *Pneumocystis*; cita a redução de infecções fúngicas com a profilaxia com posaconazol em pacientes hemato-oncológicos de alto risco. |
| [21973267](https://pubmed.ncbi.nlm.nih.gov/21973267/) | 2011 | Revisão | Clinical Pharmacokinetics | Penetração de antifúngicos e outros anti-infecciosos no líquido de revestimento epitelial pulmonar. |
| [35596686](https://pubmed.ncbi.nlm.nih.gov/35596686/) | 2022 | Coorte | Transplant Infectious Disease | Complicações infecciosas na doença enxerto contra hospedeiro aguda após transplante de fígado. |

Nenhum desses trabalhos demonstra eficácia do posaconazol contra a pneumocistose.

---

<!-- review:begin br-lt-20261225-posaconazole-1 -->

## Ensaios clínicos registrados no Brasil

Esta tabela lista os ensaios clínicos intervencionais registrados no ClinicalTrials.gov que indicam Posaconazole como intervenção estudada e que têm pelo menos um centro de pesquisa no Brasil. Ela não é a mesma coisa que a seção “Evidências de Ensaios Clínicos” desta página: aquela seção trata dos ensaios das indicações previstas pelo modelo, sem filtro de país, enquanto esta tabela responde se o medicamento tem ensaios registrados no Brasil. Os títulos dos ensaios e os nomes dos centros são transcritos do registro e não foram traduzidos. O registro de um ensaio não é evidência de que o medicamento funcione para aquela indicação e não altera o nível de evidência nem a recomendação desta página.

| Número de registro | Título do ensaio | Fase | Situação | Participantes | Centro de pesquisa no Brasil | Período |
|------|------|------|------|------|------|------|
| [NCT07261150](https://clinicaltrials.gov/study/NCT07261150) | Histoplasmosis Induction and Consolidation Therapy Factorial Randomized Clinical Trial (Histo-FACT) | Phase 3 | Not Yet Recruiting | 664 | Universidade Federal de Ciências da Saúde de Porto Alegre | 2027-01-01 – 2030-12-31 |
| [NCT02714504](https://clinicaltrials.gov/study/NCT02714504) | Anti-mold Azole in the Prophylaxis for Invasive Fusariosis | N/A | Completed | 239 | Federal University of Rio de Janeiro | 2008-08 – 2014-12 |

Fonte: ClinicalTrials.gov (filtro AREA[LocationCountry]Brazil AND AREA[StudyType]INTERVENTIONAL); 2 registros encontrados, 2 exibidos, em ordem de fase e número de participantes. Consultado em 2026-12-25.

<!-- review:end br-lt-20261225-posaconazole-1 -->

## Informações de Comercialização no Brasil

<!-- licenses:begin -->

| Registro | Produto | Empresa detentora | Situação |
|------|------|------|------|
| 101710196 | NOXAFIL | MERCK SHARP & DOHME FARMACEUTICA LTDA. | Ativo |
| 166140011 | NOXAFIL | SCHERING-PLOUGH PRODUTOS FARMACÊUTICOS LTDA | Cancelado |

<!-- licenses:end -->

---

<!-- review:begin br-lf-20261225-posaconazole-1 -->

## Resumo dos fatos dos registros no Brasil

Esta tabela é gerada pelo programa a partir dos dados abertos de medicamentos da ANVISA usados neste relatório. Os dados de Posaconazole têm 2 registros: 1 vigente(s) e 1 cancelado(s). Os números da tabela contam apenas os registros vigentes, e o texto da coluna de itens é transcrito da ANVISA, sem tradução.

| Categoria | Item (como consta na ANVISA) | Registros vigentes |
|------|------|------|
| Classe terapêutica | ANTIMICOTICOS SISTEMICOS | 1 |
| Categoria regulatória | Novo | 1 |
| Composição | Monofármaco | 1 |
| Empresa detentora | 03560974000118 - MERCK SHARP & DOHME FARMACEUTICA LTDA. | 1 |

Fonte: dados abertos de medicamentos da ANVISA, conforme os dados usados neste relatório; contagem sobre 1 registro vigente. O programa recalcula esta tabela sempre que os dados de registro mudam. Consultado em 2026-12-25.

<!-- review:end br-lf-20261225-posaconazole-1 -->

## Considerações de Segurança

- **Interações Medicamentosas**: foram identificadas 269 interações. Entre as de nível **maior** estão loperamida, triamcinolona e budesonida. Entre as de nível **moderado** estão famotidina, ranitidina, omeprazol, rabeprazol, cimetidina, claritromicina, aprepitanto, dexametasona, hidrocortisona, betametasona, bisacodil, picossulfato, polietilenoglicol e saxagliptina.

Para advertências e contraindicações, consulte a bula.

---

## Conclusão e Próximos Passos

**Decisão: Hold**

**Justificativa:**
- A pontuação do modelo é muito alta, mas o mecanismo do azol não se aplica ao *Pneumocystis* (ausência de ergosterol), não há ensaio clínico com posaconazol para essa indicação e a literatura é apenas geral. O nível de evidência é L4.

<!-- review:begin br-lic-20261106-posaconazole-2 -->

> **Correção de verificação (2026-11-06)**: Texto original: “O nível de evidência é L4, e o único registro brasileiro está cancelado.” Removido: a afirmação de que os registros estariam cancelados, vencidos ou inválidos não correspondia aos dados de registro (dados abertos de medicamentos da ANVISA, em 2026-11-06). Os números atualizados de registros estão no resumo rápido e nas informações de comercialização. Fonte: [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv).

<!-- review:end br-lic-20261106-posaconazole-2 -->

**Para prosseguir, é necessário:**
- Dados de mecanismo de ação confirmados em fonte primária (DrugBank).
- Estudos pré-clínicos ou clínicos que avaliem diretamente o posaconazol contra *Pneumocystis*, incluindo comparação com sulfametoxazol-trimetoprima.
- Bula da ANVISA com advertências e contraindicações, hoje ausentes e que impedem a triagem de segurança.
- Esclarecimento da situação regulatória e das formas farmacêuticas disponíveis.

<!-- review:begin br-lic-20261031-posaconazole-1 -->

> **Correção de verificação (2026-10-31)**: Texto original: “Esclarecimento da situação regulatória (registro cancelado) e das formas farmacêuticas disponíveis.” Removido: a afirmação de que os registros estariam cancelados, vencidos ou inválidos não correspondia aos dados de registro (dados abertos de medicamentos da ANVISA, em 2026-10-31). Os números atualizados de registros estão no resumo rápido e nas informações de comercialização. Fonte: [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv).

<!-- review:end br-lic-20261031-posaconazole-1 -->

<!-- review:begin log -->

## Registro de verificação

Abaixo está o registro de verificação desta página: afirmações conferidas com os dados oficiais de registro (dados abertos de medicamentos da ANVISA). As correções se limitam a fatos básicos; as previsões do modelo, os níveis de evidência e as conclusões não foram reescritos.

| Data da verificação | Item | Ação | Fonte |
|------|------|------|------|
| 2026-10-31 | Removido: “(registro cancelado)” | Corrigido (revisado em 2026-11-24; versão anterior guardada no registro) | [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-11-06 | Removido: “e o único registro brasileiro está cancelado” | Corrigido (revisado em 2026-11-24; versão anterior guardada no registro) | [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-12-25 | Resumo dos fatos dos registros da ANVISA no Brasil (contagem sobre 1 registro vigente) | Seção com fontes acrescentada | [ANVISA — dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-12-25 | Ensaios registrados no Brasil: 2 (selecionados no ClinicalTrials.gov pelo país do centro de pesquisa) | Seção com fontes acrescentada | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Aviso de isenção de responsabilidade

Este conteúdo é apenas para fins de pesquisa e não constitui aconselhamento médico.
É necessária validação clínica antes de qualquer aplicação clínica.

---


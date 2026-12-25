---
layout: default
title: Levofloxacina
parent: Apenas Predição do Modelo (L5)
nav_order: 411
evidence_level: L5
indication_count: 9
drugbank_id: DB01137
monitor_inn: "Levofloxacin"
predicted_indications: ["punctate epithelial keratoconjunctivitis", "polyclonal hyperviscosity syndrome", "hyperamylasemia", "congenital analbuminemia", "blood group incompatibility", "premalignant hematological system disease", "monoclonal gammopathy", "hematological disease associated with an acquired peripheral neuropathy", "congenital hematological disorder"]
last_modified_at: 2026-11-24
description: "Levofloxacina: nova indicação prevista, Ceratoconjuntivite epitelial puntiforme (punctate epithelial keratoconjunctivitis) (nível de evidência L5). No Brasil, registros na ANVISA: 78 (ativos: 38)"
---

# Levofloxacina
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

## Levofloxacina: Ceratoconjuntivite epitelial puntiforme (punctate epithelial keratoconjunctivitis)
{: .text-alpha }

## Resumo em Uma Frase

Levofloxacina é um antibacteriano da classe das fluoroquinolonas, de uso amplo em infecções bacterianas.
O modelo TxGNN prevê que pode ser eficaz para **Ceratoconjuntivite epitelial puntiforme (punctate epithelial keratoconjunctivitis)**,
mas a previsão conta apenas com **0 ensaios clínicos** e **1 publicação** (um relato de surto de ceratoconjuntivite por microsporídios, que não avalia o tratamento com levofloxacina).

## Visão Geral Rápida

| Item | Conteúdo |
|------|------|
| Indicação Original | Não consta nos dados locais |
| Nova Indicação Prevista | Ceratoconjuntivite epitelial puntiforme (punctate epithelial keratoconjunctivitis) |
| Pontuação de Previsão TxGNN | 0.9992 |
| Nível de Evidência | L5 |
| Situação no Mercado Brasileiro | Comercializado (registros ativos: 38 de 78) |
| Número de Registros | 78 (ativos: 38) |
| Decisão Recomendada | Hold |

## Por que Esta Previsão é Razoável?

Segundo as seções “Mechanism of Action” e “Microbiology” da bula aprovada pela FDA dos EUA (Prescribing Information) para Levofloxacina (tradução não oficial): “A levofloxacina é um membro da classe das fluoroquinolonas de agentes antibacterianos. […] A levofloxacina é o isômero L do racemato ofloxacina, um agente antimicrobiano quinolônico. A atividade antibacteriana da ofloxacina reside principalmente no isômero L. O mecanismo de ação da levofloxacina e de outros antimicrobianos fluoroquinolônicos envolve a inibição da topoisomerase IV e da DNA girase bacterianas (ambas topoisomerases do tipo II), enzimas necessárias para a replicação, transcrição, reparo e recombinação do DNA.” Texto original em inglês: "Levofloxacin is a member of the fluoroquinolone class of antibacterial agents. […] Levofloxacin is the L-isomer of the racemate, ofloxacin, a quinolone antimicrobial agent. The antibacterial activity of ofloxacin resides primarily in the L-isomer. The mechanism of action of levofloxacin and other fluoroquinolone antimicrobials involves inhibition of bacterial topoisomerase IV and DNA gyrase (both of which are type II topoisomerases), enzymes required for DNA replication, transcription, repair and recombination." ([DailyMed: levofloxacin prescribing information, PD-Rx Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=814450ae-439e-4a5d-8c60-9b21b6f14be5), versão de 2026-11-05; acessado em 2026-11-19). Segundo informações conhecidas, a levofloxacina pertence à classe das fluoroquinolonas, que atuam inibindo a DNA girase e a topoisomerase IV bacterianas, e tem amplo espectro antibacteriano.

A ligação com a ceratoconjuntivite epitelial puntiforme é indireta. O único artigo recuperado descreve um surto de ceratoconjuntivite por microsporídios, organismos eucarióticos relacionados aos fungos, que não são alvo das fluoroquinolonas. Portanto, o mecanismo não sustenta de forma convincente a aplicação nessa doença.

A pontuação alta do modelo provavelmente reflete proximidade em rede com termos de infecção ocular, e não um efeito terapêutico demonstrado. Como nenhum estudo citado avalia diretamente o tratamento desta doença com levofloxacina, o nível de evidência é L5.

## Evidências de Ensaios Clínicos

Atualmente não há ensaios clínicos relacionados registrados.

## Evidências da Literatura

| PMID | Ano | Tipo | Periódico | Principais Achados |
|------|-----|------|------|---------|
| [30055152](https://pubmed.ncbi.nlm.nih.gov/30055152/) | 2018 | Série de casos / relato de surto | American Journal of Ophthalmology | Relato de surto de ceratoconjuntivite microsporidiana associada à contaminação da água de piscinas em Taiwan; não avalia a levofloxacina como tratamento |

<!-- review:begin br-lt-20261225-levofloxacina-1 -->

## Ensaios clínicos registrados no Brasil

Esta tabela lista os ensaios clínicos intervencionais registrados no ClinicalTrials.gov que indicam Levofloxacina como intervenção estudada e que têm pelo menos um centro de pesquisa no Brasil. Ela não é a mesma coisa que a seção “Evidências de Ensaios Clínicos” desta página: aquela seção trata dos ensaios das indicações previstas pelo modelo, sem filtro de país, enquanto esta tabela responde se o medicamento tem ensaios registrados no Brasil. Os títulos dos ensaios e os nomes dos centros são transcritos do registro e não foram traduzidos. O registro de um ensaio não é evidência de que o medicamento funcione para aquela indicação e não altera o nível de evidência nem a recomendação desta página.

| Número de registro | Título do ensaio | Fase | Situação | Participantes | Centro de pesquisa no Brasil | Período |
|------|------|------|------|------|------|------|
| [NCT06498414](https://clinicaltrials.gov/study/NCT06498414) | Shorter and Safer Treatment Regimens for Latent TB | Phase 2/3 | Recruiting | 1800 | Manaus | 2025-06-10 – 2029-06-01 |
| [NCT01345929](https://clinicaltrials.gov/study/NCT01345929) | Study Comparing the Safety and Efficacy of Intravenous CXA-201 and Intravenous Levofloxacin in Complicated Urinary Tract Infection, Including Pyelonep… | Phase 3 | Completed | 558 | Belo Horizonte · Porto Alegre · Joinville e mais 4 | 2011-06-20 – 2013-09-04 |
| [NCT00644449](https://clinicaltrials.gov/study/NCT00644449) | A Multicenter, Randomized, Double-Blind, Double-Dummy Trial of Azithromycin SR Compared With Levofloxacin for the Treatment of Acute Symptoms of Chron… | Phase 3 | Completed | 551 | Pfizer Investigational Site | 2003-01 – 2004-03 |
| [NCT02166476](https://clinicaltrials.gov/study/NCT02166476) | Efficacy/Safety of Meropenem-Vaborbactam Compared to Piperacillin-Tazobactam in Adults With cUTI and AP | Phase 3 | Completed | 550 | São José do Rio Preto · Belo Horizonte · Campinas e mais 2 | 2014-11-20 – 2016-04-28 |
| [NCT00396084](https://clinicaltrials.gov/study/NCT00396084) | Early Bactericidal Activity of Linezolid, Gatifloxacin, Levofloxacin, Isoniazid (INH) and Moxifloxacin in HIV Negative Adults With Initial Episodes of… | Phase 1/2 | Completed | 70 | Universidade Federal do Espirito Santo - Duke Hubert-Yeargan Center | 2004-02-10 – 2007-12-28 |

Fonte: ClinicalTrials.gov (filtro AREA[LocationCountry]Brazil AND AREA[StudyType]INTERVENTIONAL); 5 registros encontrados, 5 exibidos, em ordem de fase e número de participantes. Consultado em 2026-12-25.

<!-- review:end br-lt-20261225-levofloxacina-1 -->

## Informações de Comercialização no Brasil

Os registros reunidos não trazem texto de indicação aprovada nem forma farmacêutica. A tabela lista os principais registros válidos de medicamentos com levofloxacina isolada.

<!-- licenses:begin -->

| Registro | Produto | Empresa detentora | Situação |
|------|------|------|------|
| 100430671 | TAMIRAM | EUROFARMA LABORATORIOS S.A. | Ativo |
| 100431111 | TAMIRAM | EUROFARMA LABORATORIOS S.A. | Ativo |
| 100431176 | LEVOFLOXACINO HEMIIDRATADO | EUROFARMA LABORATORIOS S.A. | Ativo |
| 100431201 | LEVOFLOXACINO HEMIIDRATADO | EUROFARMA LABORATORIOS S.A. | Ativo |
| 100431262 | LEVOFLOXACINO HEMI-HIDRATADO | EUROFARMA LABORATORIOS S.A. | Ativo |
| 100431417 | TAVOK | EUROFARMA LABORATORIOS S.A. | Ativo |
| 100431420 | TAVOK | EUROFARMA LABORATORIOS S.A. | Ativo |
| 100431551 | TAMIRAM | EUROFARMA LABORATORIOS S.A. | Ativo |
| 100470434 | LEVOFLOXACINO | SANDOZ DO BRASIL INDÚSTRIA FARMACÊUTICA LTDA | Ativo |
| 101180149 | LEVOXIN | APSEN FARMACEUTICA S/A | Ativo |
| 101180617 | LEVOXIN | APSEN FARMACEUTICA S/A | Ativo |
| 102350757 | LEVOFLOXACINO | EMS S/A | Ativo |
| 102980303 | LEVOTAC | CRISTÁLIA PRODUTOS QUÍMICOS FARMACÊUTICOS LTDA. | Ativo |
| 102980589 | LEVOTAC | CRISTÁLIA PRODUTOS QUÍMICOS FARMACÊUTICOS LTDA. | Ativo |
| 103110129 | LEVOFLOXACINO | HALEX ISTAR INDÚSTRIA FARMACÊUTICA SA | Ativo |
| 103110147 | LEVAFLOX | HALEX ISTAR INDÚSTRIA FARMACÊUTICA SA | Ativo |
| 103110153 | LEVOFLOXACINO HEMI-HIDRATADO | HALEX ISTAR INDÚSTRIA FARMACÊUTICA SA | Ativo |
| 103700660 | LEVOFLOXACINO | LABORATÓRIO TEUTO BRASILEIRO S/A | Ativo |
| 103720251 | ALEVO | SUPERA FARMA LABORATÓRIOS S.A | Ativo |
| 103720270 | ALEVO | SUPERA FARMA LABORATÓRIOS S.A | Ativo |
| 104810097 | LEVOFLOXACINO | 1FARMA INDUSTRIA FARMACEUTICA LTDA | Ativo |
| 105350206 | LEVOFLOXACINO | LABORATÓRIO GLOBO SA | Ativo |
| 105730126 | PYLORIPAC RETRAT | ACHÉ LABORATÓRIOS FARMACÊUTICOS S.A | Ativo |
| 105730453 | LIVEPAX | ACHÉ LABORATÓRIOS FARMACÊUTICOS S.A | Ativo |
| 105730656 | LEVOFLOXACINO | ACHÉ LABORATÓRIOS FARMACÊUTICOS S.A | Ativo |
| 105830948 | LEVOFLOXACINO HEMI-HIDRATADO | GERMED FARMACEUTICA LTDA | Ativo |
| 112363316 | LEVAQUIN | JANSSEN-CILAG FARMACÊUTICA LTDA | Ativo |
| 123520086 | LEVOFLOXACINO | RANBAXY FARMACÊUTICA LTDA | Ativo |
| 125680260 | LEVOFLOXACINO | PRATI DONADUZZI & CIA LTDA | Ativo |
| 135690728 | TAVAFLOX | EMS SIGMA PHARMA LTDA | Ativo |

A tabela mostra até 30 registros (os ativos primeiro), de 78 registros nos dados. A lista completa está na consulta de medicamentos da ANVISA (https://consultas.anvisa.gov.br/#/medicamentos/).

<!-- licenses:end -->

<!-- review:begin br-lic-20261124b-levofloxacina-1 -->

> **Correção de verificação (2026-11-24)**: Texto original: “; a lista acima considera apenas os de ingrediente único.” Corrigido conforme os dados abertos de medicamentos da ANVISA: a tabela desta seção inclui todos os registros do medicamento (de princípio ativo único e em associação, válidos e cancelados), e não só os descritos na frase. Fonte: [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv).

<!-- review:end br-lic-20261124b-levofloxacina-1 -->

Há registros válidos de levofloxacina isolada e também de combinações.

<!-- review:begin br-lf-20261225-levofloxacina-1 -->

## Resumo dos fatos dos registros no Brasil

Esta tabela é gerada pelo programa a partir dos dados abertos de medicamentos da ANVISA usados neste relatório. Os dados de Levofloxacina têm 78 registros: 38 vigente(s) e 40 cancelado(s). Os números da tabela contam apenas os registros vigentes, e o texto da coluna de itens é transcrito da ANVISA, sem tradução.

| Categoria | Item (como consta na ANVISA) | Registros vigentes |
|------|------|------|
| Classe terapêutica | ANTIBIOTICOS SISTEMICOS SIMPLES | 37 |
| Classe terapêutica | ANTIACIDOS E ANTIULCEROSOS ASSOCIADOS | 1 |
| Categoria regulatória | Genérico | 20 |
| Categoria regulatória | Similar | 14 |
| Categoria regulatória | Novo | 4 |
| Composição | Monofármaco | 30 |
| Composição | Associação | 8 |
| Empresa detentora | 61190096000192 - EUROFARMA LABORATORIOS S.A. | 8 |
| Empresa detentora | 01571702000198 - HALEX ISTAR INDÚSTRIA FARMACÊUTICA SA | 3 |
| Empresa detentora | 60659463002992 - ACHÉ LABORATÓRIOS FARMACÊUTICOS S.A | 3 |
| Empresa detentora | 62462015000129 - APSEN FARMACEUTICA S/A | 2 |
| Empresa detentora | 44734671000151 - CRISTÁLIA PRODUTOS QUÍMICOS FARMACÊUTICOS LTDA. | 2 |
| Empresa detentora | mais 16 itens | 20 |

Fonte: dados abertos de medicamentos da ANVISA, conforme os dados usados neste relatório; contagem sobre 38 registros vigentes. O programa recalcula esta tabela sempre que os dados de registro mudam. Consultado em 2026-12-25.

<!-- review:end br-lf-20261225-levofloxacina-1 -->

## Considerações de Segurança

Consulte a bula para informações de segurança.

## Conclusão e Próximos Passos

**Decisão: Hold**

**Justificativa:**
- Nenhum ensaio clínico e nenhuma publicação avaliam a levofloxacina na ceratoconjuntivite epitelial puntiforme; o único artigo recuperado trata de uma infecção por microsporídios, não coberta pelo espectro da fluoroquinolona. A previsão é puramente computacional.

**Para prosseguir, é necessário:**
- Estudos clínicos ou pré-clínicos que avaliem diretamente a levofloxacina nesta doença, incluindo a definição da etiologia visada (bacteriana, viral ou outra)
- Dados de mecanismo de ação e de via de administração (por exemplo, formulação oftálmica)
- Revisão das advertências e contraindicações na bula registrada na ANVISA

<!-- review:begin log -->

## Registro de verificação

Abaixo está o registro de verificação desta página: afirmações conferidas com os dados oficiais de registro (dados abertos de medicamentos da ANVISA). As correções se limitam a fatos básicos; as previsões do modelo, os níveis de evidência e as conclusões não foram reescritos. A frase que dizia não haver dados sobre o mecanismo de ação foi substituída por um trecho da bula oficial ou da base de dados citada (com tradução não oficial).

| Data da verificação | Item | Ação | Fonte |
|------|------|------|------|
| 2026-11-06 | Removido: “No entanto, os detalhes individuais de cada registro (número de registro ANVISA, nome comercial, forma farmacêutica e texto de indicação apr” | Não aparece mais após a regeneração do relatório (2026-11-16: o relatório foi regenerado em novembro de 2026 e não contém mais esta afirmação; antes: Corrigido (revisado em 2026-11-12; versão anterior guardada no registro)) | [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-11-12 | Registros: 4 → 78 (38 válidos) | Não aparece mais após a regeneração do relatório (2026-11-16: o relatório foi regenerado em novembro de 2026 e não contém mais esta afirmação; antes: Corrigido) | [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-11-12 | Registros: 4 → 78 (38 válidos) | Não aparece mais após a regeneração do relatório (2026-11-16: o relatório foi regenerado em novembro de 2026 e não contém mais esta afirmação; antes: Corrigido) | [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-11-19 | Frase “não há dados sobre o mecanismo de ação” substituída por trecho da bula dos EUA | Frase sobre a falta de dados do mecanismo de ação substituída por um trecho com fonte | [DailyMed: levofloxacin prescribing information, PD-Rx Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=814450ae-439e-4a5d-8c60-9b21b6f14be5) |
| 2026-11-24 | “; a lista acima considera apenas os de ingrediente único.” → “.” | Corrigido | [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-12-25 | Resumo dos fatos dos registros da ANVISA no Brasil (contagem sobre 38 registros vigentes) | Seção com fontes acrescentada | [ANVISA — dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-12-25 | Ensaios registrados no Brasil: 5 (selecionados no ClinicalTrials.gov pelo país do centro de pesquisa) | Seção com fontes acrescentada | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Aviso de isenção de responsabilidade

Este conteúdo é apenas para fins de pesquisa e não constitui aconselhamento médico.
É necessária validação clínica antes de qualquer aplicação clínica.

---


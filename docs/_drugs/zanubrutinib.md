---
layout: default
title: Zanubrutinib
parent: Apenas Predição do Modelo (L5)
nav_order: 679
evidence_level: L5
indication_count: 6
last_modified_at: 2026-11-24
description: "Zanubrutinib: nova indicação prevista, Leucemia Mieloide (Myeloid Leukemia) (nível de evidência L5). Indicação original: Antineoplásico"
monitor_inn: "zanubrutinib"
predicted_indications: ["myeloid leukemia", "vertebral anomalies and variable endocrine and T-cell dysfunction", "ganglioneuroblastoma (disease)", "retroperitoneal neoplasm", "Ewing sarcoma", "neuroblastoma"]
---

# Zanubrutinib
{: .fs-9 }

Nível de evidência: **L5** | Indicações previstas: **6** 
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

## Zanubrutinibe: Do tratamento antineoplásico à leucemia mieloide
{: .text-alpha }

## Resumo em Uma Frase

Zanubrutinibe (nome comercial BRUKINSA) é um inibidor seletivo da tirosina quinase de Bruton (BTK), registrado na ANVISA com a indicação genérica de "antineoplásico".
O modelo TxGNN prevê que pode ser eficaz para **Leucemia Mieloide (Myeloid Leukemia)**, mas há apenas **1 ensaio clínico** (Fase 1, de relevância indireta e baixa) e **10 publicações**, quase todas sobre doenças linfoides e não mieloides, de modo que a previsão permanece essencialmente computacional.

## Visão Geral Rápida

| Item | Conteúdo |
|------|------|
| Indicação Original | Antineoplásico |
| Nova Indicação Prevista | Leucemia Mieloide (Myeloid Leukemia) |
| Pontuação de Previsão TxGNN | 0,9965 |
| Nível de Evidência | L5 |
| Situação no Mercado Brasileiro | Comercializado (registros ativos: 1 de 2) |
| Número de Registros | 2 (ativos: 1) |
| Decisão Recomendada | Hold |

## Por que Esta Previsão é Razoável?

Segundo a seção “Mechanism of Action” da bula aprovada pela FDA dos EUA (Prescribing Information) para Zanubrutinib (tradução não oficial): “O zanubrutinibe é um inibidor de molécula pequena da tirosina quinase de Bruton (BTK). O zanubrutinibe forma uma ligação covalente com um resíduo de cisteína no sítio ativo da BTK, levando à inibição da atividade da BTK. A BTK é uma molécula sinalizadora das vias do receptor de antígeno de células B (BCR) e dos receptores de citocinas.” Texto original em inglês: "Zanubrutinib is a small-molecule inhibitor of Bruton's tyrosine kinase (BTK). Zanubrutinib forms a covalent bond with a cysteine residue in the BTK active site, leading to inhibition of BTK activity. BTK is a signaling molecule of the B-cell antigen receptor (BCR) and cytokine receptor pathways." ([DailyMed: Brukinsa (zanubrutinib) prescribing information, BeOne Medicines USA, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=3e08fe23-d70e-424c-bc51-1222e320f902), versão de 2026-09-04; acessado em 2026-11-19). Segundo informações conhecidas, o zanubrutinibe é um inibidor de BTK de nova geração, com maior seletividade do que ibrutinibe e acalabrutinibe. A sinalização de BTK é central em neoplasias de células B, como leucemia linfocítica crônica/linfoma linfocítico de pequenas células (LLC/LLPC), macroglobulinemia de Waldenström e linfoma de células do manto.

A relação com a nova indicação é indireta. Sabe-se que a BTK é expressa em algumas células mieloides e pode contribuir para sinais de sobrevivência na leucemia mieloide aguda. No entanto, toda a literatura disponível trata de neoplasias linfoides (sobretudo LLC/LLPC), e não de leucemia mieloide.

A pontuação elevada do TxGNN (0,9965) provavelmente reflete a proximidade na rede de conhecimento com leucemias em geral, e não uma biologia específica da linhagem mieloide. Não há evidência clínica de zanubrutinibe em leucemia mieloide nos dados compilados.

## Evidências de Ensaios Clínicos

| Número do Ensaio | Fase | Status | Participantes | Principais Achados |
|---------|------|------|------|---------|
| [NCT05665530](https://clinicaltrials.gov/study/NCT05665530) | Phase 1 | Concluído | 86 | Escalonamento de dose do PRT2527 (inibidor de CDK9), isolado ou combinado com zanubrutinibe ou venetoclax, em neoplasias hematológicas recidivadas/refratárias. Avalia segurança, tolerabilidade e dose recomendada de Fase 2. O zanubrutinibe não é o agente principal em estudo; relevância baixa e indireta. |

## Evidências da Literatura

| PMID | Ano | Tipo | Periódico | Principais Achados |
|------|-----|------|------|---------|
| [39647999](https://pubmed.ncbi.nlm.nih.gov/39647999/) | 2025 | RCT | J Clin Oncol | SEQUOIA (Fase 3): zanubrutinibe vs. bendamustina + rituximabe em LLC/LLPC sem tratamento prévio, com seguimento mediano de 5 anos |
| [36400069](https://pubmed.ncbi.nlm.nih.gov/36400069/) | 2023 | Coorte (Fase 2, braço único) | Lancet Haematol | Zanubrutinibe em neoplasias de células B previamente tratadas, com intolerância a outros inibidores de BTK |
| [40334067](https://pubmed.ncbi.nlm.nih.gov/40334067/) | 2025 | Coorte | Blood Adv | Resultados atualizados: boa tolerabilidade e eficácia em LLC/LLPC intolerantes a ibrutinibe/acalabrutinibe |
| [40829104](https://pubmed.ncbi.nlm.nih.gov/40829104/) | 2026 | Coorte | Blood Adv | Análise combinada de estudos clínicos em LLC/LLPC com del(17p) e/ou mutação de TP53 (N = 301) |
| [34959482](https://pubmed.ncbi.nlm.nih.gov/34959482/) | 2021 | Revisão | Pharmaceutics | Papel dos inibidores de tirosina quinase em leucemias crônicas (LMC e LLC) |
| [36402930](https://pubmed.ncbi.nlm.nih.gov/36402930/) | 2023 | Revisão | Leukemia | Manejo da macroglobulinemia de Waldenström com inibidores de BTK |
| [37150651](https://pubmed.ncbi.nlm.nih.gov/37150651/) | 2023 | Revisão | Clin Lymphoma Myeloma Leuk | Reativação do vírus da hepatite B em pacientes que recebem inibidores de BTK |
| [42192981](https://pubmed.ncbi.nlm.nih.gov/42192981/) | 2026 | Revisão | Cancers | Paradoxo imunológico dos inibidores de BTK na LLC: hipogamaglobulinemia e risco de infecção |
| [38288815](https://pubmed.ncbi.nlm.nih.gov/38288815/) | 2024 | Revisão | Anticancer Agents Med Chem | Metodologia de síntese de antineoplásicos aprovados pela FDA (2018-2021); não é evidência de eficácia |
| [36325357](https://pubmed.ncbi.nlm.nih.gov/36325357/) | 2022 | Relato de caso | Front Immunol | Caso raro de macroglobulinemia de Waldenström coexistente com leucemia linfoblástica aguda B |

Observação: nenhuma publicação trata especificamente de leucemia mieloide. Os estudos sólidos referem-se a neoplasias linfoides.

<!-- review:begin br-lt-20261225-zanubrutinib-1 -->

## Ensaios clínicos registrados no Brasil

Esta tabela lista os ensaios clínicos intervencionais registrados no ClinicalTrials.gov que indicam Zanubrutinib como intervenção estudada e que têm pelo menos um centro de pesquisa no Brasil. Ela não é a mesma coisa que a seção “Evidências de Ensaios Clínicos” desta página: aquela seção trata dos ensaios das indicações previstas pelo modelo, sem filtro de país, enquanto esta tabela responde se o medicamento tem ensaios registrados no Brasil. Os títulos dos ensaios e os nomes dos centros são transcritos do registro e não foram traduzidos. O registro de um ensaio não é evidência de que o medicamento funcione para aquela indicação e não altera o nível de evidência nem a recomendação desta página.

| Número de registro | Título do ensaio | Fase | Situação | Participantes | Centro de pesquisa no Brasil | Período |
|------|------|------|------|------|------|------|
| [NCT05100862](https://clinicaltrials.gov/study/NCT05100862) | A Study of Zanubrutinib Plus Anti-CD20 Versus Lenalidomide Plus Rituximab in Participants With Relapsed/Refractory Follicular or Marginal Zone Lymphom… | Phase 3 | Active Not Recruiting | 799 | Hospital de Amor Barretos · Clinica de Oncologia Reichow · Unesp Faculdade de Medicina Da Universidade Estadual Paulista Campus Botucatu e mais 19 | 2022-03-10 – 2030-06 |
| [NCT06073821](https://clinicaltrials.gov/study/NCT06073821) | Study of Sonrotoclax (BGB-11417) Plus Zanubrutinib (BGB-3111) Compared With Venetoclax Plus Obinutuzumab in Participants With Chronic Lymphocytic Leuk… | Phase 3 | Active Not Recruiting | 652 | Unesp Faculdade de Medicina Da Universidade Estadual Paulista Campus Botucatu · Hospital Erasto Gaertner · Centro Gaucho Integrado de Oncologia Hospital Mae de Deus e mais 3 | 2023-11-11 – 2032-12 |
| [NCT04662255](https://clinicaltrials.gov/study/NCT04662255) | Study of BTK Inhibitor LOXO-305 Versus Approved BTK Inhibitor Drugs in Patients With Mantle Cell Lymphoma (MCL) | Phase 3 | Active Not Recruiting | 500 | Hospital São Lucas Copacabana · Hospital Beneficência Portuguesa de São Paulo · Centro de Oncologia e Hematologia do Ceará LTDA e mais 13 | 2021-04-08 – 2030-06 |
| [NCT07277231](https://clinicaltrials.gov/study/NCT07277231) | A Study to Investigate Sonrotoclax (BGB-11417) Plus Zanubrutinib (BGB-3111) Compared With Venetoclax Plus Acalabrutinib in Adults With Previously Untr… | Phase 3 | Recruiting | 500 | Instituto Dor de Pesquisa E Ensino Distrito Federal · Centro Gaucho Integrado de Oncologia Hospital Mae de Deus · Ensino E Terapia de Inovacao Clinica Amo Etica e mais 2 | 2026-01-22 – 2031-11 |
| [NCT06742996](https://clinicaltrials.gov/study/NCT06742996) | A Study to Investigate the Efficacy and Safety of Sonrotoclax Plus Zanubrutinib Compared With Placebo Plus Zanubrutinib in Adults With Relapsed/Refrac… | Phase 3 | Recruiting | 300 | Fundacao Pio Xii Hospital de Amor de Barretos · Hospital Felicio Rocho · Universidade de Campinas Centro de Hematologia E Hemoterapia e mais 7 | 2025-03-05 – 2032-03-30 |
| [NCT05707377](https://clinicaltrials.gov/study/NCT05707377) | A Study to Examine the Efficacy and Safety of Zanubrutinib Given to Adults With Primary Membranous Nephropathy | Phase 2/3 | Active Not Recruiting | 178 | Instituto Pro Renal Brasil | 2023-04-17 – 2027-10 |
| [NCT06697184](https://clinicaltrials.gov/study/NCT06697184) | A Study to Investigate the Safety of Novel Dose Ramp-up Schedule(s) When Initiating Sonrotoclax in Participants Treated for Blood Cancers. | Phase 1/2 | Recruiting | 258 | Hospital Erasto Gaertner · Hcfmusp Pesquisa Clinica Do Servico de Hematologia E Terapia Celular · Hospital Santa Rita de Cassia Afecc | 2025-01-23 – 2032-11-30 |
| [NCT06637501](https://clinicaltrials.gov/study/NCT06637501) | A Study to Investigate Sonrotoclax Combined With Zanubrutinib Versus Zanubrutinib Alone in Participants With Previously Untreated Chronic Lymphocytic… | Phase 2 | Active Not Recruiting | 94 | Centro de Pesquisas Oncologicas Cepon · Hospital de Clinicas de Porto Alegre · Instituto Dor de Pesquisa E Ensino Sao Paulo e mais 1 | 2024-11-14 – 2029-09 |
| [NCT06634589](https://clinicaltrials.gov/study/NCT06634589) | A Study to Investigate Safety and Effectiveness of Tacabrutideg (BGB-16673) in Combination With Other Agents in Participants With Relapsed or Refracto… | Phase 1/2 | Recruiting | 80 | Hospital Sirio Libanes Brasilia · Ensino E Terapia de Inovacao Clinica Amo Etica · Fundacao Faculdade Regional de Medicina de Sao Jose Do Rio Preto e mais 1 | 2024-11-27 – 2029-12-02 |

Fonte: ClinicalTrials.gov (filtro AREA[LocationCountry]Brazil AND AREA[StudyType]INTERVENTIONAL); 9 registros encontrados, 9 exibidos, em ordem de fase e número de participantes. Consultado em 2026-12-25.

<!-- review:end br-lt-20261225-zanubrutinib-1 -->

## Informações de Comercialização no Brasil

<!-- licenses:begin -->

| Registro | Produto | Empresa detentora | Situação |
|------|------|------|------|
| 186420001 | BRUKINSA | BEONE MEDICINES BRASIL LTDA | Ativo |
| 122140116 | BRUKINSA | ADIUM S.A. | Cancelado |

<!-- licenses:end -->

## Citotoxicidade

| Item | Conteúdo |
|------|------|
| Classificação de Citotoxicidade | Terapia alvo (inibidor de BTK) |
| Risco de Mielossupressão | Consulte as advertências e precauções na bula |
| Classificação de Emetogenicidade | Consulte as advertências e precauções na bula |
| Itens de Monitoramento | Consulte as advertências e precauções na bula; em geral, hemograma completo com diferencial e função hepática e renal |
| Proteção no Manuseio | Consulte as advertências e precauções na bula |

<!-- review:begin br-lf-20261225-zanubrutinib-1 -->

## Resumo dos fatos dos registros no Brasil

Esta tabela é gerada pelo programa a partir dos dados abertos de medicamentos da ANVISA usados neste relatório. Os dados de Zanubrutinib têm 2 registros: 1 vigente(s) e 1 cancelado(s). Os números da tabela contam apenas os registros vigentes, e o texto da coluna de itens é transcrito da ANVISA, sem tradução.

| Categoria | Item (como consta na ANVISA) | Registros vigentes |
|------|------|------|
| Classe terapêutica | ANTINEOPLASICO | 1 |
| Categoria regulatória | Novo | 1 |
| Composição | Monofármaco | 1 |
| Empresa detentora | 30763301000308 - BEONE MEDICINES BRASIL LTDA | 1 |

Fonte: dados abertos de medicamentos da ANVISA, conforme os dados usados neste relatório; contagem sobre 1 registro vigente. O programa recalcula esta tabela sempre que os dados de registro mudam. Consultado em 2026-12-25.

<!-- review:end br-lf-20261225-zanubrutinib-1 -->

## Considerações de Segurança

- **Interações Medicamentosas**: foram identificadas 159 interações no total. Entre as listadas, as de gravidade **Major** incluem aprepitanto, ácido acetilsalicílico, dexametasona, claritromicina, cobicistate, deferasirox, deferiprona, samário (153Sm) lexidronam, ibritumomabe tiuxetana e tositumomabe (I-131). Entre as de gravidade **Moderada** estão cimetidina, metreleptina, miconazol, clotrimazol, dexfenfluramina, fenfluramina, fenilbutirato de glicerol, sibutramina, troglitazona e cloreto de estrôncio Sr-89.
- **Outras observações da literatura**: há relato de reativação do vírus da hepatite B com inibidores de BTK e de risco aumentado de infecções por hipogamaglobulinemia.

Para advertências e contraindicações, consulte a bula.

## Conclusão e Próximos Passos

**Decisão: Hold**

**Justificativa:**
- A previsão para leucemia mieloide não tem apoio clínico específico: o único ensaio é de Fase 1, com relevância indireta, e a literatura trata de neoplasias linfoides.

<!-- review:begin br-lic-20261106-zanubrutinib-2 -->

> **Correção de verificação (2026-11-06)**: Texto original: “A previsão para leucemia mieloide não tem apoio clínico específico: o único ensaio é de Fase 1, com relevância indireta, e a literatura trata de neoplasias linfoides. Além disso, o único registro brasileiro está cancelado.” Removido: a afirmação de que os registros estariam cancelados, vencidos ou inválidos não correspondia aos dados de registro (dados abertos de medicamentos da ANVISA, em 2026-11-06). Os números atualizados de registros estão no resumo rápido e nas informações de comercialização. Fonte: [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv).

<!-- review:end br-lic-20261106-zanubrutinib-2 -->

**Para prosseguir, é necessário:**
- Dados detalhados do mecanismo de ação e análise da dependência de BTK em modelos de leucemia mieloide (estudos pré-clínicos)
- Evidência clínica específica do zanubrutinibe em leucemia mieloide
- Bula da ANVISA com advertências e contraindicações, para a triagem de segurança
- Esclarecimento da situação regulatória no Brasil
- Avaliação das interações medicamentosas relevantes (inibidores/indutores de CYP3A, antiagregantes e anticoagulantes) em populações específicas

<!-- review:begin br-lic-20261031-zanubrutinib-1 -->

> **Correção de verificação (2026-10-31)**: Texto original: “Esclarecimento da situação regulatória no Brasil (registro cancelado)” Removido: a afirmação de que os registros estariam cancelados, vencidos ou inválidos não correspondia aos dados de registro (dados abertos de medicamentos da ANVISA, em 2026-10-31). Os números atualizados de registros estão no resumo rápido e nas informações de comercialização. Fonte: [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv).

<!-- review:end br-lic-20261031-zanubrutinib-1 -->

<!-- review:begin log -->

## Registro de verificação

Abaixo está o registro de verificação desta página: afirmações conferidas com os dados oficiais de registro (dados abertos de medicamentos da ANVISA). As correções se limitam a fatos básicos; as previsões do modelo, os níveis de evidência e as conclusões não foram reescritos. A frase que dizia não haver dados sobre o mecanismo de ação foi substituída por um trecho da bula oficial ou da base de dados citada (com tradução não oficial).

| Data da verificação | Item | Ação | Fonte |
|------|------|------|------|
| 2026-10-31 | Removido: “(registro cancelado)” | Corrigido (revisado em 2026-11-24; versão anterior guardada no registro) | [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-11-06 | Removido: “Além disso, o único registro brasileiro está cancelado” | Corrigido (revisado em 2026-11-24; versão anterior guardada no registro) | [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-11-19 | Frase “não há dados sobre o mecanismo de ação” substituída por trecho da bula dos EUA | Frase sobre a falta de dados do mecanismo de ação substituída por um trecho com fonte | [DailyMed: Brukinsa (zanubrutinib) prescribing information, BeOne Medicines USA, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=3e08fe23-d70e-424c-bc51-1222e320f902) |
| 2026-12-25 | Resumo dos fatos dos registros da ANVISA no Brasil (contagem sobre 1 registro vigente) | Seção com fontes acrescentada | [ANVISA — dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-12-25 | Ensaios registrados no Brasil: 9 (selecionados no ClinicalTrials.gov pelo país do centro de pesquisa) | Seção com fontes acrescentada | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Aviso de isenção de responsabilidade

Este conteúdo é apenas para fins de pesquisa e não constitui aconselhamento médico.
É necessária validação clínica antes de qualquer aplicação clínica.

---


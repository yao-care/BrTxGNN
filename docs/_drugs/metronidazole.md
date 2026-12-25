---
layout: default
title: Metronidazole
parent: Apenas Predição do Modelo (L5)
nav_order: 455
evidence_level: L5
indication_count: 10
last_modified_at: 2026-12-21
description: "Metronidazole: nova indicação prevista, Pneumocistose (Pneumocystosis) (nível de evidência L5). Indicação original: Amebicidas, giardicidas e tricomonicidas"
monitor_inn: "Metronidazole"
predicted_indications: ["pneumocystosis", "punctate epithelial keratoconjunctivitis", "ulcerative proctosigmoiditis", "nocardiosis", "postmenopausal atrophic vaginitis", "Cryptococcal meningitis", "papillary conjunctivitis", "myiasis", "cap polyposis", "ulceration of vulva"]
---

# Metronidazole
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

## Metronidazol: De antiprotozoário e antibacteriano para pneumocistose (previsão com evidência muito fraca)
{: .text-alpha }

## Resumo em Uma Frase

Metronidazol é um antimicrobiano nitroimidazólico, registrado no Brasil como amebicida, giardicida e tricomonicida, e também como antiinfeccioso e produto de ação em pele e mucosas.
O modelo TxGNN prevê que pode ser eficaz para **pneumocistose (Pneumocystosis)**, mas não há **nenhum ensaio clínico** e a literatura recuperada (**10 publicações**) é composta por revisões gerais e relatos de caso, sem demonstrar eficácia do fármaco contra *Pneumocystis*.

---

## Visão Geral Rápida

| Item | Conteúdo |
|------|------|
| Indicação Original | Amebicidas, giardicidas e tricomonicidas |
| Nova Indicação Prevista | Pneumocistose (Pneumocystosis) |
| Pontuação de Previsão TxGNN | 0,9999 |
| Nível de Evidência | L5 |
| Situação no Mercado Brasileiro | Comercializado (registros ativos: 43 de 143) |
| Número de Registros | 143 (ativos: 43) |
| Decisão Recomendada | Hold |

---

## Por que Esta Previsão é Razoável?

Segundo a seção “Mechanism of Action” da bula aprovada pela FDA dos EUA (Prescribing Information) para Metronidazole (tradução não oficial): “O metronidazol, um nitroimidazol, exerce efeitos antibacterianos em ambiente anaeróbio contra a maioria dos anaeróbios obrigatórios. Depois que o metronidazol entra no organismo por difusão passiva e é ativado no citoplasma das bactérias anaeróbias suscetíveis, ele é reduzido; esse processo inclui doadores intracelulares de transporte de elétrons, como a ferredoxina, e a transferência de um elétron para o grupo nitro do metronidazol, levando à formação de um radical livre nitroso de vida curta.” Texto original em inglês: "Metronidazole, a nitroimidazole, exerts antibacterial effects in an anaerobic environment against most obligate anaerobes. Once metronidazole enters the organism by passive diffusion and activated in the cytoplasm of susceptible anaerobic bacteria, it is reduced; this process includes intra-cellular electron transport donors such as ferredoxin and transfer of an electron to the nitro group of the metronidazole leading to formation of a short-lived nitroso free radical." ([DailyMed: metronidazole prescribing information, Hospira, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=49360d6f-c8b3-420e-af75-154cf7b05255), versão de 2026-11-02; acessado em 2026-11-19). Segundo informações conhecidas, o metronidazol atua sobre bactérias anaeróbias e protozoários por ativação redutora do seu grupo nitro, que gera metabólitos tóxicos para o DNA do microrganismo.

Neste caso, **a previsão é pouco razoável do ponto de vista mecanístico**. *Pneumocystis* é um fungo e não possui a via de nitrorredutases necessária para ativar o metronidazol. A pontuação alta do TxGNN provavelmente é um artefato de proximidade na rede de conhecimento (o fármaco e a doença aparecem frequentemente em contextos de infecções oportunistas e antiparasitários), e não um sinal biológico real. O tratamento padrão da pneumocistose é sulfametoxazol-trimetoprima.

Outras previsões do modelo têm respaldo mais plausível, embora ainda indireto: **proctossigmoidite ulcerativa**, **pôliposis em capuz (cap polyposis)** e **úlcera de vulva** (esta última, em geral associada à doença de Crohn vulvar ou amebíase cutânea). Ficam como hipóteses de pesquisa, não como a indicação principal avaliada aqui.

---

## Evidências de Ensaios Clínicos

Atualmente não há ensaios clínicos relacionados registrados.

---

## Evidências da Literatura

Prioridade para os tipos de estudo mais robustos; nenhum é RCT.

| PMID | Ano | Tipo | Periódico | Principais Achados |
|------|-----|------|------|---------|
| [1545596](https://pubmed.ncbi.nlm.nih.gov/1545596/) | 1992 | Revisão | Mayo Clinic Proceedings | Panorama geral dos antiparasitários; não demonstra eficácia do metronidazol contra *Pneumocystis* |
| [7355683](https://pubmed.ncbi.nlm.nih.gov/7355683/) | 1980 | Revisão | American Family Physician | Metronidazol indicado para colite amebiana, amebíase extraintestinal e tricomoníase; para pneumonia por *Pneumocystis*, o fármaco de escolha é trimetoprima-sulfametoxazol |
| [1782741](https://pubmed.ncbi.nlm.nih.gov/1782741/) | 1991 | Revisão | Clinical Pharmacokinetics | Justificativa farmacocinética da terapia antiprotozoária, sem evidência para pneumocistose |
| [2996829](https://pubmed.ncbi.nlm.nih.gov/2996829/) | 1985 | Revisão | Clinical Pharmacy | Revisão do tratamento de complicações infecciosas da AIDS; *P. carinii* é a mais comum |
| [26518395](https://pubmed.ncbi.nlm.nih.gov/26518395/) | 2015 | Revisão | Topics in Antiviral Medicine | Infecções oportunistas relacionadas ao HIV continuam relevantes; sem apoio ao metronidazol |
| [6771863](https://pubmed.ncbi.nlm.nih.gov/6771863/) | 1980 | Revisão | Reviews of Infectious Diseases | Crítica de ensaios de profilaxia antimicrobiana; não relacionada à indicação |
| [6282154](https://pubmed.ncbi.nlm.nih.gov/6282154/) | 1982 | Relato de caso | Am Rev Respir Dis | Pneumonia por *P. carinii* e citomegalovírus em adulto previamente tratado com metronidazol e tetraciclina; sem indício de benefício |
| [2338506](https://pubmed.ncbi.nlm.nih.gov/2338506/) | 1990 | Relato de caso | Kansenshogaku Zasshi | Paciente com amebíase tratado com metronidazol, depois com pneumocistose na evolução da AIDS |
| [16496064](https://pubmed.ncbi.nlm.nih.gov/16496064/) | 2005 | Relato de caso | J Formos Med Assoc | Perfuração de cólon por citomegalovírus e colite amebiana em paciente com AIDS |
| [42178576](https://pubmed.ncbi.nlm.nih.gov/42178576/) | 2026 | Relato de caso | J Med Case Reports | Abscesso cerebelar por *Streptococcus intermedius* como apresentação de sarcoidose; sem relação com a indicação prevista |

---

<!-- review:begin br-lt-20261225-metronidazole-1 -->

## Ensaios clínicos registrados no Brasil

Esta tabela lista os ensaios clínicos intervencionais registrados no ClinicalTrials.gov que indicam Metronidazole como intervenção estudada e que têm pelo menos um centro de pesquisa no Brasil. Ela não é a mesma coisa que a seção “Evidências de Ensaios Clínicos” desta página: aquela seção trata dos ensaios das indicações previstas pelo modelo, sem filtro de país, enquanto esta tabela responde se o medicamento tem ensaios registrados no Brasil. Os títulos dos ensaios e os nomes dos centros são transcritos do registro e não foram traduzidos. O registro de um ensaio não é evidência de que o medicamento funcione para aquela indicação e não altera o nível de evidência nem a recomendação desta página.

| Número de registro | Título do ensaio | Fase | Situação | Participantes | Centro de pesquisa no Brasil | Período |
|------|------|------|------|------|------|------|
| [NCT00195351](https://clinicaltrials.gov/study/NCT00195351) | Study Comparing Tigecycline Versus Ceftriaxone Sodium Plus Metronidazole in Complicated Intra-abdominal Infection | Phase 4 | Completed | 467 | Curitiba · São Paulo | 2005-09 – 2008-02 |
| [NCT02735395](https://clinicaltrials.gov/study/NCT02735395) | Dose and Duration of Metronidazole and Amoxicillin for Treatment of Chronic Periodontitis | Phase 4 | Unknown | 110 | Guarulhos University | 2011-07 – 2020-12 |
| [NCT01837199](https://clinicaltrials.gov/study/NCT01837199) | MTZ Plus AMX in the Treatment of Smokers and Non-smokers | Phase 4 | Completed | 64 | University of Guarulhos | 2011-07 |
| [NCT00376493](https://clinicaltrials.gov/study/NCT00376493) | Prolonged Treatment for Infected Abortion After Hospital Discharge. | Phase 4 | Terminated | 56 | Hospital de Clínicas de Porto Alegre | 2006-05 – 2007-12 |
| [NCT04580355](https://clinicaltrials.gov/study/NCT04580355) | Impact of Non-surgical Periodontal Therapy on Oral and Gut Microbiome | Phase 4 | Unknown | 30 | University of Campinas, UNICAMP | 2021-07 – 2022-10 |
| [NCT03733379](https://clinicaltrials.gov/study/NCT03733379) | Systemic Probiotics in the Periodontal Treatment | Phase 3 | Unknown | 176 | Federal University of Paraná · University of Guarulhos | 2018-11-05 – 2021-12-30 |
| [NCT02186145](https://clinicaltrials.gov/study/NCT02186145) | Efficacy and Safety Study of Metronidazole, Nystatin and Dexamethasone Combination Therapy in Bacterial and Fungal Vaginal Infections | Phase 3 | Unknown | 160 | Faculty of Medicine of ABC (FMABC) | 2016-01 – 2017-01 |
| [NCT02969928](https://clinicaltrials.gov/study/NCT02969928) | Two Different Antibiotic Agents to Treat Generalized Aggressive Periodontitis | Phase 2/3 | Completed | 46 | College of Dentistry - São José dos Campos, Sao Paulo State University | 2015-03 – 2016-12 |
| [NCT03132714](https://clinicaltrials.gov/study/NCT03132714) | Periodontal Debridement Associated With Systemic Antibiotics and Single/Repeated PDT to Treat Aggressive Periodontitis | Phase 2/3 | Completed | 46 | College of Dentistry - São José dos Campos, São Paulo State University | 2015-03 – 2016-10 |
| [NCT02394821](https://clinicaltrials.gov/study/NCT02394821) | Odor Management in Fungating Wounds Comparing Metronidazole and Polihexanide | Phase 3 | Completed | 24 | EEUSP | 2013-09 – 2015-09 |
| [NCT06793137](https://clinicaltrials.gov/study/NCT06793137) | Intestinal Microbiome Modulation With Antibiotics in the Neoadjuvant Treatment of Locally Advanced Rectal Cancer | Phase 2 | Recruiting | 100 | A.C Camargo Cancer Center | 2024-07-22 – 2026-04-30 |
| [NCT03217136](https://clinicaltrials.gov/study/NCT03217136) | MK-7625A Plus Metronidazole Versus Meropenem in Pediatric Participants With Complicated Intra-Abdominal Infection (cIAI) (MK-7625A-035) | Phase 2 | Completed | 94 | Hospital Pequeno Principe ( Site 0200) · Inst de Medicina Integral Professor Fernando Figueira- IMIP ( Site 0201) · Hospital Tacchini ( Site 0203) | 2018-04-03 – 2020-03-16 |

Fonte: ClinicalTrials.gov (filtro AREA[LocationCountry]Brazil AND AREA[StudyType]INTERVENTIONAL); 21 registros encontrados, 12 exibidos, em ordem de fase e número de participantes. Consultado em 2026-12-25.

<!-- review:end br-lt-20261225-metronidazole-1 -->

## Informações de Comercialização no Brasil

O medicamento está comercializado.

<!-- review:begin br-lic-20261106-metronidazole-2 -->

> **Correção de verificação (2026-11-06)**: Texto original: “Foram encontrados 20 registros válidos; o medicamento está comercializado.” Removido: o número ou a situação dos registros informado não correspondia aos dados de registro (dados abertos de medicamentos da ANVISA, em 2026-11-06). Os números atualizados de registros estão no resumo rápido e nas informações de comercialização. Fonte: [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv).

<!-- review:end br-lic-20261106-metronidazole-2 -->

<!-- licenses:begin -->

| Registro | Produto | Empresa detentora | Situação |
|------|------|------|------|
| 100410129 | ENDONIDAZOL | FRESENIUS KABI BRASIL LTDA | Ativo |
| 100410158 | METRONIDAZOL | FRESENIUS KABI BRASIL LTDA | Ativo |
| 100850107 | METRONACK | LABORATORIOS B. BRAUN S/A | Ativo |
| 103110119 | METRONIDAZOL | HALEX ISTAR INDÚSTRIA FARMACÊUTICA SA | Ativo |
| 103110148 | HIDAZOL | HALEX ISTAR INDÚSTRIA FARMACÊUTICA SA | Ativo |
| 103110154 | METRONIDAZOL | HALEX ISTAR INDÚSTRIA FARMACÊUTICA SA | Ativo |
| 103460020 | METRONIDAZOL | BEKER PRODUTOS FÁRMACO HOSPITALARES LTDA | Ativo |
| 103700007 | COLPATRIN | LABORATÓRIO TEUTO BRASILEIRO S/A | Ativo |
| 103700071 | HELMIZOL | LABORATÓRIO TEUTO BRASILEIRO S/A | Ativo |
| 103700664 | METRONIDAZOL + NISTATINA | LABORATÓRIO TEUTO BRASILEIRO S/A | Ativo |
| 103700714 | METRONIDAZOL | LABORATÓRIO TEUTO BRASILEIRO S/A | Ativo |
| 103870046 | METRONIDAZOL | HYPOFARMA - INSTITUTO DE HYPODERMIA E FARMÁCIA LTD | Ativo |
| 103900059 | COLPISTAR | FARMOQUÍMICA S/A | Ativo |
| 104910064 | METRONIDAZOL | JP INDUSTRIA FARMACEUTICA S/A | Ativo |
| 105710103 | FLAGIMAX | BELFAR LTDA | Ativo |
| 105710140 | METRONIDAZOL | BELFAR LTDA | Ativo |
| 106830115 | METRONIFLEX | BAXTER HOSPITALAR LTDA | Ativo |
| 107150089 | TRICOMAX | CAZI QUIMICA FARMACEUTICA INDUSTRIA E COMERCIO LTD | Ativo |
| 110360273 | FLAGYL | HEMAFARMA COM E IND FARMACEUTICA LTDA | Ativo |
| 110390103 | FURP-METRONIDAZOL | FUNDAÇÃO PARA O REMÉDIO POPULAR - FURP | Ativo |
| 110850014 | NIDAZOFARMA | FARMACE INDÚSTRIA QUÍMICO-FARMACÊUTICA CEARENSE LT | Ativo |
| 118190327 | METRONIDAZOL | MULTILAB INDUSTRIA E COMERCIO DE PRODUTOS FARMACEU | Ativo |
| 118190446 | MEFLAGIN | MULTILAB INDUSTRIA E COMERCIO DE PRODUTOS FARMACEU | Ativo |
| 125680043 | METRONIDAZOL | PRATI DONADUZZI & CIA LTDA | Ativo |
| 125680044 | METRONIDAZOL + NISTATINA | PRATI DONADUZZI & CIA LTDA | Ativo |
| 125680182 | METRONIDAZOL | PRATI DONADUZZI & CIA LTDA | Ativo |
| 129160007 | ROZEX | GALDERMA BRASIL LTDA | Ativo |
| 135640005 | GYNOTRAN | EXELTIS LABORATORIO FARMACEUTICO LTDA | Ativo |
| 135640013 | METRONIDAZOL + NITRATO DE MICONAZOL | EXELTIS LABORATORIO FARMACEUTICO LTDA | Ativo |
| 135640014 | GYNOGUARD | EXELTIS LABORATORIO FARMACEUTICO LTDA | Ativo |

A tabela mostra até 30 registros (os ativos primeiro), de 143 registros nos dados. A lista completa está na consulta de medicamentos da ANVISA (https://consultas.anvisa.gov.br/#/medicamentos/).

<!-- licenses:end -->

<!-- review:begin br-lic-20261124b-metronidazole-1 -->

> **Correção de verificação (2026-11-24)**: Texto original: “Listados os cinco principais:” Removido: a frase descrevia quantos registros a tabela antiga mostrava; a tabela de registros desta seção agora é gerada por programa a partir dos dados abertos de medicamentos da ANVISA (os ativos primeiro), e os números atualizados estão no resumo rápido. Fonte: [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv).

<!-- review:end br-lic-20261124b-metronidazole-1 -->

---

<!-- review:begin br-lf-20261225-metronidazole-1 -->

## Resumo dos fatos dos registros no Brasil

Esta tabela é gerada pelo programa a partir dos dados abertos de medicamentos da ANVISA usados neste relatório. Os dados de Metronidazole têm 143 registros: 43 vigente(s) e 100 cancelado(s). Os números da tabela contam apenas os registros vigentes, e o texto da coluna de itens é transcrito da ANVISA, sem tradução.

| Categoria | Item (como consta na ANVISA) | Registros vigentes |
|------|------|------|
| Classe terapêutica | AMEBICIDAS, GIARDICIDAS E TRICOMONICIDAS | 24 |
| Classe terapêutica | PRODUTOS GINECOLOGICOS ANTIINFECCIOSOS TOPICOS ASSOCIACAO MEDICAMENTOSA | 6 |
| Classe terapêutica | ANTIPARASITARIOS | 3 |
| Classe terapêutica | PRODS GINECOLOGICOS ANTINFECC TOPICOS ASSOC MEDICAMENTOSAS | 3 |
| Classe terapêutica | ANTINFECCIOSOS | 2 |
| Classe terapêutica | ANTINFECCIOSOS TOPICOS | 1 |
| Classe terapêutica | mais 4 itens | 4 |
| Categoria regulatória | Genérico | 22 |
| Categoria regulatória | Similar | 18 |
| Categoria regulatória | Novo | 3 |
| Composição | Monofármaco | 26 |
| Composição | Associação | 17 |
| Empresa detentora | 17159229000176 - LABORATÓRIO TEUTO BRASILEIRO S/A | 4 |
| Empresa detentora | 03485572000104 - GEOLAB INDÚSTRIA FARMACÊUTICA S/A | 4 |
| Empresa detentora | 01571702000198 - HALEX ISTAR INDÚSTRIA FARMACÊUTICA SA | 3 |
| Empresa detentora | 73856593000166 - PRATI DONADUZZI & CIA LTDA | 3 |
| Empresa detentora | 19136432000152 - EXELTIS LABORATORIO FARMACEUTICO LTDA | 3 |
| Empresa detentora | mais 20 itens | 26 |

Fonte: dados abertos de medicamentos da ANVISA, conforme os dados usados neste relatório; contagem sobre 43 registros vigentes. O programa recalcula esta tabela sempre que os dados de registro mudam. Consultado em 2026-12-25.

<!-- review:end br-lf-20261225-metronidazole-1 -->

## Considerações de Segurança

- **Contraindicações e condições de risco (base de conhecimento do TxGNN, não texto de bula):** insuficiência hepática e doença hepática, epilepsia e doenças cerebrais, doença renal, doenças hematológicas (neutropenia, agranulocitose, leucopenia), distúrbios de coagulação, neuropatia periférica e doenças do sistema nervoso periférico, doenças do nervo óptico e das vias visuais, insuficiência cardíaca congestiva, diabetes e cetoacidose diabética, gota, doença da vesícula biliar, dermatite, meningite não infecciosa, piureter e dependência/abuso de substâncias.
- **Interações Medicamentosas** (100 interações registradas; principais):
  - **Maior gravidade:** etanol (risco de reação tipo dissulfiram).
  - **Moderadas:** paclitaxel, adalimumabe, trastuzumabe entansina, etinilestradiol, estradiol, butalbital, amiodarona, celecoxibe, amobarbital, loperamida.
  - **Menores:** abiraterona, tramadol, famotidina, salbutamol, alfuzosina, amissulprida, amitriptilina, anagrelida, propofol.

Para advertências e contraindicações oficiais, consulte a bula.

---

## Conclusão e Próximos Passos

**Decisão: Hold**

**Justificativa:**
- Não há ensaios clínicos, a literatura é indireta e não sustenta eficácia contra *Pneumocystis*, e o mecanismo do metronidazol é incompatível com um fungo; a pontuação alta vem do modelo TxGNN (aprendizado profundo) e pode refletir semelhanças que o modelo aprendeu entre doenças relacionadas, não evidência biológica.

<!-- review:begin br-lic-20261106-metronidazole-3 -->

> **Correção de verificação (2026-11-06)**: Texto original: “Não há ensaios clínicos, a literatura é indireta e não sustenta eficácia contra *Pneumocystis*, e o mecanismo do metronidazol é incompatível com um fungo; a pontuação alta vem do modelo TxGNN (aprendizado profundo) e pode refletir semelhanças que o modelo aprendeu entre doenças relacionadas, não evidência biológica. Além disso, o medicamento está comercializado no Brasil, com 20 registros válidos.” Removido: o número ou a situação dos registros informado não correspondia aos dados de registro (dados abertos de medicamentos da ANVISA, em 2026-11-06). Os números atualizados de registros estão no resumo rápido e nas informações de comercialização. Fonte: [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv).

<!-- review:end br-lic-20261106-metronidazole-3 -->

**Para prosseguir, é necessário:**
- Obter dados de mecanismo de ação e das advertências e contraindicações da bula (ANVISA), hoje ausentes.
- Verificar se há atividade in vitro/in vivo contra *Pneumocystis* antes de qualquer avanço (hoje não há base para isso).
- Reorientar a avaliação para indicações com plausibilidade maior (pôliposis em capuz, proctossigmoidite ulcerativa, úlcera vulvar de Crohn/amebiana), que exigem revisão sistemática e estudos controlados.
- Esclarecer a situação regulatória e formas farmacêuticas disponíveis.

<!-- review:begin br-lic-20261031-metronidazole-1 -->

> **Correção de verificação (2026-10-31)**: Texto original: “Esclarecer a situação regulatória (registros cancelados) e formas farmacêuticas disponíveis.” Removido: a afirmação de que os registros estariam cancelados, vencidos ou inválidos não correspondia aos dados de registro (dados abertos de medicamentos da ANVISA, em 2026-10-31). Os números atualizados de registros estão no resumo rápido e nas informações de comercialização. Fonte: [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv).

<!-- review:end br-lic-20261031-metronidazole-1 -->

<!-- review:begin log -->

## Registro de verificação

Abaixo está o registro de verificação desta página: afirmações conferidas com os dados oficiais de registro (dados abertos de medicamentos da ANVISA). As correções se limitam a fatos básicos; as previsões do modelo, os níveis de evidência e as conclusões não foram reescritos. A frase que dizia não haver dados sobre o mecanismo de ação foi substituída por um trecho da bula oficial ou da base de dados citada (com tradução não oficial).

| Data da verificação | Item | Ação | Fonte |
|------|------|------|------|
| 2026-10-31 | Removido: “(registros cancelados)” | Corrigido (revisado em 2026-11-24; versão anterior guardada no registro) | [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-11-06 | Removido: “Foram encontrados 20 registros válidos; o” | Corrigido (revisado em 2026-11-24; versão anterior guardada no registro) | [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-11-06 | Removido: “Além disso, o medicamento está comercializado no Brasil, com 20 registros válidos” | Corrigido (revisado em 2026-11-24; versão anterior guardada no registro) | [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-11-19 | Frase “não há dados sobre o mecanismo de ação” substituída por trecho da bula dos EUA | Frase sobre a falta de dados do mecanismo de ação substituída por um trecho com fonte | [DailyMed: metronidazole prescribing information, Hospira, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=49360d6f-c8b3-420e-af75-154cf7b05255) |
| 2026-11-24 | Removido: “Listados os cinco principais:” | Corrigido | [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-12-25 | Resumo dos fatos dos registros da ANVISA no Brasil (contagem sobre 43 registros vigentes) | Seção com fontes acrescentada | [ANVISA — dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-12-25 | Ensaios registrados no Brasil: 12 (selecionados no ClinicalTrials.gov pelo país do centro de pesquisa) | Seção com fontes acrescentada | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Aviso de isenção de responsabilidade

Este conteúdo é apenas para fins de pesquisa e não constitui aconselhamento médico.
É necessária validação clínica antes de qualquer aplicação clínica.

---


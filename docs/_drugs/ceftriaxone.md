---
layout: default
title: Ceftriaxone
parent: Apenas Predição do Modelo (L5)
nav_order: 211
drugbank_id: DB01212
evidence_level: L5
indication_count: 5
monitor_inn: "Ceftriaxone"
predicted_indications: ["hyperamylasemia", "polyclonal hyperviscosity syndrome", "congenital analbuminemia", "blood group incompatibility", "chronic otitis media"]
last_modified_at: 2026-11-24
description: "Ceftriaxone: nova indicação prevista, hiperamilasemia (hyperamylasemia) (nível de evidência L5). No Brasil, registros na ANVISA: 54 (ativos: 15)"
---

# Ceftriaxone
{: .fs-9 }

Nível de evidência: **L5** | Indicações previstas: **5** 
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

## Ceftriaxone: hiperamilasemia (hyperamylasemia)
{: .text-alpha }

## Resumo em Uma Frase

Ceftriaxona é um antibiótico cefalosporínico injetável, comercializado no Brasil.
O modelo TxGNN prevê que pode ser útil para **hiperamilasemia (hyperamylasemia)**, mas não há nenhum ensaio clínico e a literatura compilada não estuda o fármaco como tratamento dessa condição, de modo que a previsão carece de apoio real.

## Visão Geral Rápida

| Item | Conteúdo |
|------|------|
| Indicação Original | Não consta nos dados locais |
| Nova Indicação Prevista | hiperamilasemia (hyperamylasemia) |
| Pontuação de Previsão TxGNN | 0.9939 |
| Nível de Evidência | L5 |
| Situação no Mercado Brasileiro | Comercializado (registros ativos: 15 de 54) |
| Número de Registros | 54 (ativos: 15) |
| Decisão Recomendada | Hold |

## Por que Esta Previsão é Razoável?

Segundo as seções “Mechanism of Action” e “Microbiology” da bula aprovada pela FDA dos EUA (Prescribing Information) para Ceftriaxone (tradução não oficial): “A ceftriaxona é um fármaco antibacteriano. […] A ceftriaxona é um agente bactericida que atua por inibição da síntese da parede celular bacteriana. A ceftriaxona tem atividade na presença de algumas betalactamases, tanto penicilinases quanto cefalosporinases, de bactérias Gram-negativas e Gram-positivas.” Texto original em inglês: "Ceftriaxone is an antibacterial drug. […] Ceftriaxone is a bactericidal agent that acts by inhibition of bacterial cell wall synthesis. Ceftriaxone has activity in the presence of some beta-lactamases, both penicillinases and cephalosporinases, of Gram-negative and Gram-positive bacteria." ([DailyMed: Ceftriaxone And Dextrose (ceftriaxone) prescribing information, B. Braun Medical Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=67153914-16bc-490d-82d7-638061618467), versão de 2022-01-13; acessado em 2026-11-19). Sabe-se que a ceftriaxona é uma cefalosporina de terceira geração, que atua inibindo a síntese da parede celular bacteriana.

Do ponto de vista mecanístico, **não há uma ligação plausível** com a hiperamilasemia. Trata-se de um achado laboratorial (elevação da amilase sérica), e não de uma doença com alvo antibiótico definido. A pontuação elevada do modelo provavelmente reflete proximidade na rede de relações, e não farmacologia.

Além disso, a ceftriaxona está associada a lama biliar e pseudolitíase, que podem causar pancreatite e elevar a amilase. Assim, o fármaco pode causar, e não tratar, esse achado.

## Evidências de Ensaios Clínicos

Atualmente não há ensaios clínicos relacionados registrados.

## Evidências da Literatura

Nenhuma publicação estuda diretamente a ceftriaxona como tratamento da hiperamilasemia. Os três trabalhos recuperados são apenas indiretos:

| PMID | Ano | Tipo | Periódico | Principais Achados |
|------|-----|------|------|---------|
| [10458061](https://pubmed.ncbi.nlm.nih.gov/10458061/) | 1999 | Estudo clínico | Bratislavske lekarske listy | Profilaxia com ceftriaxona 1 g em 30 pacientes após papilosfincterotomia endoscópica, comparada a 30 sem antibiótico; as bactérias biliares (Pseudomonas aeruginosa, E. coli) foram sensíveis ao fármaco. |
| [7522351](https://pubmed.ncbi.nlm.nih.gov/7522351/) | 1994 | Coorte | Southern Medical Journal | Elevação de amilase e lipase pancreáticas em pacientes com sangramento intracraniano, sem pancreatite; não envolve ceftriaxona como tratamento. |
| [36263834](https://pubmed.ncbi.nlm.nih.gov/36263834/) | 2023 | Relato de caso | Rev Esp Enferm Dig | Síndrome de Weil com sangramento gastrointestinal alto; sem relação terapêutica com a hiperamilasemia. |

<!-- review:begin br-lt-20261225-ceftriaxone-1 -->

## Ensaios clínicos registrados no Brasil

Esta tabela lista os ensaios clínicos intervencionais registrados no ClinicalTrials.gov que indicam Ceftriaxone como intervenção estudada e que têm pelo menos um centro de pesquisa no Brasil. Ela não é a mesma coisa que a seção “Evidências de Ensaios Clínicos” desta página: aquela seção trata dos ensaios das indicações previstas pelo modelo, sem filtro de país, enquanto esta tabela responde se o medicamento tem ensaios registrados no Brasil. Os títulos dos ensaios e os nomes dos centros são transcritos do registro e não foram traduzidos. O registro de um ensaio não é evidência de que o medicamento funcione para aquela indicação e não altera o nível de evidência nem a recomendação desta página.

| Número de registro | Título do ensaio | Fase | Situação | Participantes | Centro de pesquisa no Brasil | Período |
|------|------|------|------|------|------|------|
| [NCT00195351](https://clinicaltrials.gov/study/NCT00195351) | Study Comparing Tigecycline Versus Ceftriaxone Sodium Plus Metronidazole in Complicated Intra-abdominal Infection | Phase 4 | Completed | 467 | Curitiba · São Paulo | 2005-09 – 2008-02 |
| [NCT01166932](https://clinicaltrials.gov/study/NCT01166932) | Comparison Between Amoxycillin/Clavulanic Acid and Oxacillin/Ceftriaxone for Community Acquired-pneumonia | Phase 4 | Completed | 104 | Cristiane Franco Ribeiro | 2005-04 – 2009-04 |
| [NCT00621504](https://clinicaltrials.gov/study/NCT00621504) | Comparative Study of Ceftaroline vs. Ceftriaxone in Adult Subjects With Community-Acquired Pneumonia | Phase 3 | Completed | 606 | Investigational Site · Investigational Site 2 · Investigational Site 1 | 2008-01 – 2009-06 |

Fonte: ClinicalTrials.gov (filtro AREA[LocationCountry]Brazil AND AREA[StudyType]INTERVENTIONAL); 3 registros encontrados, 3 exibidos, em ordem de fase e número de participantes. Consultado em 2026-12-25.

<!-- review:end br-lt-20261225-ceftriaxone-1 -->

## Informações de Comercialização no Brasil

Há registros válidos de ceftriaxona de componente único. Principais registros listados:

<!-- licenses:begin -->

| Registro | Produto | Empresa detentora | Situação |
|------|------|------|------|
| 100430706 | CEFTRIAXONA DISSÓDICA HEMIEPTAIDRATADA | EUROFARMA LABORATORIOS S.A. | Ativo |
| 100430710 | CEFTRIAXONA DISSÓDICA HEMIEPTAIDRATADA | EUROFARMA LABORATORIOS S.A. | Ativo |
| 100431422 | TRIAXIN | EUROFARMA LABORATORIOS S.A. | Ativo |
| 100630003 | AMPLOSPEC | INSTITUTO BIOCHIMICO INDÚSTRIA FARMACÊUTICA LTDA | Ativo |
| 101000132 | ROCEFIN | PRODUTOS ROCHE QUÍMICOS E FARMACÊUTICOS S.A. | Ativo |
| 103700348 | TEUCEF | LABORATÓRIO TEUTO BRASILEIRO S/A | Ativo |
| 103700712 | CEFTRIAXONA DISSÓDICA | LABORATÓRIO TEUTO BRASILEIRO S/A | Ativo |
| 110110018 | CEFTRIAXONA DISSÓDICA HEMIEPTAIDRATADA | NEWCOM FARMACEUTICA LTDA. | Ativo |
| 110110046 | CEFTRIONA | NEWCOM FARMACEUTICA LTDA. | Ativo |
| 116370101 | TRIAXTON | BLAU FARMACÊUTICA S.A. | Ativo |
| 116370174 | CEFTRIAXONA DISSÓDICA | BLAU FARMACÊUTICA S.A. | Ativo |
| 116370179 | CEFTRIAXONA DISSÓDICA | BLAU FARMACÊUTICA S.A. | Ativo |
| 155620009 | KEFTRON | ANTIBIÓTICOS DO BRASIL LTDA | Ativo |
| 155620054 | CEFTRIAXONA DISSÓDICA HEMIEPTAIDRATADA | ANTIBIÓTICOS DO BRASIL LTDA | Ativo |
| 174200016 | CEFTRIAXONA SÓDICA | EUGIA PHARMA INDUSTRIA FARMACEUTICA LTDA | Ativo |
| 100410189 | CEFTRIONA | FRESENIUS KABI BRASIL LTDA | Cancelado |
| 100410211 | CEFTRIAXONA DISSÓDICA HEMIEPTAIDRATADA | FRESENIUS KABI BRASIL LTDA | Cancelado |
| 100410230 | CEFTRIAXONA DISSÓDICA HEMIEPTAIDRATADA | FRESENIUS KABI BRASIL LTDA | Cancelado |
| 100431011 | TRIAXIN | EUROFARMA LABORATORIOS S.A. | Cancelado |
| 100470438 | CEFTRIAXONA | SANDOZ DO BRASIL INDÚSTRIA FARMACÊUTICA LTDA | Cancelado |
| 100680879 | CEFTRIAXONA SÓDICA | NOVARTIS BIOCIENCIAS S.A | Cancelado |
| 102350350 | CEFTRIAX | EMS S/A | Cancelado |
| 102350450 | CEFTRIAXONA SODICA | EMS S/A | Cancelado |
| 102700088 | TRIAXTON | ARISTON INDS QUIMS FTCAS LTDA | Cancelado |
| 103110145 | CEFTRIAXONA DISSÓDICA | HALEX ISTAR INDÚSTRIA FARMACÊUTICA SA | Cancelado |
| 103920049 | TRAXON | VITAMEDIC INDUSTRIA FARMACEUTICA LTDA | Cancelado |
| 104080065 | CEFTRIAXONA | ROYTON QUÍMICA FARMACÊUTICA LTDA | Cancelado |
| 104650135 | NEOCEFTRIONA | LABORATÓRIO NEO QUÍMICA COMÉRCIO E INDÚSTRIA LTDA | Cancelado |
| 104650398 | CEFTRIAXONA SODICA | LABORATÓRIO NEO QUÍMICA COMÉRCIO E INDÚSTRIA LTDA | Cancelado |
| 104970178 | TRIOXINA | UNIÃO QUÍMICA FARMACÊUTICA NACIONAL S/A | Cancelado |

A tabela mostra até 30 registros (os ativos primeiro), de 54 registros nos dados. A lista completa está na consulta de medicamentos da ANVISA (https://consultas.anvisa.gov.br/#/medicamentos/).

<!-- licenses:end -->

<!-- review:begin br-lic-20261124b-ceftriaxone-1 -->

> **Correção de verificação (2026-11-24)**: Texto original: “A tabela mostra apenas 5 deles.” Removido: a frase descrevia quantos registros a tabela antiga mostrava; a tabela de registros desta seção agora é gerada por programa a partir dos dados abertos de medicamentos da ANVISA (os ativos primeiro), e os números atualizados estão no resumo rápido. Fonte: [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv).

<!-- review:end br-lic-20261124b-ceftriaxone-1 -->

Ao todo, há 54 registros, dos quais 15 estão válidos e 39 cancelados.

<!-- review:begin br-lf-20261225-ceftriaxone-1 -->

## Resumo dos fatos dos registros no Brasil

Esta tabela é gerada pelo programa a partir dos dados abertos de medicamentos da ANVISA usados neste relatório. Os dados de Ceftriaxone têm 54 registros: 15 vigente(s) e 39 cancelado(s). Os números da tabela contam apenas os registros vigentes, e o texto da coluna de itens é transcrito da ANVISA, sem tradução.

| Categoria | Item (como consta na ANVISA) | Registros vigentes |
|------|------|------|
| Classe terapêutica | CEFALOSPORINAS | 13 |
| Classe terapêutica | ANTIBIOTICOS SISTEMICOS SIMPLES | 2 |
| Categoria regulatória | Genérico | 8 |
| Categoria regulatória | Similar | 6 |
| Categoria regulatória | Novo | 1 |
| Composição | Monofármaco | 10 |
| Composição | Associação | 5 |
| Empresa detentora | 61190096000192 - EUROFARMA LABORATORIOS S.A. | 3 |
| Empresa detentora | 58430828000160 - BLAU FARMACÊUTICA S.A. | 3 |
| Empresa detentora | 17159229000176 - LABORATÓRIO TEUTO BRASILEIRO S/A | 2 |
| Empresa detentora | 59088333000167 - NEWCOM FARMACEUTICA LTDA. | 2 |
| Empresa detentora | 05439635000103 - ANTIBIÓTICOS DO BRASIL LTDA | 2 |
| Empresa detentora | mais 3 itens | 3 |

Fonte: dados abertos de medicamentos da ANVISA, conforme os dados usados neste relatório; contagem sobre 15 registros vigentes. O programa recalcula esta tabela sempre que os dados de registro mudam. Consultado em 2026-12-25.

<!-- review:end br-lf-20261225-ceftriaxone-1 -->

## Considerações de Segurança

- **Interações medicamentosas (gravidade maior):** cloreto de cálcio, glicoheptonato de cálcio e gliconato de cálcio.
- **Interações medicamentosas (gravidade moderada):** canamicina, neomicina, estreptomicina e ácido picossulfúrico.
- Foram identificadas 100 interações no total; as demais listadas têm gravidade não classificada.
- **Condições com relação de contraindicação nos dados compilados (não extraídas da bula):** doença hepática, doença da vesícula biliar, icterícia neonatal, colite por *Clostridium difficile*, enterocolite necrosante perinatal e anemia hemolítica.

Consulte a bula para advertências e contraindicações formais.

## Conclusão e Próximos Passos

**Decisão: Hold**

**Justificativa:**
- Não há ensaios clínicos nem estudos que avaliem a ceftriaxona como tratamento da hiperamilasemia, e não existe mecanismo plausível. Ainda há o risco de o fármaco elevar a amilase por lama biliar e pancreatite.

**Para prosseguir, é necessário:**
- Dados de mecanismo de ação e das advertências e contraindicações da bula da ANVISA.
- Estudos que demonstrem benefício em hiperamilasemia, o que hoje não tem sustentação.
- Avaliação do risco de lama biliar e pancreatite associado ao fármaco.

<!-- review:begin log -->

## Registro de verificação

Abaixo está o registro de verificação desta página: afirmações conferidas com os dados oficiais de registro (dados abertos de medicamentos da ANVISA). As correções se limitam a fatos básicos; as previsões do modelo, os níveis de evidência e as conclusões não foram reescritos. A frase que dizia não haver dados sobre o mecanismo de ação foi substituída por um trecho da bula oficial ou da base de dados citada (com tradução não oficial).

| Data da verificação | Item | Ação | Fonte |
|------|------|------|------|
| 2026-11-19 | Frase “não há dados sobre o mecanismo de ação” substituída por trecho da bula dos EUA | Frase sobre a falta de dados do mecanismo de ação substituída por um trecho com fonte | [DailyMed: Ceftriaxone And Dextrose (ceftriaxone) prescribing information, B. Braun Medical Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=67153914-16bc-490d-82d7-638061618467) |
| 2026-11-24 | Removido: “A tabela mostra apenas 5 deles.” | Corrigido | [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-12-25 | Resumo dos fatos dos registros da ANVISA no Brasil (contagem sobre 15 registros vigentes) | Seção com fontes acrescentada | [ANVISA — dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-12-25 | Ensaios registrados no Brasil: 3 (selecionados no ClinicalTrials.gov pelo país do centro de pesquisa) | Seção com fontes acrescentada | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Aviso de isenção de responsabilidade

Este conteúdo é apenas para fins de pesquisa e não constitui aconselhamento médico.
É necessária validação clínica antes de qualquer aplicação clínica.

---


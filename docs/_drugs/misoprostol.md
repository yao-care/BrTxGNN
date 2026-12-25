---
layout: default
title: Misoprostol
parent: Apenas Predição do Modelo (L5)
nav_order: 463
evidence_level: L5
indication_count: 2
last_modified_at: 2026-11-24
description: "Misoprostol: nova indicação prevista, Amenorreia (amenorrhea) (nível de evidência L5). Indicação original: Não disponível nos dados compilados"
monitor_inn: "MISOPROSTOL"
predicted_indications: ["amenorrhea (disease)", "atypical coarctation of aorta"]
---

# Misoprostol
{: .fs-9 }

Nível de evidência: **L5** | Indicações previstas: **2** 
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

## Misoprostol: Da indicação original não registrada à amenorreia
{: .text-alpha }

## Resumo em Uma Frase

Misoprostol é um análogo da prostaglandina E1 que induz contração uterina e amadurecimento do colo do útero. Não há indicação original registrada nos dados compilados para este relatório.
O modelo TxGNN prevê que pode ser eficaz para **amenorreia (amenorrhea)**, mas atualmente há **0 ensaios clínicos** e **7 publicações** relacionadas, nenhuma delas avaliando o tratamento da amenorreia em si (a maioria trata de aborto medicamentoso com mifepristona + misoprostol).

---

## Visão Geral Rápida

| Item | Conteúdo |
|------|------|
| Indicação Original | Não disponível nos dados compilados (nenhuma indicação registrada na ANVISA) |
| Nova Indicação Prevista | Amenorreia (amenorrhea) |
| Pontuação de Previsão TxGNN | 0,9964 |
| Nível de Evidência | L5 |
| Situação no Mercado Brasileiro | Comercializado (registros ativos: 1 de 2) |
| Número de Registros | 2 (ativos: 1) |
| Decisão Recomendada | Hold |

---

## Por que Esta Previsão é Razoável?

Segundo a seção “Mechanism of Action” da bula aprovada pela FDA dos EUA (Prescribing Information) para diclofenac sodium and misoprostol (associação que contém Misoprostol) (tradução não oficial): “Misoprostol O misoprostol é um análogo sintético da PGE1 com propriedades antissecretoras gástricas e protetoras da mucosa. O misoprostol pode aumentar a produção de bicarbonato e de muco, mas foi demonstrado que, em doses de 200 mcg ou mais, ele também é antissecretor.” Texto original em inglês: "Misoprostol Misoprostol is a synthetic PGE1 analog with gastric antisecretory and mucosal protective properties. Misoprostol can increase bicarbonate and mucus production, but it has been shown at doses 200 mcg and above that are also antisecretory." ([DailyMed: diclofenac sodium and misoprostol prescribing information, Mylan Pharmaceuticals Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=a7701e8c-4e16-4165-8b83-de2c08d5ded3), versão de 2026-08-31; acessado em 2026-11-19). Segundo informações conhecidas, o misoprostol é um análogo sintético da prostaglandina E1 que estimula contrações uterinas e promove o amadurecimento cervical.

Existe um elo plausível, porém indireto, com a amenorreia: o fármaco atua sobre o endométrio e o sangramento uterino, sendo usado na interrupção da gestação, na evacuação de restos ovulares e na indução de sangramento de privação. A gravidez e seu término estão ligados à interrupção do ciclo menstrual, o que pode explicar a associação captada pelo modelo.

É importante ressaltar que a literatura recuperada trata sobretudo de aborto medicamentoso (mifepristona + misoprostol), e **não** do tratamento da amenorreia. Nesses estudos, a amenorreia aparece apenas como critério de idade gestacional (por exemplo, "amenorreia ≤ 35 dias"). A pontuação elevada do TxGNN é uma previsão computacional, sem respaldo de dados clínicos diretos.

---

## Evidências de Ensaios Clínicos

Atualmente não há ensaios clínicos relacionados registrados.

---

## Evidências da Literatura

| PMID | Ano | Tipo | Periódico | Principais Achados |
|------|-----|------|------|---------|
| [27678099](https://pubmed.ncbi.nlm.nih.gov/27678099/) | 2017 | RCT | Reproductive Sciences | Mifepristona em baixa dose + misoprostol autoadministrado para aborto medicamentoso ultraprecoce (744 mulheres, amenorreia ≤35 dias); avaliação de eficácia, segurança e aceitabilidade |
| [25394644](https://pubmed.ncbi.nlm.nih.gov/25394644/) | 2015 | RCT (dose-ranging) | Reproductive Sciences | 2.500 mulheres com gravidez ultraprecoce receberam doses decrescentes de mifepristona (150 a 50 mg) seguidas de 200 µg de misoprostol oral; desfecho primário: aborto completo sem cirurgia |
| [26405260](https://pubmed.ncbi.nlm.nih.gov/26405260/) | 2015 | Coorte | Human Reproduction | Avaliação da viabilidade e eficácia de mifepristona em baixa dose + misoprostol antes da menstruação esperada para prevenir gravidez não planejada |
| [29974571](https://pubmed.ncbi.nlm.nih.gov/29974571/) | 2018 | Coorte | J Obstet Gynaecol Res | Segurança e eficácia de mifepristona em baixa dose + misoprostol autoadministrado para interrupção de gravidez precoce |
| [1486304](https://pubmed.ncbi.nlm.nih.gov/1486304/) | 1992 | Revisão | BMJ | Manejo medicamentoso de aborto retido e gestação anembrionária |
| [26001691](https://pubmed.ncbi.nlm.nih.gov/26001691/) | 2015 | Revisão | J Obstet Gynaecol Can | Ablação endometrial no manejo do sangramento uterino anormal (relação indireta com misoprostol) |
| [37113350](https://pubmed.ncbi.nlm.nih.gov/37113350/) | 2023 | Relato de caso | Cureus | Esteatose hepática aguda da gravidez: desafio diagnóstico (a amenorreia é citada apenas como sintoma de apresentação) |

---

<!-- review:begin br-lt-20261225-misoprostol-1 -->

## Ensaios clínicos registrados no Brasil

Esta tabela lista os ensaios clínicos intervencionais registrados no ClinicalTrials.gov que indicam Misoprostol como intervenção estudada e que têm pelo menos um centro de pesquisa no Brasil. Ela não é a mesma coisa que a seção “Evidências de Ensaios Clínicos” desta página: aquela seção trata dos ensaios das indicações previstas pelo modelo, sem filtro de país, enquanto esta tabela responde se o medicamento tem ensaios registrados no Brasil. Os títulos dos ensaios e os nomes dos centros são transcritos do registro e não foram traduzidos. O registro de um ensaio não é evidência de que o medicamento funcione para aquela indicação e não altera o nível de evidência nem a recomendação desta página.

| Número de registro | Título do ensaio | Fase | Situação | Participantes | Centro de pesquisa no Brasil | Período |
|------|------|------|------|------|------|------|
| [NCT02957305](https://clinicaltrials.gov/study/NCT02957305) | Misoprostol 400 µg Versus 200 µg for Cervical Ripening in 1st Trimester Miscarriage | Phase 4 | Completed | 211 | HCPA | 2016-12-21 – 2020-06-30 |
| [NCT01231126](https://clinicaltrials.gov/study/NCT01231126) | Evaluation the Blood Loss in Pregnancies With Misoprostol-induced Labour | Phase 4 | Completed | 161 | Maternidade-Escola Assis Chateaubriand | 2008-02 – 2009-01 |
| [NCT01406392](https://clinicaltrials.gov/study/NCT01406392) | Sublingual Misoprostol for Induction of Labor | Phase 4 | Completed | 150 | Instituto de Medicina Integral Professor Fernando Figueira (IMIP) | 2014-07-01 – 2016-11-30 |
| [NCT01754649](https://clinicaltrials.gov/study/NCT01754649) | Use of Misoprostol in Case of Insertion Failure of Intrauterine Contraceptives | Phase 4 | Completed | 102 | Family Planning Clinic, University of Campinas · University of Campinas | 2013-01 – 2014-12 |
| [NCT02522078](https://clinicaltrials.gov/study/NCT02522078) | Dry vs Wet Misoprostol for Cervical Dilation in First Trimester Abortion | Phase 4 | Completed | 46 | Hospital de Clínicas de Porto Alegre | 2015-08 – 2016-02 |
| [NCT03490617](https://clinicaltrials.gov/study/NCT03490617) | Misoprostol Prior to IUD Insertion in Nullipara | Phase 3 | Completed | 179 | Instituto de Medicina Integral Professor Fernando Figueira | 2009-07 – 2011-11 |
| [NCT04152317](https://clinicaltrials.gov/study/NCT04152317) | Dose Comparison of Misoprostol for Cervix Ripening Before Operative Hysteroscopy. | Phase 3 | Completed | 80 | Maria da Conceição Souto Maior | 2019-11-07 – 2020-09-12 |
| [NCT00992524](https://clinicaltrials.gov/study/NCT00992524) | Oral Titrated Misoprostol for Induction of Labour | N/A | Completed | 400 | Instituto de Medicina Integral Professor Fernando Figueira (IMIP) | 2009-11 – 2011-06 |
| [NCT01140971](https://clinicaltrials.gov/study/NCT01140971) | Foley Catheter Versus Vaginal Misoprostol for Cervical Ripening and Induction of Labor | N/A | Completed | 180 | MHVNCachoeirinha | 2006-01 – 2009-01 |

Fonte: ClinicalTrials.gov (filtro AREA[LocationCountry]Brazil AND AREA[StudyType]INTERVENTIONAL); 9 registros encontrados, 9 exibidos, em ordem de fase e número de participantes. Consultado em 2026-12-25.

<!-- review:end br-lt-20261225-misoprostol-1 -->

## Informações de Comercialização no Brasil

<!-- licenses:begin -->

| Registro | Produto | Empresa detentora | Situação |
|------|------|------|------|
| 115570044 | PROSTOKOS | INFAN INDUSTRIA QUIMICA FARMACEUTICA NACIONAL S/A | Ativo |
| 123890096 | CYTOTEC | PHARMACIA BRASIL LTDA | Cancelado |

<!-- licenses:end -->

<!-- review:begin br-lf-20261225-misoprostol-1 -->

## Resumo dos fatos dos registros no Brasil

Esta tabela é gerada pelo programa a partir dos dados abertos de medicamentos da ANVISA usados neste relatório. Os dados de Misoprostol têm 2 registros: 1 vigente(s) e 1 cancelado(s). Os números da tabela contam apenas os registros vigentes, e o texto da coluna de itens é transcrito da ANVISA, sem tradução.

| Categoria | Item (como consta na ANVISA) | Registros vigentes |
|------|------|------|
| Classe terapêutica | OUTROS PRODUTOS PARA USO EM GINECOLOGIA E OBSTETRICIA | 1 |
| Categoria regulatória | Novo | 1 |
| Composição | Monofármaco | 1 |
| Empresa detentora | 08939548000103 - INFAN INDUSTRIA QUIMICA FARMACEUTICA NACIONAL S/A | 1 |

Fonte: dados abertos de medicamentos da ANVISA, conforme os dados usados neste relatório; contagem sobre 1 registro vigente. O programa recalcula esta tabela sempre que os dados de registro mudam. Consultado em 2026-12-25.

<!-- review:end br-lf-20261225-misoprostol-1 -->

## Considerações de Segurança

- **Contraindicações segundo o grafo de conhecimento (TxGNN/PrimeKG, não derivadas de bula):** hipertensão, insuficiência e doenças hepáticas, doença da vesícula biliar, insuficiência cardíaca congestiva, doença inflamatória intestinal, asma (incluindo intrínseca e alérgica), dependência/abuso de substâncias, distúrbios da coagulação, AVC e doenças cerebrovasculares, infarto cerebral, infarto do miocárdio e trombose coronariana, hemoglobinopatias, anemias (incluindo macrocítica), lesão hepática induzida por fármacos, doenças cardiovasculares e cardíacas, úlcera péptica ativa e meningite não infecciosa.
- **Interações medicamentosas** (100 interações registradas; principais exemplos):
  - **Grave:** dinoprostona (tópica).
  - **Moderada:** óxido de magnésio, hidróxido de magnésio, carbonato de magnésio, magaldrato e quinapril.
  - **Leve:** citrato de sódio, hidróxido de alumínio, carbonato de cálcio, bicarbonato de sódio e naproxeno.
  - **Nível não classificado:** goserelina, ciclosporina, cianocobalamina, calcitriol, ácido fólico, pravastatina, valsartana, ramipril e lorazepam.
- **Gestação:** o misoprostol tem perfil uterotônico, com preocupações conhecidas de teratogenicidade e ruptura uterina na gravidez, o que é particularmente relevante para uma indicação ligada à saúde reprodutiva feminina.

Consulte a bula para informações adicionais de advertências e contraindicações.

---

## Conclusão e Próximos Passos

**Decisão: Hold**

**Justificativa:**
- Não há ensaios clínicos e a literatura disponível trata de aborto medicamentoso, não do tratamento da amenorreia. A pontuação do TxGNN (0,9964) é apenas uma previsão computacional.

<!-- review:begin br-lic-20261106-misoprostol-1 -->

> **Correção de verificação (2026-11-06)**: Texto original: “A pontuação do TxGNN (0,9964) é apenas uma previsão computacional, e o fármaco não possui registro ativo no Brasil nos dados compilados.” Removido: a afirmação de que os registros estariam cancelados, vencidos ou inválidos não correspondia aos dados de registro (dados abertos de medicamentos da ANVISA, em 2026-11-06). Os números atualizados de registros estão no resumo rápido e nas informações de comercialização. Fonte: [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv).

<!-- review:end br-lic-20261106-misoprostol-1 -->

**Para prosseguir, é necessário:**
- Obter e analisar a bula da ANVISA (advertências e contraindicações), etapa que bloqueia a triagem de segurança.
- Complementar os dados de mecanismo de ação (por exemplo, via DrugBank).
- Esclarecer a situação regulatória e as indicações aprovadas do misoprostol no Brasil.
- Buscar estudos que avaliem diretamente o misoprostol no tratamento da amenorreia (por exemplo, sangramento de privação), com análise de risco-benefício em mulheres em idade fértil.
- Avaliar a segunda previsão do modelo (coarctação atípica da aorta), que não tem ensaios nem literatura (nível L5) e para a qual o perfil de segurança do misoprostol desfavorece o uso; ela não deve avançar sem evidências novas.

<!-- review:begin log -->

## Registro de verificação

Abaixo está o registro de verificação desta página: afirmações conferidas com os dados oficiais de registro (dados abertos de medicamentos da ANVISA). As correções se limitam a fatos básicos; as previsões do modelo, os níveis de evidência e as conclusões não foram reescritos. A frase que dizia não haver dados sobre o mecanismo de ação foi substituída por um trecho da bula oficial ou da base de dados citada (com tradução não oficial).

| Data da verificação | Item | Ação | Fonte |
|------|------|------|------|
| 2026-11-06 | Removido: “e o fármaco não possui registro ativo no Brasil nos dados compilados” | Corrigido (revisado em 2026-11-24; versão anterior guardada no registro) | [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-11-19 | Frase “não há dados sobre o mecanismo de ação” substituída por trecho da bula dos EUA | Frase sobre a falta de dados do mecanismo de ação substituída por um trecho com fonte | [DailyMed: diclofenac sodium and misoprostol prescribing information, Mylan Pharmaceuticals Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=a7701e8c-4e16-4165-8b83-de2c08d5ded3) |
| 2026-12-25 | Resumo dos fatos dos registros da ANVISA no Brasil (contagem sobre 1 registro vigente) | Seção com fontes acrescentada | [ANVISA — dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-12-25 | Ensaios registrados no Brasil: 9 (selecionados no ClinicalTrials.gov pelo país do centro de pesquisa) | Seção com fontes acrescentada | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Aviso de isenção de responsabilidade

Este conteúdo é apenas para fins de pesquisa e não constitui aconselhamento médico.
É necessária validação clínica antes de qualquer aplicação clínica.

---


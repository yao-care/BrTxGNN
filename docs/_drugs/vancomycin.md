---
layout: default
title: Vancomycin
parent: Apenas Predição do Modelo (L5)
nav_order: 665
drugbank_id: DB00512
evidence_level: L5
indication_count: 10
last_modified_at: 2026-11-24
description: "Vancomycin: nova indicação prevista, Esclerodermia difusa (diffuse scleroderma) (nível de evidência L5). Indicação original: Antibióticos sistêmicos simples"
monitor_inn: "Vancomycin"
predicted_indications: ["diffuse scleroderma", "paratyphoid fever", "salmonellosis", "congenital analbuminemia", "polyclonal hyperviscosity syndrome", "hyperamylasemia", "typhoid fever", "blood group incompatibility", "streptococcal pneumonia", "premalignant hematological system disease"]
---

# Vancomycin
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

## Vancomicina: De antibiótico sistêmico para esclerodermia difusa
{: .text-alpha }

## Resumo em Uma Frase

A vancomicina é um antibiótico glicopeptídico, registrado no Brasil como "antibiótico sistêmico simples".
O modelo TxGNN prevê que ela pode ser eficaz para **esclerodermia difusa (diffuse scleroderma)**, mas **não há ensaios clínicos** e a única publicação encontrada é um relato de caso sobre erupção esfoliativa com sepse, sem relação com o tratamento da esclerodermia. A previsão parece ser um artefato do modelo.

## Visão Geral Rápida

| Item | Conteúdo |
|------|------|
| Indicação Original | Antibióticos sistêmicos simples |
| Nova Indicação Prevista | Esclerodermia difusa (diffuse scleroderma) |
| Pontuação de Previsão TxGNN | 0,9992 |
| Nível de Evidência | L5 |
| Situação no Mercado Brasileiro | Comercializado (registros ativos: 10 de 41) |
| Número de Registros | 41 (ativos: 10) |
| Decisão Recomendada | Hold |

## Por que Esta Previsão é Razoável?

Segundo as seções “Mechanism of Action” e “Microbiology” da bula aprovada pela FDA dos EUA (Prescribing Information) para Vancomycin (tradução não oficial): “A vancomicina é um fármaco antibacteriano. […] A ação bactericida da vancomicina resulta principalmente da inibição da biossíntese da parede celular. Além disso, a vancomicina altera a permeabilidade da membrana celular bacteriana e a síntese de RNA.” Texto original em inglês: "Vancomycin is an antibacterial drug. […] The bactericidal action of vancomycin results primarily from inhibition of cell-wall biosynthesis. In addition, vancomycin alters bacterial-cell-membrane permeability and RNA synthesis." ([DailyMed: Tyzavan (vancomycin) prescribing information, Hikma Pharmaceuticals USA Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=72e9c5e2-07cc-4a8b-ba64-b2e7619ea560), versão de 2026-08-19; acessado em 2026-11-19). Segundo informações conhecidas, a vancomicina é um antibiótico glicopeptídico que inibe a síntese da parede celular bacteriana, ligando-se às extremidades D-Ala-D-Ala dos precursores do peptideoglicano. Sua eficácia está estabelecida em infecções por bactérias Gram-positivas.

**Na prática, a previsão não se sustenta.** A esclerodermia difusa é uma doença autoimune e fibrótica, sem causa bacteriana, e não existe vínculo mecanístico plausível com um inibidor da síntese da parede celular bacteriana. A pontuação alta do TxGNN (0.9992) vem do modelo TxGNN (deep learning) e pode refletir semelhanças que o modelo aprendeu entre doenças relacionadas, não evidência biológica. O único artigo recuperado (relato de caso de erupção esfoliativa com sepse e eosinofilia, 2019) não trata de esclerodermia.

### Outras previsões avaliadas

Outras indicações previstas também foram analisadas e, em geral, carecem de fundamento:

- **Febre paratifoide, salmonelose e febre tifoide:** os agentes são bactérias Gram-negativas (Salmonella), intrinsecamente resistentes à vancomicina, que não atravessa a membrana externa. A literatura recuperada trata de vigilância de resistência e relatos de caso, sem evidência de eficácia.
- **Analbuminemia congênita, hiperamilasemia, síndrome de hiperviscosidade policlonal, incompatibilidade de grupo sanguíneo e doença hematológica pré-maligna:** não há vínculo mecanístico nem estudos.
- **Pneumonia estreptocócica:** é a única com mecanismo plausível (a vancomicina atua contra *Streptococcus pneumoniae*, incluindo cepas resistentes à penicilina), mas trata-se de uso antibacteriano já estabelecido, não de reposicionamento real. A literatura é composta por revisões e vigilância de resistência, sem ensaios registrados. Nível de evidência L4, classificada como "questão de pesquisa".

## Evidências de Ensaios Clínicos

Atualmente não há ensaios clínicos relacionados registrados.

## Evidências da Literatura

| PMID | Ano | Tipo | Periódico | Principais Achados |
|------|-----|------|------|---------|
| [31541072](https://pubmed.ncbi.nlm.nih.gov/31541072/) | 2019 | Relato de caso | The American Journal of Case Reports | Homem de 56 anos com erupção esfoliativa difusa, sepse e eosinofilia (investigação de eritrodermia). Não aborda tratamento de esclerodermia com vancomicina. |

<!-- review:begin br-lt-20261225-vancomycin-1 -->

## Ensaios clínicos registrados no Brasil

Esta tabela lista os ensaios clínicos intervencionais registrados no ClinicalTrials.gov que indicam Vancomycin como intervenção estudada e que têm pelo menos um centro de pesquisa no Brasil. Ela não é a mesma coisa que a seção “Evidências de Ensaios Clínicos” desta página: aquela seção trata dos ensaios das indicações previstas pelo modelo, sem filtro de país, enquanto esta tabela responde se o medicamento tem ensaios registrados no Brasil. Os títulos dos ensaios e os nomes dos centros são transcritos do registro e não foram traduzidos. O registro de um ensaio não é evidência de que o medicamento funcione para aquela indicação e não altera o nível de evidência nem a recomendação desta página.

| Número de registro | Título do ensaio | Fase | Situação | Participantes | Centro de pesquisa no Brasil | Período |
|------|------|------|------|------|------|------|
| [NCT00084266](https://clinicaltrials.gov/study/NCT00084266) | Nosocomial Pneumonia With Suspected Or Proven Methicillin-Resistant Staphylococcus Aureus (MRSA) | Phase 4 | Completed | 1225 | Pfizer Investigational Site | 2004-10 – 2010-03 |
| [NCT00087490](https://clinicaltrials.gov/study/NCT00087490) | Skin Structure Infections With Suspected or Proven Methicillin-Resistant Staphylococcus Aureus (MRSA) | Phase 4 | Completed | 1077 | Pfizer Investigational Site | 2004-10 – 2007-07 |
| [NCT03438214](https://clinicaltrials.gov/study/NCT03438214) | Effect of Intermittent Infusion Versus Continuous Infusion of Vancomycin on Kidney Failure in Critically Ill Patients | Phase 4 | Unknown | 222 | Faculty of Medicine University os São Paulo | 2018-04-28 – 2022-12-01 |
| [NCT01626560](https://clinicaltrials.gov/study/NCT01626560) | The Effects of Daptomycin and Cytokines Production in Comparison With Vancomycin | Phase 4 | Completed | 20 | Hospital Universitário Evangelico de Curitiba | 2012-07 – 2015-03 |
| [NCT01984684](https://clinicaltrials.gov/study/NCT01984684) | Delafloxacin vs Vancomycin and Aztreonam for the Treatment of Acute Bacterial Skin and Skin Structure Infections | Phase 3 | Completed | 850 | Melinta 303 Study Site | 2014-05 – 2016-01 |
| [NCT01499277](https://clinicaltrials.gov/study/NCT01499277) | Evaluation of Ceftaroline Fosamil Versus Vancomycin Plus Aztreonam in the Treatment of Patients With Skin Infections | Phase 3 | Completed | 802 | Research Site | 2012-05 – 2015-01 |
| [NCT03595553](https://clinicaltrials.gov/study/NCT03595553) | Comparison of Ridinilazole Versus Vancomycin Treatment for Clostridium Difficile Infection | Phase 3 | Completed | 759 | Unidade de Pesquisa - NCS - Hospital Felício Rocho · Hospital Vera Cruz · Santa Casa De Misericordia De Belo Horizonte e mais 5 | 2019-01-28 – 2021-11-17 |
| [NCT00424190](https://clinicaltrials.gov/study/NCT00424190) | Comparative Study of Ceftaroline vs. Vancomycin Plus Aztreonam in Adult Subjects With Complicated Skin Infections | Phase 3 | Completed | 698 | Investigational Site | 2007-02 – 2007-11 |
| [NCT00423657](https://clinicaltrials.gov/study/NCT00423657) | Comparative Study of Ceftaroline vs. Vancomycin Plus Aztreonam in Adult Subjects With Complicated Skin Infections | Phase 3 | Completed | 680 | Investigational Site | 2007-03 – 2007-12 |
| [NCT02814916](https://clinicaltrials.gov/study/NCT02814916) | Dalbavancin for the Treatment of Acute Bacterial Skin and Skin Structure Infections in Children, Known or Suspected to be Caused by Susceptible Gram-p… | Phase 3 | Completed | 199 | Duplicate_Hospital Pequeno Princípe /ID# 235629 · Duplicate_Irmandade Santa Casa de Misericórdia de Porto Alegre /ID# 235627 | 2017-03-30 – 2024-01-01 |
| [NCT00035425](https://clinicaltrials.gov/study/NCT00035425) | Treatment of Neutropenic Patients With Fever Who Are Suspected to Have A Gram Positive Infection | Phase 3 | Completed | 120 | Pfizer Investigational Site | 2001-11 – 2002-11 |
| [NCT02202135](https://clinicaltrials.gov/study/NCT02202135) | Evaluation of Ceftaroline Fosamil vs Vancomycin Plus Aztreonam in the Treatment of Patients With Skin Infections. | Phase 3 | Terminated | 4 | Research site | 2014-06 – 2015-01 |

Fonte: ClinicalTrials.gov (filtro AREA[LocationCountry]Brazil AND AREA[StudyType]INTERVENTIONAL); 13 registros encontrados, 12 exibidos, em ordem de fase e número de participantes. Consultado em 2026-12-25.

<!-- review:end br-lt-20261225-vancomycin-1 -->

## Informações de Comercialização no Brasil

O medicamento é comercializado no Brasil: há registros válidos e cancelados (números atualizados no resumo rápido).

<!-- review:begin br-lic-20261124b-vancomycin-1 -->

> **Correção de verificação (2026-11-24)**: Texto original: “os 10 registros estão válidos (10 de 10)” Corrigido conforme os dados abertos de medicamentos da ANVISA: o número ou a situação dos registros informado não correspondia aos dados; o texto não traz mais números fixos, e os números atualizados estão no resumo rápido e na tabela de registros desta página. Fonte: [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv).

<!-- review:end br-lic-20261124b-vancomycin-1 -->

<!-- licenses:begin -->

| Registro | Produto | Empresa detentora | Situação |
|------|------|------|------|
| 102980511 | VANK | CRISTÁLIA PRODUTOS QUÍMICOS FARMACÊUTICOS LTDA. | Ativo |
| 103700461 | CLORIDRATO DE VANCOMICINA | LABORATÓRIO TEUTO BRASILEIRO S/A | Ativo |
| 104970242 | VANCOTRAT | UNIÃO QUÍMICA FARMACÊUTICA NACIONAL S/A | Ativo |
| 110110010 | NOVAMICIN | NEWCOM FARMACEUTICA LTDA. | Ativo |
| 110110023 | CLORIDRATO DE VANCOMICINA | NEWCOM FARMACEUTICA LTDA. | Ativo |
| 116370092 | CLORIDRATO DE VANCOMICINA | BLAU FARMACÊUTICA S.A. | Ativo |
| 116370114 | VANCOSON | BLAU FARMACÊUTICA S.A. | Ativo |
| 116370183 | HICOVAN | BLAU FARMACÊUTICA S.A. | Ativo |
| 155620005 | VANCOCINA CP | ANTIBIÓTICOS DO BRASIL LTDA | Ativo |
| 155620041 | CLORIDRATO DE VANCOMICINA | ANTIBIÓTICOS DO BRASIL LTDA | Ativo |
| 100410188 | NOVAMICIN | FRESENIUS KABI BRASIL LTDA | Cancelado |
| 100410202 | CLORIDRATO DE VANCOMICINA | FRESENIUS KABI BRASIL LTDA | Cancelado |
| 100430579 | VANCOMICINA | EUROFARMA LABORATORIOS S.A. | Cancelado |
| 100430709 | CLORIDRATO DE VANCOMICINA | EUROFARMA LABORATORIOS S.A. | Cancelado |
| 100630157 | VANCOCID | INSTITUTO BIOCHIMICO INDÚSTRIA FARMACÊUTICA LTDA | Cancelado |
| 102700083 | VANCOSON | ARISTON INDS QUIMS FTCAS LTDA | Cancelado |
| 102700129 | CLORIDRATO DE VANCOMICINA | ARISTON INDS QUIMS FTCAS LTDA | Cancelado |
| 103110123 | HICOVAN | HALEX ISTAR INDÚSTRIA FARMACÊUTICA SA | Cancelado |
| 103110137 | HICOVAN | HALEX ISTAR INDÚSTRIA FARMACÊUTICA SA | Cancelado |
| 103460017 | CLORIDRATO DE VANCOMICINA | BEKER PRODUTOS FÁRMACO HOSPITALARES LTDA | Cancelado |
| 103700230 | VANCLOMIN | LABORATÓRIO TEUTO BRASILEIRO S/A | Cancelado |
| 104080039 | VANCOPLUS | ROYTON QUÍMICA FARMACÊUTICA LTDA | Cancelado |
| 105530211 | VANCOABBOTT | ABBOTT LABORATÓRIOS DO BRASIL LTDA | Cancelado |
| 106460132 | AMPLOBAC | LABORATORIO QUIMICO FARMACEUTICO BERGAMO LTDA | Cancelado |
| 108580168 | CLORIDRATO DE VANCOMICINA | PRODOTTI LABORATÓRIO FARMACÊUTICO LTDA. | Cancelado |
| 111020002 | EDICIN | INTERLAB FARMACÊUTICA LTDA | Cancelado |
| 112600013 | VANCOCINA CP | ELI LILLY DO BRASIL LTDA | Cancelado |
| 112830046 | VANCO - MAX | LABORATORIO ITAFARMA LTDA | Cancelado |
| 114020029 | NOVAMICIN | NOVAFARMA INDÚSTRIA FARMACÊUTICA LTDA | Cancelado |
| 114020090 | CLORIDRATO DE VANCOMICINA | NOVAFARMA INDÚSTRIA FARMACÊUTICA LTDA | Cancelado |

A tabela mostra até 30 registros (os ativos primeiro), de 41 registros nos dados. A lista completa está na consulta de medicamentos da ANVISA (https://consultas.anvisa.gov.br/#/medicamentos/).

<!-- licenses:end -->

<!-- review:begin br-lf-20261225-vancomycin-1 -->

## Resumo dos fatos dos registros no Brasil

Esta tabela é gerada pelo programa a partir dos dados abertos de medicamentos da ANVISA usados neste relatório. Os dados de Vancomycin têm 41 registros: 10 vigente(s) e 31 cancelado(s). Os números da tabela contam apenas os registros vigentes, e o texto da coluna de itens é transcrito da ANVISA, sem tradução.

| Categoria | Item (como consta na ANVISA) | Registros vigentes |
|------|------|------|
| Classe terapêutica | ANTIBIOTICOS SISTEMICOS SIMPLES | 9 |
| Categoria regulatória | Similar | 5 |
| Categoria regulatória | Genérico | 4 |
| Categoria regulatória | Novo | 1 |
| Composição | Monofármaco | 10 |
| Empresa detentora | 58430828000160 - BLAU FARMACÊUTICA S.A. | 3 |
| Empresa detentora | 59088333000167 - NEWCOM FARMACEUTICA LTDA. | 2 |
| Empresa detentora | 05439635000103 - ANTIBIÓTICOS DO BRASIL LTDA | 2 |
| Empresa detentora | 44734671000151 - CRISTÁLIA PRODUTOS QUÍMICOS FARMACÊUTICOS LTDA. | 1 |
| Empresa detentora | 17159229000176 - LABORATÓRIO TEUTO BRASILEIRO S/A | 1 |
| Empresa detentora | mais 1 itens | 1 |

Fonte: dados abertos de medicamentos da ANVISA, conforme os dados usados neste relatório; contagem sobre 10 registros vigentes. O programa recalcula esta tabela sempre que os dados de registro mudam. Consultado em 2026-12-25.

<!-- review:end br-lf-20261225-vancomycin-1 -->

## Considerações de Segurança

- **Contraindicações segundo o grafo de conhecimento (não é texto de bula):** doença renal, piureter, neutropenia, agranulocitose, distúrbio auditivo e doenças do sistema auditivo.
- **Interações medicamentosas:** foram identificadas 100 interações; entre as principais:
  - **Graves (Major):** imunoglobulina G humana intravenosa, imunoglobulina humana antitoxina botulínica A/B e vacina viva contra cólera (*Vibrio cholerae* CVD 103-HgR).
  - **Moderadas:** anti-inflamatórios não esteroidais (cetorolaco, ibuprofeno, diclofenaco, celecoxibe), anfotericina B (incluindo complexo lipídico), amicacina, capreomicina, carboplatina, bacitracina, mesalazina, balsalazida, ibandronato, metformina, estradiol, etinilestradiol e colestiramina. Vários deles têm potencial nefrotóxico ou ototóxico aditivo.

Para advertências e contraindicações baseadas em bula, consulte a bula; esses dados ainda não foram obtidos.

## Conclusão e Próximos Passos

**Decisão: Hold**

**Justificativa:**
- Para esclerodermia difusa, não há ensaios clínicos, a literatura recuperada é irrelevante e não existe vínculo mecanístico plausível. A pontuação alta do TxGNN (0.9992) vem do modelo TxGNN (deep learning) e pode refletir semelhanças aprendidas entre doenças relacionadas, não evidência biológica; o nível de evidência é L5. O medicamento é comercializado no Brasil, com 10 registros válidos de 41.

**Para prosseguir, é necessário:**
- Não há justificativa para investir em esclerodermia; recomenda-se não avançar nessa direção, salvo surgimento de evidência biológica nova.
- Obter e analisar a bula da ANVISA (advertências e contraindicações), lacuna que impede a triagem de segurança.
- Complementar os dados de mecanismo de ação (por exemplo, via DrugBank).
- Se houver interesse em uma direção plausível, tratar a pneumonia estreptocócica como questão de pesquisa, reconhecendo que é uso antibacteriano já existente e não reposicionamento, e confirmar a situação regulatória atual da vancomicina no Brasil.

<!-- review:begin log -->

## Registro de verificação

Abaixo está o registro de verificação desta página: afirmações conferidas com os dados oficiais de registro (dados abertos de medicamentos da ANVISA). As correções se limitam a fatos básicos; as previsões do modelo, os níveis de evidência e as conclusões não foram reescritos. A frase que dizia não haver dados sobre o mecanismo de ação foi substituída por um trecho da bula oficial ou da base de dados citada (com tradução não oficial).

| Data da verificação | Item | Ação | Fonte |
|------|------|------|------|
| 2026-11-19 | Frase “não há dados sobre o mecanismo de ação” substituída por trecho da bula dos EUA | Frase sobre a falta de dados do mecanismo de ação substituída por um trecho com fonte | [DailyMed: Tyzavan (vancomycin) prescribing information, Hikma Pharmaceuticals USA Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=72e9c5e2-07cc-4a8b-ba64-b2e7619ea560) |
| 2026-11-24 | “os 10 registros estão válidos (10 de 10)” → “há registros válidos e cancelados (números atualizados no resumo rápido)” | Corrigido | [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-12-25 | Resumo dos fatos dos registros da ANVISA no Brasil (contagem sobre 10 registros vigentes) | Seção com fontes acrescentada | [ANVISA — dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-12-25 | Ensaios registrados no Brasil: 12 (selecionados no ClinicalTrials.gov pelo país do centro de pesquisa) | Seção com fontes acrescentada | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Aviso de isenção de responsabilidade

Este conteúdo é apenas para fins de pesquisa e não constitui aconselhamento médico.
É necessária validação clínica antes de qualquer aplicação clínica.

---


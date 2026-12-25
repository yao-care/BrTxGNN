---
layout: default
title: Sirolimus
parent: Apenas Predição do Modelo (L5)
nav_order: 587
evidence_level: L5
indication_count: 6
last_modified_at: 2026-11-20
monitor_inn: "Sirolimus"
predicted_indications: ["liposarcoma", "ovarian myxoid liposarcoma", "uterine corpus perivascular epithelioid cell tumor", "benign PEComa", "lung PEComa", "vulva sarcoma"]
description: "Sirolimus: nova indicação prevista, lipossarcoma (liposarcoma) (nível de evidência L5). No Brasil, registros na ANVISA: 4 (ativos: 1)"
---

# Sirolimus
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

## Sirolimus: lipossarcoma (liposarcoma)
{: .text-alpha }

## Resumo em Uma Frase

Sirolimo é um inibidor da via mTOR, usado como agente imunossupressor.
O modelo TxGNN prevê que pode ser eficaz para **lipossarcoma (liposarcoma)**, mas as evidências reais são limitadas: há **1 ensaio clínico** registrado, sem resultados publicados, e nenhuma publicação que teste diretamente o sirolimo nessa doença. O nível de evidência é **L5**.

## Visão Geral Rápida

| Item | Conteúdo |
|------|------|
| Indicação Original | Não consta nos dados locais |
| Nova Indicação Prevista | lipossarcoma (liposarcoma) |
| Pontuação de Previsão TxGNN | 0.9989 |
| Nível de Evidência | L5 |
| Situação no Mercado Brasileiro | Comercializado (registros ativos: 1 de 4) |
| Número de Registros | 4 (ativos: 1) |
| Decisão Recomendada | Hold |

## Por que Esta Previsão é Razoável?

Segundo a seção “Mechanism of Action” da bula aprovada pela FDA dos EUA (Prescribing Information) para Sirolimus (tradução não oficial): “Sirolimo em FYARRO é um inibidor da quinase alvo mecanístico da rapamicina (mTOR, anteriormente conhecida como alvo da rapamicina em mamíferos). A mTOR, uma serina treonina quinase, está a jusante da via PI3K/AKT, controla processos celulares essenciais, como sobrevivência, crescimento e proliferação celular, e é comumente desregulada em diversos cânceres humanos. Nas células, sirolimo liga-se à imunofilina, proteína de ligação FK-12 (FKBP-12), para gerar um complexo imunossupressor.” Texto original em inglês: "Sirolimus in FYARRO is an inhibitor of mechanistic target of rapamycin kinase (mTOR, previously known as mammalian target of rapamycin). mTOR, a serine threonine kinase, is downstream of the PI3K/AKT pathway, controls key cellular processes such as cell survival, growth, and proliferation, and is commonly dysregulated in several human cancers. In cells, sirolimus binds to the immunophilin, FK Binding Protein-12 (FKBP-12), to generate an immunosuppressive complex." ([DailyMed: Fyarro (sirolimus) prescribing information, Aadi Bioscience, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=0f9bb784-53e2-46f9-a65d-1c6c2a230eaf), versão de 2026-09-09; acessado em 2026-11-19). Segundo informações conhecidas, o sirolimo inibe o complexo mTORC1, um regulador central do crescimento e da proliferação celular.

A via PI3K/AKT/mTOR costuma estar ativada em sarcomas de partes moles, incluindo o lipossarcoma. Isso oferece uma justificativa biológica plausível para testar a inibição de mTOR nessa doença. Trata-se, porém, de um raciocínio teórico: não há estudo publicado que confirme benefício do sirolimo em lipossarcoma.

## Evidências de Ensaios Clínicos

| Número do Ensaio | Fase | Status | Participantes | Principais Achados |
|---------|------|------|------|---------|
| [NCT02821507](https://clinicaltrials.gov/study/NCT02821507) | Phase 2 | Concluído | 70 | Estudo de braço único e multicêntrico de sirolimo combinado com ciclofosfamida em lipossarcoma mixoide e condrossarcoma metastáticos ou irressecáveis. Não há resultados publicados ou disponibilizados, e o desenho (braço único, combinação) impede isolar a contribuição do sirolimo. |

## Evidências da Literatura

Nenhuma das publicações encontradas testa o sirolimo diretamente em lipossarcoma. As mais próximas são revisões gerais sobre sarcomas e estudos de risco de câncer em transplantados.

| PMID | Ano | Tipo | Periódico | Principais Achados |
|------|-----|------|------|---------|
| [39796641](https://pubmed.ncbi.nlm.nih.gov/39796641/) | 2024 | Revisão | Cancers | Panorama de novas terapias em sarcomas de partes moles, com avanços moleculares e aprovações regulatórias de novos agentes. |
| [37222206](https://pubmed.ncbi.nlm.nih.gov/37222206/) | 2023 | Revisão | Current Opinion in Oncology | Racional e resultados de ensaios com agentes-alvo em sarcomas avançados. |
| [20497911](https://pubmed.ncbi.nlm.nih.gov/20497911/) | 2010 | Revisão | Bulletin du Cancer | Tratamentos dirigidos para tumores raros do tecido conjuntivo e sarcomas, conforme alterações moleculares. |
| [16434506](https://pubmed.ncbi.nlm.nih.gov/16434506/) | 2006 | RCT | Journal of the American Society of Nephrology | Em transplante renal, a troca para sirolimo após retirada precoce de ciclosporina reduziu o risco de câncer (relevância apenas indireta). |
| [26093731](https://pubmed.ncbi.nlm.nih.gov/26093731/) | 2015 | Revisão | Transplantation Proceedings | Rastreamento de câncer em transplantados renais sob imunossupressão de longo prazo (relevância indireta). |

<!-- review:begin br-lt-20261225-sirolimus-1 -->

## Ensaios clínicos registrados no Brasil

Esta tabela lista os ensaios clínicos intervencionais registrados no ClinicalTrials.gov que indicam Sirolimus como intervenção estudada e que têm pelo menos um centro de pesquisa no Brasil. Ela não é a mesma coisa que a seção “Evidências de Ensaios Clínicos” desta página: aquela seção trata dos ensaios das indicações previstas pelo modelo, sem filtro de país, enquanto esta tabela responde se o medicamento tem ensaios registrados no Brasil. Os títulos dos ensaios e os nomes dos centros são transcritos do registro e não foram traduzidos. O registro de um ensaio não é evidência de que o medicamento funcione para aquela indicação e não altera o nível de evidência nem a recomendação desta página.

| Número de registro | Título do ensaio | Fase | Situação | Participantes | Centro de pesquisa no Brasil | Período |
|------|------|------|------|------|------|------|
| [NCT01368627](https://clinicaltrials.gov/study/NCT01368627) | The E-SERIES Registry for Supralimus® Coronary Stent for the Treatment of Unselected Patients With Coronary Lesions | Phase 4 | Completed | 1274 | CIAS- Unimed Vitória · Centro de Cardiologia e Radiologia · Hospital Luxemburgo e mais 4 | 2008-01 – 2011-12 |
| [NCT03468478](https://clinicaltrials.gov/study/NCT03468478) | Comparison of the Efficacy and Safety of Sirolimus Versus Everolimus Versus Mycophenolate in Kidney Transplantation | Phase 4 | Completed | 1209 | Hospital do Rim | 2017-06-18 – 2021-08-23 |
| [NCT01802268](https://clinicaltrials.gov/study/NCT01802268) | Planned Conversion From TAC to SRL-based Regimen in de Novo Kidney Transplant Recipients | Phase 4 | Completed | 320 | Hospital University Evangélico de Curitiba, Curitiba, Parana, Brazil · Nephrology Service, Bonsucesso General Hospital. Rio de Janeiro, Brazil · Kidney & Pancreas Transplant Unit, Santa Casa de Misericordia, Porto Alegre, Brazil e mais 3 | 2008-02 – 2012-10 |
| [NCT00895583](https://clinicaltrials.gov/study/NCT00895583) | Study Evaluating A Planned Transition From Tacrolimus To Sirolimus In Kidney Transplant Recipients | Phase 4 | Completed | 254 | Pfizer Investigational Site | 2009-06 – 2013-08 |
| [NCT02671318](https://clinicaltrials.gov/study/NCT02671318) | Conversion to Sirolimus: Effects in Cytomegalovirus Infection Recurrence | Phase 4 | Unknown | 250 | Hospital do Rim | 2015-09 – 2020-08 |
| [NCT00195429](https://clinicaltrials.gov/study/NCT00195429) | A Study Comparing the Withdrawal of Steroids or Tacrolimus in Kidney Transplant Recipients | Phase 4 | Completed | 47 | São Paulo | 2005-08 – 2007-10 |
| [NCT02208791](https://clinicaltrials.gov/study/NCT02208791) | Effects of the Quadruple Immunosuppression on Peripheral Blood Lymphocytes and Development of Anti-HLA Antibodies in Kidney Transplant | Phase 4 | Unknown | 45 | Hospital das Clinicas - Faculdade de Medicina da Universidade de São Paulo | 2014-07 – 2017-07 |
| [NCT02504307](https://clinicaltrials.gov/study/NCT02504307) | OCT Evaluation 3 Months After Sirolimus Eluting Stent Implantation | Phase 4 | Completed | 36 | Instituto Nacional de Cardiologia | 2015-07 – 2017-09 |
| [NCT00917163](https://clinicaltrials.gov/study/NCT00917163) | SERIES III RUN-IN Clinical Trial: A Comparison of the Supralimus® Stent With the Xience V™ Stent | Phase 4 | Terminated | 13 | Incor Hospital · Hospital Meridional · Centro de Cardiologia e Radiologia Intervencionista e mais 9 | 2009-07 – 2010-05 |
| [NCT00631371](https://clinicaltrials.gov/study/NCT00631371) | Study Comparing Bevacizumab + Temsirolimus vs. Bevacizumab + Interferon-Alfa In Advanced Renal Cell Carcinoma Subjects | Phase 3 | Completed | 791 | Centro Goiano de Oncologia · Centro Goiano de Oncologia - CGO · ProCura - Centro Goiano de Pesquisa Clínica Ltda e mais 10 | 2008-04 – 2015-04 |
| [NCT01646021](https://clinicaltrials.gov/study/NCT01646021) | Study of Ibrutinib (a Bruton's Tyrosine Kinase Inhibitor), Versus Temsirolimus in Patients With Relapsed or Refractory Mantle Cell Lymphoma Who Have R… | Phase 3 | Completed | 280 | Goiânia · Porto Alegre · Ribeirão Preto e mais 2 | 2012-12-10 – 2016-12-15 |
| [NCT00980460](https://clinicaltrials.gov/study/NCT00980460) | Risk-Based Therapy in Treating Younger Patients With Newly Diagnosed Liver Cancer | Phase 3 | Completed | 236 | Instituto De Oncologia Pediatrica | 2009-09-15 – 2026-03-31 |

Fonte: ClinicalTrials.gov (filtro AREA[LocationCountry]Brazil AND AREA[StudyType]INTERVENTIONAL); 24 registros encontrados, 12 exibidos, em ordem de fase e número de participantes. Consultado em 2026-12-25.

<!-- review:end br-lt-20261225-sirolimus-1 -->

## Informações de Comercialização no Brasil

<!-- licenses:begin -->

| Registro | Produto | Empresa detentora | Situação |
|------|------|------|------|
| 121100453 | RAPAMUNE | PFIZER BRASIL LTDA | Ativo |
| 100640062 | SIROMUNE | DE MAYO INDS QUIMS FTCAS LTDA | Cancelado |
| 102160254 | RAPAMUNE | LABORATÓRIOS PFIZER LTDA | Cancelado |
| 121100117 | RAPAMUNE | PFIZER BRASIL LTDA | Cancelado |

<!-- licenses:end -->

<!-- review:begin br-lf-20261225-sirolimus-1 -->

## Resumo dos fatos dos registros no Brasil

Esta tabela é gerada pelo programa a partir dos dados abertos de medicamentos da ANVISA usados neste relatório. Os dados de Sirolimus têm 4 registros: 1 vigente(s) e 3 cancelado(s). Os números da tabela contam apenas os registros vigentes, e o texto da coluna de itens é transcrito da ANVISA, sem tradução.

| Categoria | Item (como consta na ANVISA) | Registros vigentes |
|------|------|------|
| Classe terapêutica | AGENTE IMUNOSUPRESSOR | 1 |
| Categoria regulatória | Novo | 1 |
| Composição | Monofármaco | 1 |
| Empresa detentora | 61072393000133 - PFIZER BRASIL LTDA | 1 |

Fonte: dados abertos de medicamentos da ANVISA, conforme os dados usados neste relatório; contagem sobre 1 registro vigente. O programa recalcula esta tabela sempre que os dados de registro mudam. Consultado em 2026-12-25.

<!-- review:end br-lf-20261225-sirolimus-1 -->

## Considerações de Segurança

- **Interações Medicamentosas** (100 interações registradas; exemplos de maior gravidade):
  - Gravidade maior: anfotericina B (incluindo complexo lipídico), mesalazina, balsalazida e claritromicina.
  - Gravidade moderada: antidiabéticos (acarbose, metformina, pioglitazona, alogliptina, canagliflozina), corticoides (hidrocortisona, dexametasona, budesonida), cimetidina e aprepitanto.

Para advertências e contraindicações, consulte a bula.

## Conclusão e Próximos Passos

**Decisão: Hold**

**Justificativa:**
- A previsão do modelo é alta (0,9989) e há racional biológico plausível, mas o único ensaio clínico é de braço único, em combinação e sem resultados publicados, e nenhuma publicação testa o sirolimo diretamente em lipossarcoma. Por isso o nível de evidência é L5.

**Para prosseguir, é necessário:**
- Obter ou publicar os resultados do ensaio NCT02821507 para avaliar a contribuição do sirolimo
- Reunir dados de mecanismo de ação e de advertências e contraindicações da bula
- Planejar estudos que testem o sirolimo diretamente em lipossarcoma, com plano de monitoramento de segurança e de interações medicamentosas

<!-- review:begin log -->

## Registro de verificação

Abaixo está o registro de verificação desta página: afirmações conferidas com os dados oficiais de registro (dados abertos de medicamentos da ANVISA). As correções se limitam a fatos básicos; as previsões do modelo, os níveis de evidência e as conclusões não foram reescritos. A frase que dizia não haver dados sobre o mecanismo de ação foi substituída por um trecho da bula oficial ou da base de dados citada (com tradução não oficial).

| Data da verificação | Item | Ação | Fonte |
|------|------|------|------|
| 2026-11-19 | Frase “não há dados sobre o mecanismo de ação” substituída por trecho da bula dos EUA | Frase sobre a falta de dados do mecanismo de ação substituída por um trecho com fonte | [DailyMed: Fyarro (sirolimus) prescribing information, Aadi Bioscience, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=0f9bb784-53e2-46f9-a65d-1c6c2a230eaf) |
| 2026-12-25 | Resumo dos fatos dos registros da ANVISA no Brasil (contagem sobre 1 registro vigente) | Seção com fontes acrescentada | [ANVISA — dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-12-25 | Ensaios registrados no Brasil: 12 (selecionados no ClinicalTrials.gov pelo país do centro de pesquisa) | Seção com fontes acrescentada | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Aviso de isenção de responsabilidade

Este conteúdo é apenas para fins de pesquisa e não constitui aconselhamento médico.
É necessária validação clínica antes de qualquer aplicação clínica.

---


---
layout: default
title: Tenecteplase
parent: Apenas Predição do Modelo (L5)
nav_order: 610
evidence_level: L5
indication_count: 7
last_modified_at: 2026-11-24
monitor_inn: "TENECTEPLASE"
predicted_indications: ["congenital coronary artery anomaly", "coronary stenosis", "partial deletion of the short arm of chromosome 16", "beta-thalassemia with other manifestations", "hemolytic anemia due to glucophosphate isomerase deficiency", "pyropoikilocytosis, hereditary", "pyruvate kinase deficiency of red cells"]
description: "Tenecteplase: nova indicação prevista, Congenital coronary artery anomaly (nível de evidência L5). No Brasil, registros na ANVISA: 1 (ativos: 1)"
---

# Tenecteplase
{: .fs-9 }

Nível de evidência: **L5** | Indicações previstas: **7** 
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

## Tenecteplase: Congenital coronary artery anomaly
{: .text-alpha }

## Resumo em Uma Frase

Tenecteplase é um ativador do plasminogênio tecidual, específico para fibrina, originalmente associado ao tratamento do infarto do miocárdio e da trombose coronariana.
O modelo TxGNN prevê que pode ser eficaz para **infarto do miocárdio posteroinferior (posteroinferior myocardial infarction)**,
mas atualmente há **0 ensaios clínicos** e **0 publicações** apoiando diretamente esta previsão específica.

## Visão Geral Rápida

| Item | Conteúdo |
|------|------|
| Indicação Original | Não consta nos dados locais |
| Nova Indicação Prevista | Congenital coronary artery anomaly |
| Pontuação de Previsão TxGNN | 0.9961 |
| Nível de Evidência | L5 |
| Situação no Mercado Brasileiro | Comercializado (registros ativos: 1 de 1) |
| Número de Registros | 1 (ativos: 1) |
| Decisão Recomendada | Hold |

## Por que Esta Previsão é Razoável?

Segundo a seção “Mechanism of Action” da bula aprovada pela FDA dos EUA (Prescribing Information) para Tenecteplase (tradução não oficial): “Tenecteplase é uma forma modificada do ativador do plasminogênio tecidual humano (tPA) que se liga à fibrina e converte o plasminogênio em plasmina. Na presença de fibrina, estudos in vitro demonstram que a conversão do plasminogênio em plasmina mediada pela tenecteplase é aumentada em relação à sua conversão na ausência de fibrina.” Texto original em inglês: "Tenecteplase is a modified form of human tissue plasminogen activator (tPA) that binds to fibrin and converts plasminogen to plasmin. In the presence of fibrin, in vitro studies demonstrate that tenecteplase-mediated conversion of plasminogen to plasmin is increased relative to its conversion in the absence of fibrin." ([DailyMed: Tnkase (tenecteplase) prescribing information, Genentech, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=e647640d-c395-4b4b-a0be-1162f9c21d84), versão de 2025-12-15; acessado em 2026-11-19). Segundo informações conhecidas, a tenecteplase é um ativador do plasminogênio tecidual específico para fibrina, que dissolve trombos coronarianos. Sua eficácia no infarto do miocárdio já é estabelecida, e mecanisticamente pode ser aplicável a subtipos anatômicos dessa doença.

As previsões para doenças como deleção parcial do braço curto do cromossomo 16, anemias hemolíticas hereditárias e deficiência de piruvato quinase não têm vínculo mecanístico plausível com a fibrinólise. Os scores vêm do modelo TxGNN (deep learning) e podem refletir semelhanças aprendidas entre doenças relacionadas, não evidência biológica.

## Evidências de Ensaios Clínicos

Atualmente não há ensaios clínicos relacionados registrados.

## Evidências da Literatura

Atualmente não há literatura relacionada para a indicação principal (infarto posteroinferior).

Como referência, as publicações recuperadas para previsões vizinhas (infarto septal e estenose coronariana) são apenas indiretamente relevantes. Destacam-se:

| PMID | Ano | Tipo | Periódico | Principais Achados |
|------|-----|------|------|---------|
| [31870492](https://pubmed.ncbi.nlm.nih.gov/31870492/) | 2020 | Estudo randomizado de viabilidade/segurança (40 pacientes) | Am J Cardiol | Tenecteplase intracoronária em baixa dose (4 mg) durante ICP primária no IAMCSST: viabilidade e segurança avaliadas contra solução salina |
| [16053952](https://pubmed.ncbi.nlm.nih.gov/16053952/) | 2005 | Estudo comparativo | J Am Coll Cardiol | Angioplastia facilitada por tenecteplase vs. tenecteplase isolada em IAMCSST de alto risco (CAPITAL AMI) |
| [17102829](https://pubmed.ncbi.nlm.nih.gov/17102829/) | 2006 | Estudo piloto de viabilidade | Can J Cardiol | Transferência para ICP urgente após trombólise no IAMCSST (TRANSFER-AMI) |
| [23975441](https://pubmed.ncbi.nlm.nih.gov/23975441/) | 2014 | Série clínica | J Thromb Thrombolysis | Eficácia e segurança da tenecteplase ajustada ao peso em 30 pacientes com embolia pulmonar aguda |
| [18183355](https://pubmed.ncbi.nlm.nih.gov/18183355/) | 2009 | Relato de caso | J Thromb Thrombolysis | Embolia pulmonar maciça que simulava infarto septal, tratada com tenecteplase |
| [42220791](https://pubmed.ncbi.nlm.nih.gov/42220791/) | 2026 | Relato de caso | Cureus | Ruptura do septo ventricular após reperfusão fármaco-invasiva com tenecteplase em IAMCSST anterior |

Nenhuma delas fornece evidência direta de eficácia para o infarto posteroinferior como indicação distinta.

<!-- review:begin br-lt-20261225-tenecteplase-1 -->

## Ensaios clínicos registrados no Brasil

Esta tabela lista os ensaios clínicos intervencionais registrados no ClinicalTrials.gov que indicam Tenecteplase como intervenção estudada e que têm pelo menos um centro de pesquisa no Brasil. Ela não é a mesma coisa que a seção “Evidências de Ensaios Clínicos” desta página: aquela seção trata dos ensaios das indicações previstas pelo modelo, sem filtro de país, enquanto esta tabela responde se o medicamento tem ensaios registrados no Brasil. Os títulos dos ensaios e os nomes dos centros são transcritos do registro e não foram traduzidos. O registro de um ensaio não é evidência de que o medicamento funcione para aquela indicação e não altera o nível de evidência nem a recomendação desta página.

| Número de registro | Título do ensaio | Fase | Situação | Participantes | Centro de pesquisa no Brasil | Período |
|------|------|------|------|------|------|------|
| [NCT00168792](https://clinicaltrials.gov/study/NCT00168792) | A Trial Evaluating the Efficacy and Safety of Tenecteplase Together With Unfractionated Heparin Prior to Early Percutaneous Coronary Intervention (PCI… | Phase 4 | Terminated | 1671 | Boehringer Ingelheim Investigational Site | 2003-11 |
| [NCT02777580](https://clinicaltrials.gov/study/NCT02777580) | STrategic Reperfusion in Elderly Patients Early After Myocardial Infarction | Phase 4 | Completed | 609 | Centro de Pesquisa São Lucas - Hospital E Maternidade Celso Pierro | 2017-08-01 – 2023-09-30 |
| [NCT00623623](https://clinicaltrials.gov/study/NCT00623623) | STREAM-Strategic Reperfusion (With Tenecteplase and Antithrombotic Treatment) Early After Myocardial Infarction | Phase 3 | Completed | 1899 | 1123.28.55010 Boehringer Ingelheim Investigational Site · 1123.28.55020 Boehringer Ingelheim Investigational Site · 1123.28.55008 Boehringer Ingelheim Investigational Site e mais 8 | 2008-03-01 – 2012-09-01 |
| [NCT02398656](https://clinicaltrials.gov/study/NCT02398656) | A Randomized Controlled Trial of TNK-tPA Versus Standard of Care for Minor Ischemic Stroke With Proven Occlusion | Phase 3 | Completed | 1274 | Hospital de Clínicas de Botucatu · Instituto Hospital de Base do Distrito Federal · Hospital Universitário Maria Aparecida Pedrossian e mais 11 | 2015-04-01 – 2024-04-10 |
| [NCT05105633](https://clinicaltrials.gov/study/NCT05105633) | Extending the Time Window for Tenecteplase by Recanalization of Basilar Artery Occlusion in Posterior Circulation Stroke | Phase 2/3 | Recruiting | 688 | Hospital Geral de Fortaleza | 2021-11-29 – 2029-12 |
| [NCT05199662](https://clinicaltrials.gov/study/NCT05199662) | Randomization to Extend Stroke Intravenous ThromboLysis In Evolving Non-Large Vessel Occlusion With TNK (RESILIENT | Phase 3 | Recruiting | 466 | Hospital Moinhos de Vento · Hospital das Clínicas Botucatu · Hospital das Clínicas - UNICAMP e mais 11 | 2022-01-20 – 2027-07 |
| [NCT05199194](https://clinicaltrials.gov/study/NCT05199194) | Randomization to Endovascular Treatment Alone or Preceded by Systemic Thrombolysis With Tenecteplase in Ischemic Stroke | Phase 3 | Recruiting | 398 | Hospital Moinhos de Vento · Hospital das Clínicas Botucatu · Hospital de Base do Distrito Federal e mais 10 | 2022-05-27 – 2027-07 |

Fonte: ClinicalTrials.gov (filtro AREA[LocationCountry]Brazil AND AREA[StudyType]INTERVENTIONAL); 7 registros encontrados, 7 exibidos, em ordem de fase e número de participantes. Consultado em 2026-12-25.

<!-- review:end br-lt-20261225-tenecteplase-1 -->

## Informações de Comercialização no Brasil

<!-- licenses:begin -->

| Registro | Produto | Empresa detentora | Situação |
|------|------|------|------|
| 103670133 | METALYSE | BOEHRINGER INGELHEIM DO BRASIL QUÍMICA E FARMACÊUT | Ativo |

<!-- licenses:end -->

<!-- review:begin br-lf-20261225-tenecteplase-1 -->

## Resumo dos fatos dos registros no Brasil

Esta tabela é gerada pelo programa a partir dos dados abertos de medicamentos da ANVISA usados neste relatório. Os dados de Tenecteplase têm 1 registro: 1 vigente(s) e 0 cancelado(s). Os números da tabela contam apenas os registros vigentes, e o texto da coluna de itens é transcrito da ANVISA, sem tradução.

| Categoria | Item (como consta na ANVISA) | Registros vigentes |
|------|------|------|
| Classe terapêutica | FIBRINOLITICOS E PROTEOLITICOS | 1 |
| Categoria regulatória | Novo | 1 |
| Composição | Monofármaco | 1 |
| Empresa detentora | 60831658000177 - BOEHRINGER INGELHEIM DO BRASIL QUÍMICA E FARMACÊUTICA LTDA. | 1 |

Fonte: dados abertos de medicamentos da ANVISA, conforme os dados usados neste relatório; contagem sobre 1 registro vigente. O programa recalcula esta tabela sempre que os dados de registro mudam. Consultado em 2026-12-25.

<!-- review:end br-lf-20261225-tenecteplase-1 -->

## Considerações de Segurança

- **Interações Medicamentosas** (100 interações registradas; principais exemplos):
  - **Gravidade maior**: abciximabe, apixabana, acalabrutinibe, avapritinibe, betrixabana, deferasirox, ibritumomabe tiuxetana, tositumomabe. A maioria envolve aumento do risco de sangramento com anticoagulantes, antiagregantes e outros fármacos que afetam a hemostasia.
  - **Gravidade moderada**: ácido acetilsalicílico, ibuprofeno, cetorolaco, celecoxibe, diclofenaco tópico, ácido aminocaproico, ácidos graxos ômega-3, fenfluramina, dexfenfluramina e sibutramina.

## Conclusão e Próximos Passos

**Decisão: Hold**

**Justificativa:**
- A previsão principal é um subtipo anatômico de uma indicação já existente (infarto do miocárdio), sem ensaios clínicos nem publicações específicas; o nível de evidência é L5 e a pontuação alta do modelo não é respaldada por dados reais.

<!-- review:begin br-lic-20261106-tenecteplase-1 -->

> **Correção de verificação (2026-11-06)**: Texto original: “A previsão principal é um subtipo anatômico de uma indicação já existente (infarto do miocárdio), sem ensaios clínicos nem publicações específicas; o nível de evidência é L5 e a pontuação alta do modelo não é respaldada por dados reais. O fármaco não possui registro comercializado no Brasil.” Removido: a afirmação de que os registros estariam cancelados, vencidos ou inválidos não correspondia aos dados de registro (dados abertos de medicamentos da ANVISA, em 2026-11-06). Os números atualizados de registros estão no resumo rápido e nas informações de comercialização. Fonte: [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv).

<!-- review:end br-lic-20261106-tenecteplase-1 -->

**Para prosseguir, é necessário:**
- Dados do mecanismo de ação (MOA) detalhados a partir do DrugBank
- Bula da ANVISA com advertências e contraindicações, hoje indisponível e que bloqueia a triagem de segurança
- Esclarecer a situação regulatória no Brasil
- Evidências clínicas específicas para o infarto posteroinferior, ou confirmação de que a indicação já está coberta pela indicação geral de infarto do miocárdio
- Entre as demais previsões, apenas a estenose coronariana (nível L3, estudo de viabilidade de tenecteplase intracoronária) justifica uma questão de pesquisa; as previsões de doenças hematológicas e cromossômicas devem ser descartadas, pois os scores vêm do modelo TxGNN (deep learning) e podem refletir semelhanças aprendidas entre doenças relacionadas, não evidência biológica

<!-- review:begin br-lic-20261106-tenecteplase-2 -->

> **Correção de verificação (2026-11-06)**: Texto original: “Esclarecer a situação regulatória no Brasil (não há registros vigentes)” Removido: a afirmação de que os registros estariam cancelados, vencidos ou inválidos não correspondia aos dados de registro (dados abertos de medicamentos da ANVISA, em 2026-11-06). Os números atualizados de registros estão no resumo rápido e nas informações de comercialização. Fonte: [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv).

<!-- review:end br-lic-20261106-tenecteplase-2 -->

<!-- review:begin log -->

## Registro de verificação

Abaixo está o registro de verificação desta página: afirmações conferidas com os dados oficiais de registro (dados abertos de medicamentos da ANVISA). As correções se limitam a fatos básicos; as previsões do modelo, os níveis de evidência e as conclusões não foram reescritos. A frase que dizia não haver dados sobre o mecanismo de ação foi substituída por um trecho da bula oficial ou da base de dados citada (com tradução não oficial).

| Data da verificação | Item | Ação | Fonte |
|------|------|------|------|
| 2026-11-06 | Removido: “O fármaco não possui registro comercializado no Brasil” | Corrigido (revisado em 2026-11-24; versão anterior guardada no registro) | [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-11-06 | Removido: “(não há registros vigentes)” | Corrigido (revisado em 2026-11-24; versão anterior guardada no registro) | [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-11-19 | Frase “não há dados sobre o mecanismo de ação” substituída por trecho da bula dos EUA | Frase sobre a falta de dados do mecanismo de ação substituída por um trecho com fonte | [DailyMed: Tnkase (tenecteplase) prescribing information, Genentech, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=e647640d-c395-4b4b-a0be-1162f9c21d84) |
| 2026-12-25 | Resumo dos fatos dos registros da ANVISA no Brasil (contagem sobre 1 registro vigente) | Seção com fontes acrescentada | [ANVISA — dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-12-25 | Ensaios registrados no Brasil: 7 (selecionados no ClinicalTrials.gov pelo país do centro de pesquisa) | Seção com fontes acrescentada | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Aviso de isenção de responsabilidade

Este conteúdo é apenas para fins de pesquisa e não constitui aconselhamento médico.
É necessária validação clínica antes de qualquer aplicação clínica.

---


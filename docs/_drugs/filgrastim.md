---
layout: default
title: Filgrastim
parent: Apenas Predição do Modelo (L5)
nav_order: 317
evidence_level: L5
indication_count: 10
last_modified_at: 2026-11-24
monitor_inn: "Filgrastim"
predicted_indications: ["primary release disorder of platelets", "pseudo-von Willebrand disease", "Glanzmann thrombasthenia", "Scott syndrome", "hemorrhagic disorder due to a constitutional thrombocytopenia", "bleeding diathesis due to a collagen receptor defect", "C1 inhibitor deficiency", "serpinopathy with toxic serpin polymerization", "fetal and neonatal alloimmune thrombocytopenia", "platelet-type bleeding disorder"]
description: "Filgrastim: nova indicação prevista, Distúrbio de liberação primário das plaquetas (primary release disorder of platelets) (nível de evidência L5). No Brasil, registros na ANVISA: 14 (ativos: 6)"
---

# Filgrastim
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

## Filgrastim: Distúrbio de liberação primário das plaquetas (primary release disorder of platelets)
{: .text-alpha }

## Resumo em Uma Frase

Filgrastim é um análogo do fator estimulador de colônias de granulócitos (G-CSF), originalmente usado em neutropenias constitucionais, como a neutropenia congênita grave e a hematopoese cíclica.
O modelo TxGNN prevê que pode ser eficaz para **distúrbio de liberação primário das plaquetas (primary release disorder of platelets)**, mas **não há ensaios clínicos nem publicações** apoiando essa previsão específica; trata-se apenas de uma previsão computacional.

## Visão Geral Rápida

| Item | Conteúdo |
|------|------|
| Indicação Original | Não consta nos dados locais |
| Nova Indicação Prevista | Distúrbio de liberação primário das plaquetas (primary release disorder of platelets) |
| Pontuação de Previsão TxGNN | 1.0000 |
| Nível de Evidência | L5 |
| Situação no Mercado Brasileiro | Comercializado (registros ativos: 6 de 14) |
| Número de Registros | 14 (ativos: 6) |
| Decisão Recomendada | Hold |

## Por que Esta Previsão é Razoável?

Segundo a seção “Mechanism of Action” da bula aprovada pela FDA dos EUA (Prescribing Information) para Filgrastim (tradução não oficial): “Os fatores estimuladores de colônias são glicoproteínas que agem sobre as células hematopoiéticas ligando-se a receptores específicos da superfície celular e estimulando a proliferação, o comprometimento com a diferenciação e alguma ativação funcional das células finais. O G-CSF endógeno é um fator estimulador de colônias específico de linhagem, produzido por monócitos, fibroblastos e células endoteliais.” Texto original em inglês: "Colony-stimulating factors are glycoproteins which act on hematopoietic cells by binding to specific cell surface receptors and stimulating proliferation‚ differentiation commitment‚ and some end-cell functional activation. Endogenous G-CSF is a lineage-specific colony-stimulating factor that is produced by monocytes‚ fibroblasts, and endothelial cells." ([DailyMed: Releuko (filgrastim) prescribing information, Amneal Pharmaceuticals LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=74e1ec6e-1630-4654-895c-2bd355f939e7), versão de 2026-11-10; acessado em 2026-11-19). Segundo informações conhecidas, o filgrastim é um análogo do G-CSF que atua sobre progenitores da linhagem neutrofílica por meio do receptor de G-CSF, e sua eficácia em neutropenias constitucionais está estabelecida.

A relação entre a indicação original e a nova é fraca. Os distúrbios de liberação plaquetária são defeitos intrínsecos da função das plaquetas, enquanto o filgrastim atua sobre a linhagem de neutrófilos. Não há mecanismo estabelecido que ligue o fármaco à correção desses defeitos. A pontuação alta do modelo TxGNN (deep learning) (1,0000) pode refletir semelhanças que o modelo aprendeu entre doenças relacionadas, não evidência biológica, e não há respaldo de ensaios ou literatura.

**Outras indicações previstas (todas nível L5, decisão Hold):**

| Posição | Indicação prevista | Pontuação TxGNN | Observação |
|---|---|---|---|
| 2 | Pseudo-doença de von Willebrand | 1,0000 | Defeito de ganho de função da GPIbα plaquetária; sem efeito conhecido do G-CSF |
| 3 | Trombastenia de Glanzmann | 1,0000 | Deficiência da integrina αIIbβ3; fora da via do filgrastim |
| 4 | Síndrome de Scott | 0,9996 | Defeito de TMEM16F/ANO6; sem conexão mecanística documentada |
| 5 | Distúrbio hemorrágico por trombocitopenia constitucional | 0,9991 | G-CSF não impulsiona a megacariopoese; relevância apenas indireta |
| 6 | Diátese hemorrágica por defeito de receptor de colágeno | 0,9991 | Sem ação conhecida sobre GPVI ou α2β1 |
| 7 | Deficiência de inibidor de C1 | 0,9984 | Via do complemento/sistema de contato; sem papel do G-CSF |
| 8 | Serpinopatia com polimerização tóxica de serpina | 0,9981 | Não atua sobre dobramento incorreto de proteínas |
| 9 | Trombocitopenia aloimune fetal e neonatal | 0,9977 | Manejo baseado em IVIG e transfusão; G-CSF sem papel conhecido |
| 10 | Distúrbio hemorrágico do tipo plaquetário | 0,9969 | Único com ensaios associados (indiretos, transplante) |

## Evidências de Ensaios Clínicos

Não há ensaios clínicos registrados para a indicação principal (distúrbio de liberação primário das plaquetas).

Para fins de contexto, o único item da lista com ensaios associados é o distúrbio hemorrágico do tipo plaquetário (posição 10). Os ensaios são de transplante de células-tronco hematopoéticas, nos quais o filgrastim tem papel de suporte. Todos foram classificados como de baixa relevância (grau C):

| Número do Ensaio | Fase | Status | Participantes | Principais Achados |
|---------|------|------|------|---------|
| [NCT00296023](https://clinicaltrials.gov/study/NCT00296023) | NA | Concluído | 25 | Transplante alogênico de células-tronco do sangue periférico em baixa dose para neoplasias hematológicas de baixo grau e alto risco; população com neoplasia, não com distúrbio plaquetário |
| [NCT00004232](https://clinicaltrials.gov/study/NCT00004232) | Phase 1 | Concluído | Não informado | Aumento da medula óssea com células CD34 enriquecidas em transplante alogênico para neoplasias hematológicas |
| [NCT00054236](https://clinicaltrials.gov/study/NCT00054236) | Phase 1 | Concluído | 55 | Transplante de múltiplas unidades de sangue de cordão após condicionamento não mieloablativo, em doenças hematológicas ou anemia aplástica grave |
| [NCT00301912](https://clinicaltrials.gov/study/NCT00301912) | Phase 2 | Retirado | 0 | Bussulfano e fludarabina como terapia preparatória em transplante de doador não aparentado compatível; retirado sem inclusão de participantes, sem dados |
| [NCT00295997](https://clinicaltrials.gov/study/NCT00295997) | NA | Desconhecido | 35 | Transplante alogênico não mieloablativo com doadores não aparentados compatíveis, para neoplasias hematológicas, carcinoma de células renais e anemia aplástica |
| [NCT00080925](https://clinicaltrials.gov/study/NCT00080925) | Phase 1 | Concluído | 20 | Transplante haploidêntico com depleção de células T e intensidade reduzida para neoplasias hematológicas |
| [NCT00004904](https://clinicaltrials.gov/study/NCT00004904) | Phase 1 | Concluído | Não informado | Transplante de doador parcialmente compatível com depleção de células T e células CD34 "veto" em megadose, para doenças hematológicas de alto risco |

<!-- review:begin br-lt-20261225-filgrastim-1 -->

## Ensaios clínicos registrados no Brasil

Esta tabela lista os ensaios clínicos intervencionais registrados no ClinicalTrials.gov que indicam Filgrastim como intervenção estudada e que têm pelo menos um centro de pesquisa no Brasil. Ela não é a mesma coisa que a seção “Evidências de Ensaios Clínicos” desta página: aquela seção trata dos ensaios das indicações previstas pelo modelo, sem filtro de país, enquanto esta tabela responde se o medicamento tem ensaios registrados no Brasil. Os títulos dos ensaios e os nomes dos centros são transcritos do registro e não foram traduzidos. O registro de um ensaio não é evidência de que o medicamento funcione para aquela indicação e não altera o nível de evidência nem a recomendação desta página.

| Número de registro | Título do ensaio | Fase | Situação | Participantes | Centro de pesquisa no Brasil | Período |
|------|------|------|------|------|------|------|
| [NCT03036488](https://clinicaltrials.gov/study/NCT03036488) | Study of Pembrolizumab (MK-3475) Plus Chemotherapy vs Placebo Plus Chemotherapy as Neoadjuvant Therapy and Pembrolizumab vs Placebo as Adjuvant Therap… | Phase 3 | Completed | 1174 | Hospital Nossa Senhora da Conceicao ( Site 0203) · UOPECCAN - Uniao Oeste Paranaense de Estudos e Combate ao Cancer ( Site 0206) · Universidade de Caxias do Sul ( Site 0201) e mais 6 | 2017-03-07 – 2025-10-14 |
| [NCT05722015](https://clinicaltrials.gov/study/NCT05722015) | A Study of Subcutaneous (SC) Pembrolizumab Coformulated With Berahyaluronidase Alfa (MK-3475A) vs Intravenous Pembrolizumab in Adult Participants With… | Phase 3 | Active Not Recruiting | 377 | CRIO - CENTRO REGIONAL INTEGRADO DE ONCOLOGIA-Pesquisa Clínica ( Site 1102) · Hospital de Cancer de Pernambuco ( Site 1107) · Hospital Nossa Senhora da Conceição-Centro Integrado de Pesquisa em Oncologia ( Site 1100) e mais 2 | 2023-02-14 – 2028-05-22 |
| [NCT03197935](https://clinicaltrials.gov/study/NCT03197935) | A Study to Investigate Atezolizumab and Chemotherapy Compared With Placebo and Chemotherapy in the Neoadjuvant Setting in Participants With Early Stag… | Phase 3 | Completed | 333 | Santa Casa de Misericordia de Salvador · Hospital Araujo Jorge; Departamento de Ginecologia E Mama · CETUS Hospital Dia Oncologia e mais 5 | 2017-07-24 – 2022-09-28 |
| [NCT01079676](https://clinicaltrials.gov/study/NCT01079676) | A Non-inferiority Study Comparing Two Filgrastim Preparations in Breast Cancer | Phase 3 | Completed | 220 | Hospital de Clinicas de Porto Alegre · Hospital Nossa Senhora da Conceição · CEPHO - Faculdade de Medicina do ABC e mais 3 | 2011-03 – 2012-10 |
| [NCT00304070](https://clinicaltrials.gov/study/NCT00304070) | Cisplatin-Based Chemotherapy and/or Surgery in Treating Young Patients With Adrenocortical Tumor | Phase 3 | Completed | 78 | Boldrini Children's Cancer Center · Instituto De Oncologia Pediatrica | 2007-05-03 – 2023-06-30 |
| [NCT00554788](https://clinicaltrials.gov/study/NCT00554788) | Combination Chemotherapy, Autologous Stem Cell Transplant, and/or Radiation Therapy in Treating Young Patients With Extraocular Retinoblastoma | Phase 3 | Completed | 60 | Instituto De Oncologia Pediatrica | 2008-05-06 – 2024-12-31 |
| [NCT03860844](https://clinicaltrials.gov/study/NCT03860844) | Isatuximab in Combination With Chemotherapy in Pediatric Patients With Relapsed/Refractory Acute Lymphoblastic Leukemia or Acute Myeloid Leukemia | Phase 2 | Terminated | 67 | Investigational Site Number :0760013 · Investigational Site Number :0760006 · Investigational Site Number :0760007 e mais 4 | 2019-08-06 – 2023-05-26 |
| [NCT01549301](https://clinicaltrials.gov/study/NCT01549301) | Evaluation of Pharmacokinetic and Pharmacodynamic Parameters of Filgrastim (G-CSF)Produced by Blausiegel Indústria e Comércio Ltda. Compared to Granul… | Phase 1 | Completed | 128 | LAL Clinica Pesquisa e Desenvolvimento Ltda | 2012-08 – 2013-09 |
| [NCT04584112](https://clinicaltrials.gov/study/NCT04584112) | A Study of the Safety, Efficacy, and Pharmacokinetics of Tiragolumab in Combination With Atezolizumab and Chemotherapy in Participants With Triple-Neg… | Phase 1 | Completed | 83 | Hospital Sao Rafael - HSR · Hospital Araujo Jorge; Departamento de Ginecologia E Mama · Hospital Sírio-Libanês e mais 1 | 2020-09-28 – 2023-03-08 |

Fonte: ClinicalTrials.gov (filtro AREA[LocationCountry]Brazil AND AREA[StudyType]INTERVENTIONAL); 9 registros encontrados, 9 exibidos, em ordem de fase e número de participantes. Consultado em 2026-12-25.

<!-- review:end br-lt-20261225-filgrastim-1 -->

## Informações de Comercialização no Brasil

<!-- licenses:begin -->

| Registro | Produto | Empresa detentora | Situação |
|------|------|------|------|
| 100431165 | FIPRIMA | EUROFARMA LABORATORIOS S.A. | Ativo |
| 100470598 | ZARZIO | SANDOZ DO BRASIL INDÚSTRIA FARMACÊUTICA LTDA | Ativo |
| 102440006 | GRANULOKINE | AMGEN BIOTECNOLOGIA DO BRASIL LTDA. | Ativo |
| 105730537 | FILGRASTIM | ACHÉ LABORATÓRIOS FARMACÊUTICOS S.A | Ativo |
| 116370058 | FILGRASTINE | BLAU FARMACÊUTICA S.A. | Ativo |
| 155370095 | FIL | ACCORD FARMACÊUTICA LTDA | Ativo |
| 100430663 | GRANULEN | EUROFARMA LABORATORIOS S.A. | Cancelado |
| 101000541 | GRANULOKINE | PRODUTOS ROCHE QUÍMICOS E FARMACÊUTICOS S.A. | Cancelado |
| 106460140 | LEUCIN | LABORATORIO QUIMICO FARMACEUTICO BERGAMO LTDA | Cancelado |
| 106460170 | MYOGRAF | LABORATORIO QUIMICO FARMACEUTICO BERGAMO LTDA | Cancelado |
| 112130176 | FILGRASTIM | BIOSINTÉTICA FARMACÊUTICA LTDA | Cancelado |
| 123610054 | IOR LEUKOCIM | UCB BIOPHARMA LTDA. | Cancelado |
| 151430004 | GRANOMAX | DR. REDDYS FARMACÊUTICA DO BRASIL LTDA | Cancelado |
| 155730013 | TEVAGRASTIM | TEVA FARMACÊUTICA LTDA. | Cancelado |

<!-- licenses:end -->

<!-- review:begin br-lf-20261225-filgrastim-1 -->

## Resumo dos fatos dos registros no Brasil

Esta tabela é gerada pelo programa a partir dos dados abertos de medicamentos da ANVISA usados neste relatório. Os dados de Filgrastim têm 14 registros: 6 vigente(s) e 8 cancelado(s). Os números da tabela contam apenas os registros vigentes, e o texto da coluna de itens é transcrito da ANVISA, sem tradução.

| Categoria | Item (como consta na ANVISA) | Registros vigentes |
|------|------|------|
| Classe terapêutica | OUTROS PRODUTOS QUE ATUAM NO SANGUE E HEMATOPOIESE | 6 |
| Categoria regulatória | Biológico | 6 |
| Composição | Monofármaco | 6 |
| Empresa detentora | 61190096000192 - EUROFARMA LABORATORIOS S.A. | 1 |
| Empresa detentora | 61286647000116 - SANDOZ DO BRASIL INDÚSTRIA FARMACÊUTICA LTDA | 1 |
| Empresa detentora | 18774815000193 - AMGEN BIOTECNOLOGIA DO BRASIL LTDA. | 1 |
| Empresa detentora | 60659463002992 - ACHÉ LABORATÓRIOS FARMACÊUTICOS S.A | 1 |
| Empresa detentora | 58430828000160 - BLAU FARMACÊUTICA S.A. | 1 |
| Empresa detentora | mais 1 itens | 1 |

Fonte: dados abertos de medicamentos da ANVISA, conforme os dados usados neste relatório; contagem sobre 6 registros vigentes. O programa recalcula esta tabela sempre que os dados de registro mudam. Consultado em 2026-12-25.

<!-- review:end br-lf-20261225-filgrastim-1 -->

## Considerações de Segurança

**Interações Medicamentosas:** a consulta de interações foi concluída e identificou 100 interações no total. Os principais exemplos listados, todos de gravidade **moderada** (fonte: DDInter), incluem:

- Radiofármacos e anticorpos radiomarcados: iobenguano (I-131), fludesoxiglicose (18F), ibritumomabe tiuxetana, tositumomabe (I-131) e tositumomabe
- Quimioterápicos e antineoplásicos: levamisol, trimetrexato, mercaptopurina, paclitaxel, altretamina, trióxido de arsênio, asparaginase (E. coli), azacitidina, bendamustina
- Inibidores de quinase e outros alvos: abemaciclibe, acalabrutinibe, avapritinibe
- Imunoterapias e conjugados: aldesleucina, alentuzumabe, belantamabe mafodotina

Para advertências e contraindicações, consulte a bula.

## Conclusão e Próximos Passos

**Decisão: Hold**

**Justificativa:**
- A previsão para distúrbio de liberação primário das plaquetas é apenas computacional (L5), sem ensaios nem literatura, e não há mecanismo plausível que ligue o G-CSF a defeitos intrínsecos da função plaquetária.

**Para prosseguir, é necessário:**
- Obter os dados de mecanismo de ação (MOA) para permitir análise da ligação mecanística
- Obter advertências e contraindicações da bula (ANVISA), indispensáveis para a triagem de segurança
- Realizar revisão sistemática da literatura e estudos pré-clínicos que sustentem um papel do filgrastim em distúrbios plaquetários
- Esclarecer a situação regulatória no Brasil
- Se houver interesse em outra indicação, priorizar o distúrbio hemorrágico do tipo plaquetário (posição 10, L4), embora a evidência seja apenas indireta, via contexto de transplante

<!-- review:begin br-lic-20261106-filgrastim-1 -->

> **Correção de verificação (2026-11-06)**: Texto original: “Esclarecer a situação regulatória no Brasil, já que não há registros ativos” Removido: a afirmação de que os registros estariam cancelados, vencidos ou inválidos não correspondia aos dados de registro (dados abertos de medicamentos da ANVISA, em 2026-11-06). Os números atualizados de registros estão no resumo rápido e nas informações de comercialização. Fonte: [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv).

<!-- review:end br-lic-20261106-filgrastim-1 -->

<!-- review:begin log -->

## Registro de verificação

Abaixo está o registro de verificação desta página: afirmações conferidas com os dados oficiais de registro (dados abertos de medicamentos da ANVISA). As correções se limitam a fatos básicos; as previsões do modelo, os níveis de evidência e as conclusões não foram reescritos. A frase que dizia não haver dados sobre o mecanismo de ação foi substituída por um trecho da bula oficial ou da base de dados citada (com tradução não oficial).

| Data da verificação | Item | Ação | Fonte |
|------|------|------|------|
| 2026-11-06 | Removido: “já que não há registros ativos” | Corrigido (revisado em 2026-11-24; versão anterior guardada no registro) | [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-11-19 | Frase “não há dados sobre o mecanismo de ação” substituída por trecho da bula dos EUA | Frase sobre a falta de dados do mecanismo de ação substituída por um trecho com fonte | [DailyMed: Releuko (filgrastim) prescribing information, Amneal Pharmaceuticals LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=74e1ec6e-1630-4654-895c-2bd355f939e7) |
| 2026-12-25 | Resumo dos fatos dos registros da ANVISA no Brasil (contagem sobre 6 registros vigentes) | Seção com fontes acrescentada | [ANVISA — dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-12-25 | Ensaios registrados no Brasil: 9 (selecionados no ClinicalTrials.gov pelo país do centro de pesquisa) | Seção com fontes acrescentada | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Aviso de isenção de responsabilidade

Este conteúdo é apenas para fins de pesquisa e não constitui aconselhamento médico.
É necessária validação clínica antes de qualquer aplicação clínica.

---


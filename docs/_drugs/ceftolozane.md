---
layout: default
title: Ceftolozane
parent: Apenas Predição do Modelo (L5)
nav_order: 210
evidence_level: L5
indication_count: 10
last_modified_at: 2026-11-24
description: "Ceftolozane: nova indicação prevista, Uretrite por Ureaplasma (Ureaplasma urethritis) (nível de evidência L5). Indicação original: Outras cefalosporinas e penêmicos"
monitor_inn: "ceftolozane"
predicted_indications: ["Ureaplasma urethritis", "gonococcal urethritis", "uterine inflammatory disease", "xanthogranulomatous pyelonephritis", "polyclonal hyperviscosity syndrome", "hyperamylasemia", "urogenital tuberculosis", "congenital analbuminemia", "blood group incompatibility", "premalignant hematological system disease"]
---

# Ceftolozane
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

## Ceftolozana: De outras cefalosporinas e penêmicos para uretrite por Ureaplasma
{: .text-alpha }

## Resumo em Uma Frase

Ceftolozana é um antibiótico beta-lactâmico (cefalosporina), registrado na ANVISA na categoria "outras cefalosporinas e penêmicos".
O modelo TxGNN prevê que pode ser eficaz para **Uretrite por Ureaplasma (Ureaplasma urethritis)**, mas **não há ensaios clínicos nem publicações** que apoiem essa previsão. Além disso, a plausibilidade biológica é muito baixa.

## Visão Geral Rápida

| Item | Conteúdo |
|------|------|
| Indicação Original | Outras cefalosporinas e penêmicos |
| Nova Indicação Prevista | Uretrite por Ureaplasma (Ureaplasma urethritis) |
| Pontuação de Previsão TxGNN | 0,9989 |
| Nível de Evidência | L5 |
| Situação no Mercado Brasileiro | Comercializado (registros ativos: 1 de 2) |
| Número de Registros | 2 (ativos: 1) |
| Decisão Recomendada | Hold |

## Por que Esta Previsão é Razoável?

Segundo o ChEMBL (EMBL-EBI), o mecanismo de ação registrado para Ceftolozane é (tradução não oficial): “Inibidor da proteína de ligação à penicilina bacteriana”. Texto original em inglês: "Bacterial penicillin-binding protein inhibitor" ([ChEMBL CHEMBL1213250 (ceftolozane sulfate): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1213250), CC BY-SA 3.0; acessado em 2026-12-01). Segundo informações conhecidas, a ceftolozana é uma cefalosporina que inibe a síntese da parede celular bacteriana, otimizada para *Pseudomonas aeruginosa* e bacilos Gram-negativos multirresistentes. Está disponível apenas como combinação intravenosa com tazobactam.

**Neste caso, a previsão não parece razoável.** As espécies de *Ureaplasma* não possuem parede celular, de modo que os beta-lactâmicos são esperados como intrinsecamente ineficazes. A pontuação alta vem do modelo TxGNN (deep learning) e pode refletir semelhanças que o modelo aprendeu entre doenças relacionadas, como a classe "uretrite", e não evidência biológica.

Outras previsões do modelo também foram avaliadas. Uretrite gonocócica e doença inflamatória uterina têm vínculo apenas indireto, por efeito de classe, e já existem tratamentos de primeira linha estabelecidos. Pielonefrite xantogranulomatosa tem relação indireta com infecções urinárias, mas exige tratamento cirúrgico. Já as demais previsões (síndrome de hiperviscosidade policlonal, hiperamilasemia, tuberculose urogenital, analbuminemia congênita, incompatibilidade de grupo sanguíneo e doença hematológica pré-maligna) não têm base mecanística plausível.

## Evidências de Ensaios Clínicos

Atualmente não há ensaios clínicos relacionados registrados.

## Evidências da Literatura

Para a indicação principal (uretrite por Ureaplasma), atualmente não há literatura relacionada. A única publicação identificada entre as previsões avaliadas refere-se à pielonefrite xantogranulomatosa (previsão de posição 4), e é uma evidência indireta:

| PMID | Ano | Tipo | Periódico | Principais Achados |
|------|-----|------|------|---------|
| [26658652](https://pubmed.ncbi.nlm.nih.gov/26658652/) | 2016 | Revisão | Current Opinion in Infectious Diseases | Revisão geral sobre infecções urinárias febris, incluindo pielonefrite e urossepse; não avalia a ceftolozana diretamente |

<!-- review:begin br-lt-20261225-ceftolozane-1 -->

## Ensaios clínicos registrados no Brasil

Esta tabela lista os ensaios clínicos intervencionais registrados no ClinicalTrials.gov que indicam Ceftolozane como intervenção estudada e que têm pelo menos um centro de pesquisa no Brasil. Ela não é a mesma coisa que a seção “Evidências de Ensaios Clínicos” desta página: aquela seção trata dos ensaios das indicações previstas pelo modelo, sem filtro de país, enquanto esta tabela responde se o medicamento tem ensaios registrados no Brasil. Os títulos dos ensaios e os nomes dos centros são transcritos do registro e não foram traduzidos. O registro de um ensaio não é evidência de que o medicamento funcione para aquela indicação e não altera o nível de evidência nem a recomendação desta página.

| Número de registro | Título do ensaio | Fase | Situação | Participantes | Centro de pesquisa no Brasil | Período |
|------|------|------|------|------|------|------|
| [NCT06342115](https://clinicaltrials.gov/study/NCT06342115) | Ceftolozane/Tazobactam Versus Meropenem for Febrile Neutropenia on Patients Colonized With or at Risk for Infection With Extended Spectrum Beta Lactam… | Phase 4 | Recruiting | 55 | A Beneficência Portuguesa de São Paulo | 2025-03-26 – 2027-12 |
| [NCT03217136](https://clinicaltrials.gov/study/NCT03217136) | MK-7625A Plus Metronidazole Versus Meropenem in Pediatric Participants With Complicated Intra-Abdominal Infection (cIAI) (MK-7625A-035) | Phase 2 | Completed | 94 | Hospital Pequeno Principe ( Site 0200) · Inst de Medicina Integral Professor Fernando Figueira- IMIP ( Site 0201) · Hospital Tacchini ( Site 0203) | 2018-04-03 – 2020-03-16 |

Fonte: ClinicalTrials.gov (filtro AREA[LocationCountry]Brazil AND AREA[StudyType]INTERVENTIONAL); 2 registros encontrados, 2 exibidos, em ordem de fase e número de participantes. Consultado em 2026-12-25.

<!-- review:end br-lt-20261225-ceftolozane-1 -->

## Informações de Comercialização no Brasil

<!-- licenses:begin -->

| Registro | Produto | Empresa detentora | Situação |
|------|------|------|------|
| 101710231 | ZERBAXA | MERCK SHARP & DOHME FARMACEUTICA LTDA. | Ativo |
| 100290200 | ZERBAXA | ORGANON FARMACÊUTICA LTDA. | Cancelado |

<!-- licenses:end -->

<!-- review:begin br-lf-20261225-ceftolozane-1 -->

## Resumo dos fatos dos registros no Brasil

Esta tabela é gerada pelo programa a partir dos dados abertos de medicamentos da ANVISA usados neste relatório. Os dados de Ceftolozane têm 2 registros: 1 vigente(s) e 1 cancelado(s). Os números da tabela contam apenas os registros vigentes, e o texto da coluna de itens é transcrito da ANVISA, sem tradução.

| Categoria | Item (como consta na ANVISA) | Registros vigentes |
|------|------|------|
| Classe terapêutica | OUTRAS CEFALOSPORINAS E PENEMICOS | 1 |
| Categoria regulatória | Novo | 1 |
| Composição | Associação | 1 |
| Empresa detentora | 03560974000118 - MERCK SHARP & DOHME FARMACEUTICA LTDA. | 1 |

Fonte: dados abertos de medicamentos da ANVISA, conforme os dados usados neste relatório; contagem sobre 1 registro vigente. O programa recalcula esta tabela sempre que os dados de registro mudam. Consultado em 2026-12-25.

<!-- review:end br-lf-20261225-ceftolozane-1 -->

## Considerações de Segurança

**Interações Medicamentosas** (11 interações de gravidade moderada identificadas):
- **Aminoglicosídeos**: canamicina, neomicina, estreptomicina, amicacina (inclusive lipossomal) e gentamicina
- **Anticoagulantes**: dicumarol e varfarina
- **Outros**: cloranfenicol, etinilestradiol e ácido micofenólico

Para advertências e contraindicações, consulte a bula.

## Conclusão e Próximos Passos

**Decisão: Hold**

**Justificativa:**
- A previsão se baseia apenas no modelo (L5), sem ensaios clínicos nem literatura. Além disso, a ausência de parede celular no *Ureaplasma* torna o mecanismo da ceftolozana biologicamente implausível.

<!-- review:begin br-lic-20261106-ceftolozane-1 -->

> **Correção de verificação (2026-11-06)**: Texto original: “Além disso, a ausência de parede celular no *Ureaplasma* torna o mecanismo da ceftolozana biologicamente implausível. O único registro no Brasil está cancelado.” Removido: a afirmação de que os registros estariam cancelados, vencidos ou inválidos não correspondia aos dados de registro (dados abertos de medicamentos da ANVISA, em 2026-11-06). Os números atualizados de registros estão no resumo rápido e nas informações de comercialização. Fonte: [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv).

<!-- review:end br-lic-20261106-ceftolozane-1 -->

**Para prosseguir, é necessário:**
- Dados de mecanismo de ação confirmados (DrugBank)
- Advertências e contraindicações extraídas da bula na ANVISA
- Dados de sensibilidade *in vitro* de *Ureaplasma* à ceftolozana, que provavelmente refutariam a hipótese
- Se houver interesse em reposicionamento, priorizar indicações com plausibilidade biológica, como infecções urinárias complicadas ou intra-abdominais por Gram-negativos, e não as previsões de maior pontuação

<!-- review:begin log -->

## Registro de verificação

Abaixo está o registro de verificação desta página: afirmações conferidas com os dados oficiais de registro (dados abertos de medicamentos da ANVISA). As correções se limitam a fatos básicos; as previsões do modelo, os níveis de evidência e as conclusões não foram reescritos. A frase que dizia não haver dados sobre o mecanismo de ação foi substituída por um trecho da bula oficial ou da base de dados citada (com tradução não oficial).

| Data da verificação | Item | Ação | Fonte |
|------|------|------|------|
| 2026-11-06 | Removido: “O único registro no Brasil está cancelado” | Corrigido (revisado em 2026-11-24; versão anterior guardada no registro) | [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-12-01 | Frase “não há dados sobre o mecanismo de ação” substituída por trecho da base de dados ChEMBL | Frase sobre a falta de dados do mecanismo de ação substituída por um trecho com fonte | [ChEMBL CHEMBL1213250 (ceftolozane sulfate): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1213250) |
| 2026-12-25 | Resumo dos fatos dos registros da ANVISA no Brasil (contagem sobre 1 registro vigente) | Seção com fontes acrescentada | [ANVISA — dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-12-25 | Ensaios registrados no Brasil: 2 (selecionados no ClinicalTrials.gov pelo país do centro de pesquisa) | Seção com fontes acrescentada | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Aviso de isenção de responsabilidade

Este conteúdo é apenas para fins de pesquisa e não constitui aconselhamento médico.
É necessária validação clínica antes de qualquer aplicação clínica.

---


---
layout: default
title: Pibrentasvir
parent: Apenas Predição do Modelo (L5)
nav_order: 525
evidence_level: L5
indication_count: 10
last_modified_at: 2026-11-24
monitor_inn: "PIBRENTASVIR"
predicted_indications: ["hepatitis B virus infection", "HIV infectious disease", "hepatitis E virus infection", "hepatitis A virus infection", "hepatitis, viral, animal", "Omsk hemorrhagic fever", "Kyasanur forest disease", "simian immunodeficiency virus infection", "feline acquired immunodeficiency syndrome", "neurodevelopmental disorder with ataxic gait, absent speech, and decreased cortical white matter"]
description: "Pibrentasvir: nova indicação prevista, Infecção pelo vírus da hepatite B (hepatitis B virus infection) (nível de evidência L5). No Brasil, registros na ANVISA: 1 (ativos: 1)"
---

# Pibrentasvir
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

## Pibrentasvir: Infecção pelo vírus da hepatite B (hepatitis B virus infection)
{: .text-alpha }

## Resumo em Uma Frase

Pibrentasvir é um inibidor da proteína viral NS5A, usado em combinação com glecaprevir para tratar a infecção pelo vírus da hepatite C (VHC).
O modelo TxGNN prevê que pode ser eficaz para **infecção pelo vírus da hepatite B (hepatitis B virus infection)**, mas **nenhum ensaio clínico** e **20 publicações** sobre o tema (todas sobre hepatite C, sem dados específicos de hepatite B) apoiam essa previsão. Trata-se, na prática, de um sinal computacional sem respaldo clínico.

## Visão Geral Rápida

| Item | Conteúdo |
|------|------|
| Indicação Original | Não consta nos dados locais |
| Nova Indicação Prevista | Infecção pelo vírus da hepatite B (hepatitis B virus infection) |
| Pontuação de Previsão TxGNN | 0.9984 |
| Nível de Evidência | L5 |
| Situação no Mercado Brasileiro | Comercializado (registros ativos: 1 de 1) |
| Número de Registros | 1 (ativos: 1) |
| Decisão Recomendada | Hold |

## Por que Esta Previsão é Razoável?

Segundo o ChEMBL (EMBL-EBI), o mecanismo de ação registrado para Pibrentasvir é (tradução não oficial): “Inibidor da proteína não estrutural 5A”. Texto original em inglês: "Nonstructural protein 5A inhibitor" ([ChEMBL CHEMBL3545123 (pibrentasvir): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL3545123), CC BY-SA 3.0; acessado em 2026-11-19). Segundo informações conhecidas, o pibrentasvir é um inibidor de NS5A, usado em combinação com o glecaprevir (inibidor da protease NS3/4A), e sua eficácia na hepatite C está bem estabelecida.

A hepatite B e a hepatite C são doenças virais que afetam o fígado, o que explica a proximidade entre elas na rede de conhecimento usada pelo TxGNN. Contudo, essa proximidade é de natureza clínica e semântica, não de alvo molecular. A NS5A é específica do VHC (família Flaviviridae) e não tem homólogo no VHB (família Hepadnaviridae), que se replica por transcrição reversa do RNA pré-genômico e via cccDNA. Portanto, a pontuação alta (0,998) provavelmente reflete a proximidade entre termos de hepatite viral, e não um alvo compartilhado.

A literatura recuperada trata apenas do tratamento da hepatite C. A reativação do VHB em pacientes coinfectados que usam antivirais de ação direta é uma questão de segurança, não de eficácia.

## Evidências de Ensaios Clínicos

Atualmente não há ensaios clínicos relacionados registrados para esta indicação.

## Evidências da Literatura

Nenhuma das publicações recuperadas apresenta dados específicos de hepatite B. As mais relevantes (sem RCT identificado) são:

| PMID | Ano | Tipo | Periódico | Principais Achados |
|------|-----|------|------|---------|
| [31981264](https://pubmed.ncbi.nlm.nih.gov/31981264/) | 2020 | Estudo clínico retrospectivo | J Viral Hepat | Glecaprevir/pibrentasvir em 108 pacientes com hepatite C e doença renal crônica estágio 4–5 em Taiwan, por 8–12 semanas |
| [34092970](https://pubmed.ncbi.nlm.nih.gov/34092970/) | 2021 | Revisão | World J Gastroenterol | Manejo da hepatite viral pediátrica; avanços no tratamento da hepatite C e tratamento da hepatite B ainda longe da cura |
| [30982721](https://pubmed.ncbi.nlm.nih.gov/30982721/) | 2019 | Revisão | Lancet Gastroenterol Hepatol | Infecção por VHC em crianças e adolescentes; antivirais de ação direta transformaram o tratamento |
| [31114957](https://pubmed.ncbi.nlm.nih.gov/31114957/) | 2019 | Revisão (PK/PD) | Clin Pharmacokinet | Considerações farmacocinéticas e farmacodinâmicas dos regimes para hepatite C, incluindo glecaprevir/pibrentasvir |
| [31041789](https://pubmed.ncbi.nlm.nih.gov/31041789/) | 2019 | Revisão | Semin Liver Dis | Retratamento de pacientes com hepatite C após falha de antivirais de ação direta |
| [35579223](https://pubmed.ncbi.nlm.nih.gov/35579223/) | 2022 | Revisão | Eur J Gen Pract | Diagnóstico e tratamento da hepatite C crônica na atenção primária |
| [42127258](https://pubmed.ncbi.nlm.nih.gov/42127258/) | 2026 | Relatório de conferência | Top Antivir Med | Resumo do CROI 2026 sobre hepatite viral, incluindo novos agentes investigacionais para hepatite B |
| [29369303](https://pubmed.ncbi.nlm.nih.gov/29369303/) | 2018 | Relatório de conferência | AIDS Rev | Conferência Internacional sobre Hepatite Viral 2017; carga de VHB e VHC e novos antivirais pangenotípicos para VHC |
| [30964552](https://pubmed.ncbi.nlm.nih.gov/30964552/) | 2019 | Pré-clínico/virologia | Hepatology | Vias evolutivas de resistência do VHC a inibidores de protease |
| [34344581](https://pubmed.ncbi.nlm.nih.gov/34344581/) | 2021 | Relato de caso | J Infect Chemother | Glecaprevir/pibrentasvir em exacerbação de hepatite C crônica induzida por regime com daratumumabe |

<!-- review:begin br-lt-20261225-pibrentasvir-1 -->

## Ensaios clínicos registrados no Brasil

Esta tabela lista os ensaios clínicos intervencionais registrados no ClinicalTrials.gov que indicam Pibrentasvir como intervenção estudada e que têm pelo menos um centro de pesquisa no Brasil. Ela não é a mesma coisa que a seção “Evidências de Ensaios Clínicos” desta página: aquela seção trata dos ensaios das indicações previstas pelo modelo, sem filtro de país, enquanto esta tabela responde se o medicamento tem ensaios registrados no Brasil. Os títulos dos ensaios e os nomes dos centros são transcritos do registro e não foram traduzidos. O registro de um ensaio não é evidência de que o medicamento funcione para aquela indicação e não altera o nível de evidência nem a recomendação desta página.

| Número de registro | Título do ensaio | Fase | Situação | Participantes | Centro de pesquisa no Brasil | Período |
|------|------|------|------|------|------|------|
| [NCT03219216](https://clinicaltrials.gov/study/NCT03219216) | A Study to Evaluate the Efficacy and Safety of Glecaprevir (GLE)/Pibrentasvir (PIB) in Treatment-Naive Adults in Brazil With Chronic Hepatitis C Virus… | Phase 3 | Completed | 100 | Hospital Universitário Cassiano Antônio Moraes - HCUFES /ID# 163512 · Hospital Universitario da Universidade Federal do Maranhao - CEPEC /ID# 163169 · Universidade Estadual de Maringá /ID# 166436 e mais 11 | 2018-06-06 – 2019-03-11 |
| [NCT04042740](https://clinicaltrials.gov/study/NCT04042740) | Glecaprevir/Pibrentasvir Fixed-dose Combination Treatment for Acute Hepatitis C Virus Infection | Phase 2 | Completed | 45 | Instituto de Pesquisa Clinica Evandro Chagas (12101) | 2019-11-20 – 2023-08-22 |

Fonte: ClinicalTrials.gov (filtro AREA[LocationCountry]Brazil AND AREA[StudyType]INTERVENTIONAL); 2 registros encontrados, 2 exibidos, em ordem de fase e número de participantes. Consultado em 2026-12-25.

<!-- review:end br-lt-20261225-pibrentasvir-1 -->

## Informações de Comercialização no Brasil

<!-- licenses:begin -->

| Registro | Produto | Empresa detentora | Situação |
|------|------|------|------|
| 198600013 | MAVIRET | ABBVIE FARMACÊUTICA LTDA. | Ativo |

<!-- licenses:end -->

<!-- review:begin br-lf-20261225-pibrentasvir-1 -->

## Resumo dos fatos dos registros no Brasil

Esta tabela é gerada pelo programa a partir dos dados abertos de medicamentos da ANVISA usados neste relatório. Os dados de Pibrentasvir têm 1 registro: 1 vigente(s) e 0 cancelado(s). Os números da tabela contam apenas os registros vigentes, e o texto da coluna de itens é transcrito da ANVISA, sem tradução.

| Categoria | Item (como consta na ANVISA) | Registros vigentes |
|------|------|------|
| Classe terapêutica | ANTIVIROTICOS | 1 |
| Categoria regulatória | Novo | 1 |
| Composição | Associação | 1 |
| Empresa detentora | 15800545000150 - ABBVIE FARMACÊUTICA LTDA. | 1 |

Fonte: dados abertos de medicamentos da ANVISA, conforme os dados usados neste relatório; contagem sobre 1 registro vigente. O programa recalcula esta tabela sempre que os dados de registro mudam. Consultado em 2026-12-25.

<!-- review:end br-lf-20261225-pibrentasvir-1 -->

## Considerações de Segurança

- **Interações medicamentosas**: não foram encontradas interações nos dados compilados para este relatório.
- Há relatos na literatura de que antivirais de ação direta contra o VHC podem causar reativação do VHB em pacientes coinfectados, o que exige triagem prévia de VHB.

Para as demais informações de segurança, consulte a bula.

## Conclusão e Próximos Passos

**Decisão: Hold**

**Justificativa:**
A previsão para hepatite B não tem ensaios clínicos nem literatura específica e contradiz a lógica mecanística: a NS5A é exclusiva do VHC e não existe no VHB. O sinal parece um artefato de proximidade na rede de conhecimento.

**Para prosseguir, é necessário:**
- Dados do mecanismo de ação (MOA) do pibrentasvir
- Dados de bula (advertências e contraindicações) da ANVISA
- Estudos in vitro de atividade antiviral contra o VHB, antes de qualquer avaliação clínica
- Plano de triagem e monitoramento de reativação do VHB em pacientes coinfectados tratados com antivirais contra VHC

**Observação sobre as demais previsões:** as outras nove previsões de maior pontuação (HIV, hepatite E, hepatite A, hepatite viral animal, febre hemorrágica de Omsk, doença da floresta de Kyasanur, imunodeficiência felina, infecção por SIV e um distúrbio do neurodesenvolvimento) também receberam recomendação **Hold**. Os ensaios ligados ao HIV e à hepatite A são, na verdade, estudos de hepatite C, de modo que não sustentam novas indicações. O pibrentasvir não tem atividade anti-HIV conhecida. O relevante nesse contexto é o manejo de interações com antirretrovirais em pacientes coinfectados.

<!-- review:begin log -->

## Registro de verificação

Abaixo está o registro de verificação desta página: afirmações conferidas com os dados oficiais de registro (dados abertos de medicamentos da ANVISA). As correções se limitam a fatos básicos; as previsões do modelo, os níveis de evidência e as conclusões não foram reescritos. A frase que dizia não haver dados sobre o mecanismo de ação foi substituída por um trecho da bula oficial ou da base de dados citada (com tradução não oficial).

| Data da verificação | Item | Ação | Fonte |
|------|------|------|------|
| 2026-11-19 | Frase “não há dados sobre o mecanismo de ação” substituída por trecho da base de dados ChEMBL | Frase sobre a falta de dados do mecanismo de ação substituída por um trecho com fonte (revisado em 2026-11-20; versão anterior guardada no registro) | [ChEMBL CHEMBL3545123 (pibrentasvir): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL3545123) |
| 2026-12-25 | Resumo dos fatos dos registros da ANVISA no Brasil (contagem sobre 1 registro vigente) | Seção com fontes acrescentada | [ANVISA — dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-12-25 | Ensaios registrados no Brasil: 2 (selecionados no ClinicalTrials.gov pelo país do centro de pesquisa) | Seção com fontes acrescentada | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Aviso de isenção de responsabilidade

Este conteúdo é apenas para fins de pesquisa e não constitui aconselhamento médico.
É necessária validação clínica antes de qualquer aplicação clínica.

---


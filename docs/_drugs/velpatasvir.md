---
layout: default
title: Velpatasvir
parent: Evidência Moderada (L3-L4)
nav_order: 667
evidence_level: L3
indication_count: 10
last_modified_at: 2026-11-24
description: "Velpatasvir: nova indicação prevista, Infecção pelo vírus da hepatite B (hepatitis B virus infection) (nível de evidência L3). Indicação original: Infecção crônica pelo vírus da hepatite C"
monitor_inn: "VELPATASVIR"
predicted_indications: ["hepatitis B virus infection", "hepatitis E virus infection", "hepatitis A virus infection", "hepatitis, viral, animal", "Omsk hemorrhagic fever", "Kyasanur forest disease", "HIV infectious disease", "simian immunodeficiency virus infection", "feline acquired immunodeficiency syndrome", "neurodevelopmental disorder with ataxic gait, absent speech, and decreased cortical white matter"]
---

# Velpatasvir
{: .fs-9 }

Nível de evidência: **L3** | Indicações previstas: **10** 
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

## Velpatasvir: Da hepatite C crônica à infecção pelo vírus da hepatite B
{: .text-alpha }

## Resumo em Uma Frase

Velpatasvir é um inibidor da proteína NS5A do vírus da hepatite C (HCV), originalmente usado no tratamento da infecção crônica pelo HCV.
O modelo TxGNN prevê que pode ser eficaz para **infecção pelo vírus da hepatite B (hepatitis B virus infection)**, mas as evidências atuais são indiretas: há **5 ensaios clínicos** e **20 publicações** associados, todos centrados no HCV ou na coinfecção HCV/HBV, e nenhum demonstra eficácia anti-HBV do velpatasvir.

## Visão Geral Rápida

| Item | Conteúdo |
|------|------|
| Indicação Original | Infecção crônica pelo vírus da hepatite C |
| Nova Indicação Prevista | Infecção pelo vírus da hepatite B (hepatitis B virus infection) |
| Pontuação de Previsão TxGNN | 0,9987 |
| Nível de Evidência | L3 |
| Situação no Mercado Brasileiro | Comercializado (registros ativos: 2 de 2) |
| Número de Registros | 2 (ativos: 2) |
| Decisão Recomendada | Hold |

## Por que Esta Previsão é Razoável?

Segundo o ChEMBL (EMBL-EBI), o mecanismo de ação registrado para Velpatasvir é (tradução não oficial): “Inibidor da proteína não estrutural 5A”. Texto original em inglês: "Nonstructural protein 5A inhibitor" ([ChEMBL CHEMBL3545062 (velpatasvir): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL3545062), CC BY-SA 3.0; acessado em 2026-11-19). Segundo informações conhecidas, o velpatasvir é um inibidor da NS5A do HCV, usado em combinação com sofosbuvir (inibidor da polimerase NS5B), e sua eficácia na hepatite C crônica está bem estabelecida.

A pontuação do TxGNN (modelo de aprendizado profundo) vem do próprio modelo e pode refletir semelhanças que ele aprendeu entre doenças relacionadas, como os vírus hepatotrópicos, e não evidência biológica. Mecanisticamente, a plausibilidade é baixa: o HBV não possui um homólogo da NS5A, e não há atividade anti-HBV estabelecida para o velpatasvir. A pontuação alta deve ser interpretada como uma hipótese computacional.

A relevância clínica real está na **coinfecção HCV/HBV**. Durante o tratamento do HCV com antivirais de ação direta, pode ocorrer reativação do HBV. O ensaio NCT04997564 testa justamente o uso profilático de tenofovir alafenamida (TAF) junto com sofosbuvir/velpatasvir para prevenir essa reativação. Isso apoia o manejo de segurança em pacientes coinfectados, e não a eficácia do velpatasvir contra o HBV.

## Evidências de Ensaios Clínicos

| Número do Ensaio | Fase | Status | Participantes | Principais Achados |
|---------|------|------|------|---------|
| [NCT04997564](https://clinicaltrials.gov/study/NCT04997564) | Phase 4 | Desconhecido | 120 | Sofosbuvir/velpatasvir por 12 semanas com TAF profilático em coinfecção HCV/HBV (com ou sem cirrose compensada) na China; foco na prevenção da reativação do HBV |
| [NCT02836925](https://clinicaltrials.gov/study/NCT02836925) | Phase 2 | Concluído | 40 | Ledipasvir/sofosbuvir ou sofosbuvir/velpatasvir em linfomas de células B indolentes associados ao HCV; relação com HBV apenas por coinfecção |
| [NCT03549312](https://clinicaltrials.gov/study/NCT03549312) | Phase 4 | Desconhecido | 25 | Estudo piloto de troca de esquema antirretroviral e tratamento do HCV com SOF/VEL em coinfectados HIV-HCV; o componente TAF tem atividade anti-HBV, mas o velpatasvir não é avaliado para HBV |
| [NCT03579576](https://clinicaltrials.gov/study/NCT03579576) | N/A | Concluído | 803 | Projeto demonstrativo de tratamento simplificado do HCV em Mianmar, sem desfecho de eficácia anti-HBV |
| [NCT07560046](https://clinicaltrials.gov/study/NCT07560046) | Phase 4 | Ainda não recrutando | 1280 | Ensaio randomizado em clusters de teste e tratamento do HCV no ponto de atendimento; sem evidência para HBV |

## Evidências da Literatura

| PMID | Ano | Tipo | Periódico | Principais Achados |
|------|-----|------|------|---------|
| [31542053](https://pubmed.ncbi.nlm.nih.gov/31542053/) | 2019 | Relato de caso | J Med Case Rep | Reativação do HBV, sustentada por mutante de escape do HBsAg, em paciente anti-HBc positivo durante tratamento com sofosbuvir/velpatasvir |
| [39735164](https://pubmed.ncbi.nlm.nih.gov/39735164/) | 2024 | Estudo de vida real | J Virus Erad | Efetividade e segurança de SOF/VEL em pacientes chineses, incluindo subgrupos com coinfecção HCV/HBV |
| [35248213](https://pubmed.ncbi.nlm.nih.gov/35248213/) | 2022 | Estudo de braço único | Lancet Gastroenterol Hepatol | SOF/VEL em pacientes virgens de tratamento com HCV em Ruanda (SHARED-3) |
| [34092970](https://pubmed.ncbi.nlm.nih.gov/34092970/) | 2021 | Revisão | World J Gastroenterol | Hepatites virais pediátricas: antivirais de ação direta disponíveis para HCV e tratamento do HBV, ainda distante da cura |
| [35579223](https://pubmed.ncbi.nlm.nih.gov/35579223/) | 2022 | Revisão | Eur J Gen Pract | Diagnóstico e tratamento da hepatite C crônica |
| [31041789](https://pubmed.ncbi.nlm.nih.gov/31041789/) | 2019 | Revisão | Semin Liver Dis | Retratamento de pacientes com HCV após falha de antivirais de ação direta |

<!-- review:begin br-lt-20261225-velpatasvir-1 -->

## Ensaios clínicos registrados no Brasil

Esta tabela lista os ensaios clínicos intervencionais registrados no ClinicalTrials.gov que indicam Velpatasvir como intervenção estudada e que têm pelo menos um centro de pesquisa no Brasil. Ela não é a mesma coisa que a seção “Evidências de Ensaios Clínicos” desta página: aquela seção trata dos ensaios das indicações previstas pelo modelo, sem filtro de país, enquanto esta tabela responde se o medicamento tem ensaios registrados no Brasil. Os títulos dos ensaios e os nomes dos centros são transcritos do registro e não foram traduzidos. O registro de um ensaio não é evidência de que o medicamento funcione para aquela indicação e não altera o nível de evidência nem a recomendação desta página.

| Número de registro | Título do ensaio | Fase | Situação | Participantes | Centro de pesquisa no Brasil | Período |
|------|------|------|------|------|------|------|
| [NCT03512210](https://clinicaltrials.gov/study/NCT03512210) | Monitoring SOF/VEL in Treatment Naïve, HCV Participants With Active Infection | Phase 4 | Completed | 400 | Hospital Nossa Senhora da Conceicao CRS (12201) · Instituto de Pesquisa Clinica Evandro Chagas (12101) | 2018-10-22 – 2021-02-28 |
| [NCT04039698](https://clinicaltrials.gov/study/NCT04039698) | Monitoring of Hepatitis C Treatment Using Telemedicine - a Clinical Trial in Public Health System in Brazil | N/A | Unknown | 144 | Hospital de Clínicas de Porto Alegre | 2019-08-23 – 2021-11 |

Fonte: ClinicalTrials.gov (filtro AREA[LocationCountry]Brazil AND AREA[StudyType]INTERVENTIONAL); 2 registros encontrados, 2 exibidos, em ordem de fase e número de participantes. Consultado em 2026-12-25.

<!-- review:end br-lt-20261225-velpatasvir-1 -->

## Informações de Comercialização no Brasil

<!-- licenses:begin -->

| Registro | Produto | Empresa detentora | Situação |
|------|------|------|------|
| 109290003 | EPCLUSA | GILEAD SCIENCES FARMACEUTICA DO BRASIL LTDA | Ativo |
| 109290010 | VOSEVI | GILEAD SCIENCES FARMACEUTICA DO BRASIL LTDA | Ativo |

<!-- licenses:end -->

<!-- review:begin br-lf-20261225-velpatasvir-1 -->

## Resumo dos fatos dos registros no Brasil

Esta tabela é gerada pelo programa a partir dos dados abertos de medicamentos da ANVISA usados neste relatório. Os dados de Velpatasvir têm 2 registros: 2 vigente(s) e 0 cancelado(s). Os números da tabela contam apenas os registros vigentes, e o texto da coluna de itens é transcrito da ANVISA, sem tradução.

| Categoria | Item (como consta na ANVISA) | Registros vigentes |
|------|------|------|
| Classe terapêutica | ANTIVIRAIS | 1 |
| Classe terapêutica | ANTIVIRAIS DE AÇÃO DIRETA | 1 |
| Categoria regulatória | Novo | 2 |
| Composição | Associação | 2 |
| Empresa detentora | 15670288000189 - GILEAD SCIENCES FARMACEUTICA DO BRASIL LTDA | 2 |

Fonte: dados abertos de medicamentos da ANVISA, conforme os dados usados neste relatório; contagem sobre 2 registros vigentes. O programa recalcula esta tabela sempre que os dados de registro mudam. Consultado em 2026-12-25.

<!-- review:end br-lf-20261225-velpatasvir-1 -->

## Considerações de Segurança

- **Interações Medicamentosas**: foram identificadas 57 interações no total; entre as listadas, as de gravidade **maior** envolvem a dexametasona e os inibidores da bomba de prótons (dexlansoprazol, esomeprazol, lansoprazol, omeprazol, pantoprazol e rabeprazol). As de gravidade **moderada** incluem antiácidos (hidróxido de alumínio, carbonato de cálcio, magaldrato, compostos de magnésio), antagonistas H2 (cimetidina, famotidina, nizatidina) e naldemedina. As de gravidade **menor** incluem fidaxomicina, naloxegol e prucaloprida.
- **Risco de reativação do HBV**: em pacientes coinfectados, há relatos de reativação do HBV durante o tratamento do HCV com antivirais de ação direta, o que exige triagem e monitoramento.

Para advertências e contraindicações, consulte a bula.

## Conclusão e Próximos Passos

**Decisão: Hold**

**Justificativa:**
- Não há evidência de que o velpatasvir tenha atividade contra o HBV, que não possui alvo NS5A. Os ensaios e as publicações associados tratam do HCV ou da coinfecção HCV/HBV, e a pontuação alta do TxGNN vem do modelo (aprendizado profundo) e pode refletir semelhanças aprendidas entre doenças relacionadas, não evidência biológica. Além disso, o fármaco tem registros na ANVISA (situação e números atualizados no resumo rápido e na tabela de registros).

<!-- review:begin br-lic-20261201s-velpatasvir-1 -->

> **Correção de verificação (2026-12-01)**: Texto original: “Além disso, o fármaco está comercializado no Brasil, com 2 licenças válidas de 2.” Removidos números ou situação fixos dos registros (revisão de 2026-12-01): mudam com os dados semanais da ANVISA; os números e a situação atualizados estão no resumo rápido e na tabela de registros da seção de comercialização. Fonte: [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv).

<!-- review:end br-lic-20261201s-velpatasvir-1 -->

**Para prosseguir, é necessário:**
- Estudos pré-clínicos in vitro de atividade anti-HBV do velpatasvir
- Dados detalhados do mecanismo de ação (MOA)
- Obtenção e análise da bula da ANVISA (advertências e contraindicações), se houver registro futuro
- Resultados do NCT04997564 para orientar o manejo da reativação do HBV em coinfectados
- Definição do cenário regulatório no Brasil

<!-- review:begin br-lic-20261106-velpatasvir-1 -->

> **Correção de verificação (2026-11-06)**: Texto original: “Definição do cenário regulatório no Brasil, já que não há registro vigente” Removido: a afirmação de que os registros estariam cancelados, vencidos ou inválidos não correspondia aos dados de registro (dados abertos de medicamentos da ANVISA, em 2026-11-06). Os números atualizados de registros estão no resumo rápido e nas informações de comercialização. Fonte: [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv).

<!-- review:end br-lic-20261106-velpatasvir-1 -->

<!-- review:begin log -->

## Registro de verificação

Abaixo está o registro de verificação desta página: afirmações conferidas com os dados oficiais de registro (dados abertos de medicamentos da ANVISA). As correções se limitam a fatos básicos; as previsões do modelo, os níveis de evidência e as conclusões não foram reescritos. A frase que dizia não haver dados sobre o mecanismo de ação foi substituída por um trecho da bula oficial ou da base de dados citada (com tradução não oficial).

| Data da verificação | Item | Ação | Fonte |
|------|------|------|------|
| 2026-11-06 | Removido: “já que não há registro vigente” | Corrigido (revisado em 2026-11-24; versão anterior guardada no registro) | [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-11-19 | Frase “não há dados sobre o mecanismo de ação” substituída por trecho da base de dados ChEMBL | Frase sobre a falta de dados do mecanismo de ação substituída por um trecho com fonte (revisado em 2026-11-20; versão anterior guardada no registro) | [ChEMBL CHEMBL3545062 (velpatasvir): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL3545062) |
| 2026-12-01 | „Além disso, o fármaco está comercializado no Brasil, com 2 licenças válidas de 2.“ → „Além disso, o fármaco tem registros na ANVISA (situação e números atualizados no resumo rá“ | Corrigido | [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-12-25 | Resumo dos fatos dos registros da ANVISA no Brasil (contagem sobre 2 registros vigentes) | Seção com fontes acrescentada | [ANVISA — dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-12-25 | Ensaios registrados no Brasil: 2 (selecionados no ClinicalTrials.gov pelo país do centro de pesquisa) | Seção com fontes acrescentada | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Aviso de isenção de responsabilidade

Este conteúdo é apenas para fins de pesquisa e não constitui aconselhamento médico.
É necessária validação clínica antes de qualquer aplicação clínica.

---


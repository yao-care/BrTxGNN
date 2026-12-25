---
layout: default
title: Glecaprevir Hidratado
parent: Apenas Predição do Modelo (L5)
nav_order: 442
evidence_level: L5
indication_count: 10
drugbank_id: DB13879
monitor_inn: "Glecaprevir"
predicted_indications: ["HIV infectious disease", "hepatitis B virus infection", "feline acquired immunodeficiency syndrome", "simian immunodeficiency virus infection", "hepatitis E virus infection", "hepatitis, viral, animal", "hepatitis A virus infection", "Omsk hemorrhagic fever", "Kyasanur forest disease", "neurodevelopmental disorder with ataxic gait, absent speech, and decreased cortical white matter"]
last_modified_at: 2026-12-22
description: "Glecaprevir Hidratado: nova indicação prevista, Infecção pelo HIV (HIV infectious disease) (nível de evidência L5). No Brasil, registros na ANVISA: 1 (ativos: 1)"
---

# Glecaprevir Hidratado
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

## Glecaprevir Hidratado: Infecção pelo HIV (HIV infectious disease)
{: .text-alpha }

## Resumo em Uma Frase

Glecaprevir hidratado é um inibidor da protease NS3/4A do vírus da hepatite C, usado em combinação fixa com pibrentasvir.
O modelo TxGNN prevê que pode ser eficaz para **Infecção pelo HIV (HIV infectious disease)**, mas os **7 ensaios clínicos** listados avaliam a cura da hepatite C, inclusive em pessoas coinfectadas com HIV, e não desfechos de HIV. Nenhuma das publicações recuperadas estuda o HIV como alvo terapêutico do fármaco.

## Visão Geral Rápida

| Item | Conteúdo |
|------|------|
| Indicação Original | Não consta nos dados locais |
| Nova Indicação Prevista | Infecção pelo HIV (HIV infectious disease) |
| Pontuação de Previsão TxGNN | 0.9987 |
| Nível de Evidência | L5 |
| Situação no Mercado Brasileiro | Comercializado (registros ativos: 1 de 1) |
| Número de Registros | 1 (ativos: 1) |
| Decisão Recomendada | Hold |

## Por que Esta Previsão é Razoável?

Segundo o ChEMBL (EMBL-EBI), o mecanismo de ação registrado para Glecaprevir Hidratado é (tradução não oficial): “Inibidor da serina protease NS3/NS4A do vírus da hepatite C”. Texto original em inglês: "Hepatitis C virus serine protease, NS3/NS4A inhibitor" ([ChEMBL CHEMBL3545363 (glecaprevir): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL3545363), CC BY-SA 3.0; acessado em 2026-12-21). Pelo conhecimento disponível, o glecaprevir inibe a protease NS3/4A do HCV e o pibrentasvir, seu parceiro na combinação, inibe a proteína NS5A do HCV. Nenhum dos dois tem alvo direto conhecido no HIV, portanto não há suporte para um mecanismo antiviral direto contra esse vírus.

A pontuação alta do modelo provavelmente reflete proximidade na rede de relações com outros antivirais, e não um efeito demonstrado sobre o HIV. Os ensaios clínicos incluem pessoas com coinfecção HIV/HCV, mas medem a cura da hepatite C (resposta virológica sustentada), de modo que são evidência apenas indireta.

Como nenhum estudo citado avalia diretamente o HIV como doença-alvo do fármaco, o nível de evidência é L5 (apenas previsão do modelo).

## Evidências de Ensaios Clínicos

| Número do Ensaio | Fase | Status | Participantes | Principais Achados |
|---------|------|------|------|---------|
| [NCT07040319](https://clinicaltrials.gov/study/NCT07040319) | Phase 1/2 | Recrutando | 30 | Farmacocinética e segurança de glecaprevir/pibrentasvir iniciado na gestação em mulheres com hepatite C, com ou sem HIV |
| [NCT03823911](https://clinicaltrials.gov/study/NCT03823911) | Phase 4 | Concluído | 87 | Risco cardiovascular após erradicação do HCV em pessoas com HIV e HCV, comparado a controles com HIV isolado |
| [NCT02738138](https://clinicaltrials.gov/study/NCT02738138) | Phase 3 | Concluído | 153 | EXPEDITION-2: eficácia e segurança em adultos com hepatite C (genótipos 1–6) e coinfecção HIV-1 |
| [NCT03222583](https://clinicaltrials.gov/study/NCT03222583) | Phase 3 | Concluído | 546 | Estudo controlado por placebo em asiáticos sem cirrose com hepatite C, com ou sem coinfecção HIV |
| [NCT03235349](https://clinicaltrials.gov/study/NCT03235349) | Phase 3 | Concluído | 160 | Eficácia e segurança em asiáticos com hepatite C e cirrose compensada, com ou sem coinfecção HIV |
| [NCT04042740](https://clinicaltrials.gov/study/NCT04042740) | Phase 2 | Concluído | 45 | Tratamento de 4 semanas na hepatite C aguda, com ou sem coinfecção HIV-1 (PURGE-C) |
| [NCT02634008](https://clinicaltrials.gov/study/NCT02634008) | Phase 3 | Concluído | 83 | Estudo-piloto em hepatite C recém-adquirida, com ou sem HIV, usando regime mais antigo ou glecaprevir/pibrentasvir |

Todos esses estudos têm como desfecho a hepatite C; nenhum mede resposta do HIV.

## Evidências da Literatura

| PMID | Ano | Tipo | Periódico | Principais Achados |
|------|-----|------|------|---------|
| [37671831](https://pubmed.ncbi.nlm.nih.gov/37671831/) | 2023 | Estudo de prática clínica | J Antimicrob Chemother | Resposta ao glecaprevir/pibrentasvir em pacientes coinfectados HIV/HCV fora de ensaios clínicos |
| [41297677](https://pubmed.ncbi.nlm.nih.gov/41297677/) | 2026 | Fase IIIb, braço único | J Hepatol | Eficácia e segurança de 8 semanas de glecaprevir/pibrentasvir na hepatite C aguda |
| [31652357](https://pubmed.ncbi.nlm.nih.gov/31652357/) | 2020 | Estudo clínico de braço único | Hepatology | Glecaprevir/pibrentasvir por 6 semanas em infecção recente pelo HCV |
| [32754824](https://pubmed.ncbi.nlm.nih.gov/32754824/) | 2020 | Coorte de vida real | Adv Ther | Regime de 8 semanas em pacientes sem tratamento prévio com cirrose compensada |
| [29427485](https://pubmed.ncbi.nlm.nih.gov/29427485/) | 2018 | Revisão | Liver Int | Antivirais pangenotípicos em populações especiais, incluindo coinfecção HIV/HCV |
| [30499343](https://pubmed.ncbi.nlm.nih.gov/30499343/) | 2019 | Revisão | Future Microbiol | Glecaprevir/pibrentasvir no tratamento da hepatite C crônica |
| [30090878](https://pubmed.ncbi.nlm.nih.gov/30090878/) | 2018 | Revisão | Drugs Today | Combinação fixa em adultos com hepatite C crônica |

A literatura trata de hepatite C; a coinfecção HIV/HCV aparece apenas como população especial.

<!-- review:begin br-lt-20261225-glecaprevir_hidratado-1 -->

## Ensaios clínicos registrados no Brasil

Esta tabela lista os ensaios clínicos intervencionais registrados no ClinicalTrials.gov que indicam Glecaprevir Hidratado como intervenção estudada e que têm pelo menos um centro de pesquisa no Brasil. Ela não é a mesma coisa que a seção “Evidências de Ensaios Clínicos” desta página: aquela seção trata dos ensaios das indicações previstas pelo modelo, sem filtro de país, enquanto esta tabela responde se o medicamento tem ensaios registrados no Brasil. Os títulos dos ensaios e os nomes dos centros são transcritos do registro e não foram traduzidos. O registro de um ensaio não é evidência de que o medicamento funcione para aquela indicação e não altera o nível de evidência nem a recomendação desta página.

| Número de registro | Título do ensaio | Fase | Situação | Participantes | Centro de pesquisa no Brasil | Período |
|------|------|------|------|------|------|------|
| [NCT03219216](https://clinicaltrials.gov/study/NCT03219216) | A Study to Evaluate the Efficacy and Safety of Glecaprevir (GLE)/Pibrentasvir (PIB) in Treatment-Naive Adults in Brazil With Chronic Hepatitis C Virus… | Phase 3 | Completed | 100 | Hospital Universitário Cassiano Antônio Moraes - HCUFES /ID# 163512 · Hospital Universitario da Universidade Federal do Maranhao - CEPEC /ID# 163169 · Universidade Estadual de Maringá /ID# 166436 e mais 11 | 2018-06-06 – 2019-03-11 |
| [NCT04042740](https://clinicaltrials.gov/study/NCT04042740) | Glecaprevir/Pibrentasvir Fixed-dose Combination Treatment for Acute Hepatitis C Virus Infection | Phase 2 | Completed | 45 | Instituto de Pesquisa Clinica Evandro Chagas (12101) | 2019-11-20 – 2023-08-22 |

Fonte: ClinicalTrials.gov (filtro AREA[LocationCountry]Brazil AND AREA[StudyType]INTERVENTIONAL); 2 registros encontrados, 2 exibidos, em ordem de fase e número de participantes. Consultado em 2026-12-25.

<!-- review:end br-lt-20261225-glecaprevir_hidratado-1 -->

## Informações de Comercialização no Brasil

<!-- licenses:begin -->

| Registro | Produto | Empresa detentora | Situação |
|------|------|------|------|
| 198600013 | MAVIRET | ABBVIE FARMACÊUTICA LTDA. | Ativo |

<!-- licenses:end -->

O registro listado é de um produto em combinação (glecaprevir + pibrentasvir) e está válido. Ele não descreve a situação regulatória do glecaprevir como ingrediente isolado.

## Citotoxicidade

Não se aplica: o fármaco é um antiviral, não um antineoplásico.

<!-- review:begin br-lf-20261225-glecaprevir_hidratado-1 -->

## Resumo dos fatos dos registros no Brasil

Esta tabela é gerada pelo programa a partir dos dados abertos de medicamentos da ANVISA usados neste relatório. Os dados de Glecaprevir Hidratado têm 1 registro: 1 vigente(s) e 0 cancelado(s). Os números da tabela contam apenas os registros vigentes, e o texto da coluna de itens é transcrito da ANVISA, sem tradução.

| Categoria | Item (como consta na ANVISA) | Registros vigentes |
|------|------|------|
| Classe terapêutica | ANTIVIROTICOS | 1 |
| Categoria regulatória | Novo | 1 |
| Composição | Associação | 1 |
| Empresa detentora | 15800545000150 - ABBVIE FARMACÊUTICA LTDA. | 1 |

Fonte: dados abertos de medicamentos da ANVISA, conforme os dados usados neste relatório; contagem sobre 1 registro vigente. O programa recalcula esta tabela sempre que os dados de registro mudam. Consultado em 2026-12-25.

<!-- review:end br-lf-20261225-glecaprevir_hidratado-1 -->

## Considerações de Segurança

Consulte a bula para informações de segurança.

Observação: a literatura recuperada menciona o risco de reativação do vírus da hepatite B durante o tratamento antiviral de ação direta para hepatite C, ponto que merece atenção em pessoas coinfectadas.

## Conclusão e Próximos Passos

**Decisão: Hold**

**Justificativa:**
- A previsão para HIV não tem mecanismo plausível nem estudo que avalie desfechos de HIV; os ensaios apenas incluem pacientes coinfectados e medem a cura da hepatite C. A evidência é de nível L5.

**Para prosseguir, é necessário:**
- Dados de atividade antiviral *in vitro* do glecaprevir contra o HIV
- Dados do mecanismo de ação e de possível alvo no HIV
- Ensaios com desfechos de HIV (carga viral, reservatório) antes de qualquer consideração clínica
- Revisão da bula da ANVISA para advertências e contraindicações, hoje não disponíveis nos dados compilados

<!-- review:begin log -->

## Registro de verificação

Abaixo está o registro de verificação desta página: afirmações conferidas com os dados oficiais de registro (dados abertos de medicamentos da ANVISA). As correções se limitam a fatos básicos; as previsões do modelo, os níveis de evidência e as conclusões não foram reescritos. A frase que dizia não haver dados sobre o mecanismo de ação foi substituída por um trecho da bula oficial ou da base de dados citada (com tradução não oficial).

| Data da verificação | Item | Ação | Fonte |
|------|------|------|------|
| 2026-12-21 | Frase “não há dados sobre o mecanismo de ação” substituída por trecho da base de dados ChEMBL | Frase sobre a falta de dados do mecanismo de ação substituída por um trecho com fonte | [ChEMBL CHEMBL3545363 (glecaprevir): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL3545363) |
| 2026-12-21 | Frase “não há dados sobre o mecanismo de ação” substituída por trecho da base de dados ChEMBL | Frase sobre a falta de dados do mecanismo de ação substituída por um trecho com fonte | [ChEMBL CHEMBL3545363 (glecaprevir): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL3545363) |
| 2026-12-25 | Resumo dos fatos dos registros da ANVISA no Brasil (contagem sobre 1 registro vigente) | Seção com fontes acrescentada | [ANVISA — dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-12-25 | Ensaios registrados no Brasil: 2 (selecionados no ClinicalTrials.gov pelo país do centro de pesquisa) | Seção com fontes acrescentada | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Aviso de isenção de responsabilidade

Este conteúdo é apenas para fins de pesquisa e não constitui aconselhamento médico.
É necessária validação clínica antes de qualquer aplicação clínica.

---


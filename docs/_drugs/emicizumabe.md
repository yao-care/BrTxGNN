---
layout: default
title: Emicizumabe
parent: Apenas Predição do Modelo (L5)
nav_order: 355
evidence_level: L5
indication_count: 10
drugbank_id: DB13923
monitor_inn: "Emicizumab"
predicted_indications: ["pseudo-von Willebrand disease", "primary release disorder of platelets", "Glanzmann thrombasthenia", "Scott syndrome", "acquired coagulation factor deficiency", "bleeding diathesis due to a collagen receptor defect", "hemorrhagic disorder due to a constitutional thrombocytopenia", "thrombotic thrombocytopenic purpura", "fetal and neonatal alloimmune thrombocytopenia", "flood factor deficiency"]
last_modified_at: 2026-12-22
description: "Emicizumabe: nova indicação prevista, Pseudo-von Willebrand disease (nível de evidência L5). No Brasil, registros na ANVISA: 1 (ativos: 1)"
---

# Emicizumabe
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

## Emicizumabe: Pseudo-von Willebrand disease
{: .text-alpha }

## Resumo em Uma Frase

Emicizumabe é um anticorpo biespecífico que liga os fatores IXa e X, substituindo a função do fator VIII.
O modelo TxGNN prevê que pode ser eficaz para **Deficiência adquirida de fator de coagulação (acquired coagulation factor deficiency)**, com **nenhum ensaio clínico registrado** e **18 publicações** nos dados compilados para este relatório, a maior parte delas dedicada à hemofilia A adquirida.

## Visão Geral Rápida

| Item | Conteúdo |
|------|------|
| Indicação Original | Não consta nos dados locais |
| Nova Indicação Prevista | Pseudo-von Willebrand disease |
| Pontuação de Previsão TxGNN | 0.9999 |
| Nível de Evidência | L5 (ver observação abaixo) |
| Situação no Mercado Brasileiro | Comercializado (registros ativos: 1 de 1) |
| Número de Registros | 1 (ativos: 1) |
| Decisão Recomendada | Proceed with Guardrails |

> **Observação sobre a principal previsão:** O TxGNN indica a previsão como "deficiência adquirida de fator de coagulação" em sentido amplo. As evidências reunidas tratam especificamente da **hemofilia A adquirida**, uma forma dessa categoria. Não há respaldo para deficiências adquiridas de outros fatores (como FV, FX ou FXIII).

## Por que Esta Previsão é Razoável?

Segundo a seção “Mechanism of Action” da bula aprovada pela FDA dos EUA (Prescribing Information) para Emicizumabe (tradução não oficial): “HEMLIBRA liga o fator IX ativado e o fator X, formando uma ponte entre eles, para restaurar a função do fator VIII ativado ausente que é necessária para a hemostasia eficaz.” Texto original em inglês: "HEMLIBRA bridges activated factor IX and factor X to restore the function of missing activated factor VIII that is needed for effective hemostasis." ([DailyMed: Hemlibra (emicizumab) prescribing information, Genentech, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=2483adba-fab6-4d1b-96c5-c195577ed071), versão de 2026-11-13; acessado em 2026-12-21). Pelo conhecimento disponível, o emicizumabe é um anticorpo biespecífico que une o fator IX ativado ao fator X, reproduzindo a função cofatora do fator VIII ativado no complexo tenase.

Na hemofilia A adquirida, autoanticorpos neutralizam o fator VIII. Como o emicizumabe atua de forma independente do fator VIII, ele não é neutralizado por esses inibidores, o que sustenta seu uso como profilaxia hemostática. Esse é o único subtipo em que o mecanismo se aplica de forma plausível.

Para outras deficiências adquiridas de fatores (FV, FX, FXIII), não há justificativa mecanística comparável. A previsão deve ser lida, portanto, como aplicável à hemofilia A adquirida, e não à categoria inteira.

## Evidências de Ensaios Clínicos

Atualmente não há ensaios clínicos relacionados registrados nos dados compilados. Os estudos prospectivos disponíveis (AGEHA e GTH-AHA-EMI) aparecem na seção de literatura.

## Evidências da Literatura

| PMID | Ano | Tipo | Periódico | Principais Achados |
|------|-----|------|------|---------|
| [36696195](https://pubmed.ncbi.nlm.nih.gov/36696195/) | 2023 | Estudo de Fase 3, prospectivo, multicêntrico, aberto (AGEHA) | J Thromb Haemost | Primeiro estudo prospectivo de profilaxia com emicizumabe em hemofilia A adquirida |
| [37858328](https://pubmed.ncbi.nlm.nih.gov/37858328/) | 2023 | Fase 2, braço único, aberto (GTH-AHA-EMI) | Lancet Haematol | Emicizumabe protegeu contra sangramentos e permitiu adiar a imunossupressão nas primeiras 12 semanas |
| [39134043](https://pubmed.ncbi.nlm.nih.gov/39134043/) | 2025 | Análise final do AGEHA | Thromb Haemost | Inclui pacientes inelegíveis à imunossupressão e profilaxia de longo prazo |
| [40795229](https://pubmed.ncbi.nlm.nih.gov/40795229/) | 2025 | Coorte / sobrevida | Blood Adv | Benefício de sobrevida sustentado em 2 anos com adiamento da imunossupressão |
| [38936699](https://pubmed.ncbi.nlm.nih.gov/38936699/) | 2024 | Estudo comparativo | J Thromb Haemost | Compara emicizumabe com terapia imunossupressora no manejo da hemofilia A adquirida |
| [38049124](https://pubmed.ncbi.nlm.nih.gov/38049124/) | 2024 | Recomendações de consenso | Hamostaseologie | Recomendações do grupo GTH-AHA para uso de emicizumabe |
| [39536818](https://pubmed.ncbi.nlm.nih.gov/39536818/) | 2025 | Revisão narrativa | J Thromb Haemost | Abordagem de manejo da hemofilia A adquirida na era do emicizumabe |
| [37276345](https://pubmed.ncbi.nlm.nih.gov/37276345/) | 2023 | Série de casos | Haemophilia | Experiência com emicizumabe em hemofilia A adquirida |
| [31318850](https://pubmed.ncbi.nlm.nih.gov/31318850/) | 2019 | Relato de caso | Am J Case Rep | Uso de emicizumabe em hemofilia A adquirida |
| [40683780](https://pubmed.ncbi.nlm.nih.gov/40683780/) | 2025 | Revisão | Blood Rev | Tendências e avanços no manejo da hemofilia A adquirida |

<!-- review:begin br-lt-20261225-emicizumabe-1 -->

## Ensaios clínicos registrados no Brasil

Esta tabela lista os ensaios clínicos intervencionais registrados no ClinicalTrials.gov que indicam Emicizumabe como intervenção estudada e que têm pelo menos um centro de pesquisa no Brasil. Ela não é a mesma coisa que a seção “Evidências de Ensaios Clínicos” desta página: aquela seção trata dos ensaios das indicações previstas pelo modelo, sem filtro de país, enquanto esta tabela responde se o medicamento tem ensaios registrados no Brasil. Os títulos dos ensaios e os nomes dos centros são transcritos do registro e não foram traduzidos. O registro de um ensaio não é evidência de que o medicamento funcione para aquela indicação e não altera o nível de evidência nem a recomendação desta página.

| Número de registro | Título do ensaio | Fase | Situação | Participantes | Centro de pesquisa no Brasil | Período |
|------|------|------|------|------|------|------|
| [NCT05181618](https://clinicaltrials.gov/study/NCT05181618) | A Study to Evaluate Overall Health, Physical Activity, and Joint Outcomes in Participants With Severe or Moderate Hemophilia A Without Factor VIII Inh… | Phase 4 | Active Not Recruiting | 136 | Hospital das Clinicas - UNICAMP · Hospital das Clínicas Faculdades Médicas de Ribeirão Preto | 2022-06-20 – 2026-12-21 |
| [NCT07416604](https://clinicaltrials.gov/study/NCT07416604) | A Clinical Study to Evaluate the Effects of NXT007 Compared to Emicizumab Prophylaxis in People With Hemophilia A | Phase 3 | Recruiting | 360 | Hospital Das Clinicas da Faculdade de Medicina de Ribeirão Preto - USP · Hemocentro Da UNICAMP | 2026-04-27 – 2032-01-29 |
| [NCT03191799](https://clinicaltrials.gov/study/NCT03191799) | A Study to Evaluate the Safety and Tolerability of Prophylactic Emicizumab in Hemophilia A Patients With Inhibitors | Phase 3 | Completed | 195 | Centro de Hematologia E Hemoterapia Do Parana - Hemepar · Instituto Estadual de Hema · Hospital das Clinicas - UNICAMP e mais 1 | 2017-09-05 – 2020-11-19 |
| [NCT04431726](https://clinicaltrials.gov/study/NCT04431726) | A Study to Evaluate the Efficacy, Safety, Pharmacokinetics, and Pharmacodynamics of Subcutaneous Emicizumab in Participants From Birth to 12 Months of… | Phase 3 | Active Not Recruiting | 55 | Hospital das Clínicas Faculdades Médicas de Ribeirão Preto | 2021-02-04 – 2030-05-18 |

Fonte: ClinicalTrials.gov (filtro AREA[LocationCountry]Brazil AND AREA[StudyType]INTERVENTIONAL); 4 registros encontrados, 4 exibidos, em ordem de fase e número de participantes. Consultado em 2026-12-25.

<!-- review:end br-lt-20261225-emicizumabe-1 -->

## Informações de Comercialização no Brasil

<!-- licenses:begin -->

| Registro | Produto | Empresa detentora | Situação |
|------|------|------|------|
| 101000667 | HEMCIBRA | PRODUTOS ROCHE QUÍMICOS E FARMACÊUTICOS S.A. | Ativo |

<!-- licenses:end -->

<!-- review:begin br-lf-20261225-emicizumabe-1 -->

## Resumo dos fatos dos registros no Brasil

Esta tabela é gerada pelo programa a partir dos dados abertos de medicamentos da ANVISA usados neste relatório. Os dados de Emicizumabe têm 1 registro: 1 vigente(s) e 0 cancelado(s). Os números da tabela contam apenas os registros vigentes, e o texto da coluna de itens é transcrito da ANVISA, sem tradução.

| Categoria | Item (como consta na ANVISA) | Registros vigentes |
|------|------|------|
| Classe terapêutica | OUTROS HEMOSTÁTICOS SISTÊMICOS | 1 |
| Categoria regulatória | Biológico | 1 |
| Composição | Monofármaco | 1 |
| Empresa detentora | 33009945000123 - PRODUTOS ROCHE QUÍMICOS E FARMACÊUTICOS S.A. | 1 |

Fonte: dados abertos de medicamentos da ANVISA, conforme os dados usados neste relatório; contagem sobre 1 registro vigente. O programa recalcula esta tabela sempre que os dados de registro mudam. Consultado em 2026-12-25.

<!-- review:end br-lf-20261225-emicizumabe-1 -->

## Considerações de Segurança

Consulte a bula para informações de segurança.

Um ponto de atenção vem da análise mecanística: foi relatada microangiopatia trombótica com emicizumabe associado a concentrado de complexo protrombínico ativado (aPCC), o que exige cautela com terapias hemostáticas concomitantes.

## Conclusão e Próximos Passos

**Decisão: Proceed with Guardrails**

**Justificativa:**
Dois estudos prospectivos (um de Fase 3 e um de Fase 2) e uma análise final apoiam o emicizumabe na hemofilia A adquirida. No entanto, a previsão do TxGNN é mais ampla do que o que esses estudos demonstram, e nenhum ensaio está registrado para a categoria geral. O nível de evidência deve ser entendido como válido apenas para a hemofilia A adquirida.

**Para prosseguir, é necessário:**
- Delimitar a indicação-alvo à hemofilia A adquirida, excluindo outras deficiências adquiridas de fatores
- Obter e analisar a bula da ANVISA (advertências, contraindicações e interações)
- Complementar os dados de mecanismo de ação
- Definir plano de monitoramento de eventos trombóticos, especialmente com uso concomitante de agentes de bypass
- Verificar o enquadramento regulatório da nova indicação no Brasil

<!-- review:begin log -->

## Registro de verificação

Abaixo está o registro de verificação desta página: afirmações conferidas com os dados oficiais de registro (dados abertos de medicamentos da ANVISA). As correções se limitam a fatos básicos; as previsões do modelo, os níveis de evidência e as conclusões não foram reescritos. A frase que dizia não haver dados sobre o mecanismo de ação foi substituída por um trecho da bula oficial ou da base de dados citada (com tradução não oficial).

| Data da verificação | Item | Ação | Fonte |
|------|------|------|------|
| 2026-12-21 | Frase “não há dados sobre o mecanismo de ação” substituída por trecho da bula dos EUA | Frase sobre a falta de dados do mecanismo de ação substituída por um trecho com fonte | [DailyMed: Hemlibra (emicizumab) prescribing information, Genentech, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=2483adba-fab6-4d1b-96c5-c195577ed071) |
| 2026-12-25 | Resumo dos fatos dos registros da ANVISA no Brasil (contagem sobre 1 registro vigente) | Seção com fontes acrescentada | [ANVISA — dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-12-25 | Ensaios registrados no Brasil: 4 (selecionados no ClinicalTrials.gov pelo país do centro de pesquisa) | Seção com fontes acrescentada | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Aviso de isenção de responsabilidade

Este conteúdo é apenas para fins de pesquisa e não constitui aconselhamento médico.
É necessária validação clínica antes de qualquer aplicação clínica.

---


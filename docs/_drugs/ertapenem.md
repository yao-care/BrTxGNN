---
layout: default
title: Ertapenem
parent: Apenas Predição do Modelo (L5)
nav_order: 296
evidence_level: L5
indication_count: 1
monitor_inn: "ertapenem"
predicted_indications: ["bacterial arthritis"]
last_modified_at: 2026-11-24
description: "Ertapenem: nova indicação prevista, artrite bacteriana (bacterial arthritis) (nível de evidência L5). Indicação original: ANTIBIOTICOS SISTEMICOS SIMPLES"
---

# Ertapenem
{: .fs-9 }

Nível de evidência: **L5** | Indicações previstas: **1** 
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

## Ertapenem: antibacteriano carbapenêmico → artrite bacteriana (bacterial arthritis)
{: .text-alpha }

## Resumo em Uma Frase

Ertapenem é um antibiótico carbapenêmico de uso sistêmico, com registros na ANVISA.
O modelo TxGNN prevê que pode ser eficaz para **artrite bacteriana (bacterial arthritis)**, mas não há ensaios clínicos registrados para esta doença; as evidências disponíveis são **10 publicações** (principalmente relatos de caso e coortes).

## Visão Geral Rápida

| Item | Conteúdo |
|------|------|
| Indicação Original | ANTIBIOTICOS SISTEMICOS SIMPLES; ANTIBACTERIANOS PARA USO SISTÊMICO |
| Nova Indicação Prevista | artrite bacteriana (bacterial arthritis) |
| Pontuação de Previsão TxGNN | 0,9972 |
| Nível de Evidência | L5 |
| Situação no Mercado Brasileiro | Comercializado (registros ativos: 4 de 4) |
| Número de Registros | 4 (ativos: 4) |
| Decisão Recomendada | Hold |

## Por que Esta Previsão é Razoável?

Segundo as seções “Mechanism of Action” e “Microbiology” da bula aprovada pela FDA dos EUA (Prescribing Information) para Ertapenem (tradução não oficial): “O ertapeném sódico é um antibiótico carbapenêmico. […] O ertapeném tem atividade in vitro contra bactérias aeróbias e anaeróbias Gram-positivas e Gram-negativas. A atividade bactericida do ertapeném resulta da inibição da síntese da parede celular e é mediada pela ligação do ertapeném às proteínas de ligação à penicilina (PBPs).” Texto original em inglês: "Ertapenem sodium is a carbapenem antibiotic. […] Ertapenem has in vitro activity against Gram-positive and Gram-negative aerobic and anaerobic bacteria. The bactericidal activity of ertapenem results from the inhibition of cell wall synthesis and is mediated through ertapenem binding to penicillin binding proteins (PBPs)." ([DailyMed: Invanz (ertapenem sodium) prescribing information, Merck Sharp & Dohme LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=33f3b99b-fa82-42e0-26bf-f49891ae3d22), versão de 2026-02-04; acessado em 2026-11-19). Pelo conhecimento geral da farmacologia dos carbapenêmicos, o ertapenem inibe a síntese da parede celular bacteriana ao se ligar às proteínas ligadoras de penicilina (PBPs). Isso é biologicamente plausível para infecções osteoarticulares causadas por enterobactérias sensíveis, anaeróbios e estreptococos.

Por ser um antibacteriano de amplo espectro, a artrite bacteriana está dentro do espectro de ação esperado da classe. Trata-se, portanto, mais de uma extensão de espectro do que de um reposicionamento no sentido estrito. A pontuação do modelo é apenas uma previsão e não substitui evidência clínica.

Ressalva sobre o nível de evidência: os estudos recuperados tratam de artrite séptica ou infecções osteoarticulares tratadas com ertapenem apenas em relatos de caso e coortes, o que sustenta o nível L4 de forma limitada. Vários trabalhos recuperados não são pertinentes (revisão sobre hidradenite supurativa, estudo in vitro com auranofina, estudo sobre temocilina como agente alternativo).

## Evidências de Ensaios Clínicos

Atualmente não há ensaios clínicos relacionados registrados.

## Evidências da Literatura

| PMID | Ano | Tipo | Periódico | Principais Achados |
|------|-----|------|------|---------|
| [24709258](https://pubmed.ncbi.nlm.nih.gov/24709258/) | 2014 | Coorte | Antimicrob Agents Chemother | Estudo retrospectivo de 306 pacientes em terapia ambulatorial com ertapenem; indicações incluíam infecções ósseas e articulares |
| [31220276](https://pubmed.ncbi.nlm.nih.gov/31220276/) | 2019 | Coorte | J Antimicrob Chemother | Terapia supressiva subcutânea com β-lactâmico em 10 pacientes com infecções osteoarticulares |
| [22233826](https://pubmed.ncbi.nlm.nih.gov/22233826/) | 2011 | Relato de caso | J Chemother | Artrite séptica de punho por Klebsiella pneumoniae tratada com sucesso com ertapenem e levofloxacino |
| [31352398](https://pubmed.ncbi.nlm.nih.gov/31352398/) | 2019 | Relato de caso | BMJ Case Rep | Citrobacter koseri em osteomielite de pé diabético com artrite séptica, tratado com ertapenem |
| [31585203](https://pubmed.ncbi.nlm.nih.gov/31585203/) | 2020 | Relato de caso | Anaerobe | Artrite séptica e osteomielite de ombro por Clostridium paraputrificum |
| [37578166](https://pubmed.ncbi.nlm.nih.gov/37578166/) | 2023 | Relato de caso | J Investig Med High Impact Case Rep | Artrite séptica por Prevotella bivia em adulto imunocompetente |
| [39193962](https://pubmed.ncbi.nlm.nih.gov/39193962/) | 2024 | Coorte | Clin Lab | Distribuição de patógenos e resistência em infecções osteoarticulares em crianças pequenas |
| [41878879](https://pubmed.ncbi.nlm.nih.gov/41878879/) | 2026 | Coorte | J Antimicrob Chemother | Temocilina como alternativa aos carbapenêmicos em infecções osteoarticulares por enterobactérias resistentes a cefalosporinas de 3ª geração |
| [38924836](https://pubmed.ncbi.nlm.nih.gov/38924836/) | 2024 | In vitro | Diagn Microbiol Infect Dis | Auranofina restaurou a sensibilidade de E. coli resistente a carbapenêmicos ao ertapenem |
| [29183082](https://pubmed.ncbi.nlm.nih.gov/29183082/) | 2017 | Revisão | JAMA | Revisão sobre hidradenite supurativa (pouco pertinente) |

<!-- review:begin br-lt-20261225-ertapenem-1 -->

## Ensaios clínicos registrados no Brasil

Esta tabela lista os ensaios clínicos intervencionais registrados no ClinicalTrials.gov que indicam Ertapenem como intervenção estudada e que têm pelo menos um centro de pesquisa no Brasil. Ela não é a mesma coisa que a seção “Evidências de Ensaios Clínicos” desta página: aquela seção trata dos ensaios das indicações previstas pelo modelo, sem filtro de país, enquanto esta tabela responde se o medicamento tem ensaios registrados no Brasil. Os títulos dos ensaios e os nomes dos centros são transcritos do registro e não foram traduzidos. O registro de um ensaio não é evidência de que o medicamento funcione para aquela indicação e não altera o nível de evidência nem a recomendação desta página.

| Número de registro | Título do ensaio | Fase | Situação | Participantes | Centro de pesquisa no Brasil | Período |
|------|------|------|------|------|------|------|
| [NCT00366249](https://clinicaltrials.gov/study/NCT00366249) | Study Evaluating the Safety and Efficacy of a Once-daily Dose of Tigecycline vs Ertapenem in Diabetic Foot Infections (DFI) With a Substudy in Patient… | Phase 3 | Completed | 1061 | Rio de Janeiro · São Paulo | 2007-01 – 2009-03 |
| [NCT03218800](https://clinicaltrials.gov/study/NCT03218800) | Ertapenem Administered Subcutaneously Versus Intravenously | Phase 3 | Terminated | 30 | INCA Instituto Nacional do Cancer | 2017-06-01 – 2021-02-28 |

Fonte: ClinicalTrials.gov (filtro AREA[LocationCountry]Brazil AND AREA[StudyType]INTERVENTIONAL); 2 registros encontrados, 2 exibidos, em ordem de fase e número de participantes. Consultado em 2026-12-25.

<!-- review:end br-lt-20261225-ertapenem-1 -->

## Informações de Comercialização no Brasil

<!-- licenses:begin -->

| Registro | Produto | Situação |
|------|------|------|
| 101710224 | INVANZ | Ativo |
| 102010064 | ERTAPENÉM SÓDICO | Ativo |
| 155620061 | ERTAPENÉM SÓDICO | Ativo |
| 174200004 | ERTAPENÉM SÓDICO | Ativo |

<!-- licenses:end -->

<!-- review:begin br-lf-20261225-ertapenem-1 -->

## Resumo dos fatos dos registros no Brasil

Esta tabela é gerada pelo programa a partir dos dados abertos de medicamentos da ANVISA usados neste relatório. Os dados de Ertapenem têm 4 registros: 4 vigente(s) e 0 cancelado(s). Os números da tabela contam apenas os registros vigentes, e o texto da coluna de itens é transcrito da ANVISA, sem tradução.

| Categoria | Item (como consta na ANVISA) | Registros vigentes |
|------|------|------|
| Classe terapêutica | ANTIBIOTICOS SISTEMICOS SIMPLES | 3 |
| Classe terapêutica | ANTIBACTERIANOS PARA USO SISTÊMICO | 1 |

Fonte: dados abertos de medicamentos da ANVISA, conforme os dados usados neste relatório; contagem sobre 4 registros vigentes. O programa recalcula esta tabela sempre que os dados de registro mudam. Consultado em 2026-12-25.

<!-- review:end br-lf-20261225-ertapenem-1 -->

## Considerações de Segurança

- **Contraindicações**: não há texto de bula disponível nos dados compilados para este relatório; é necessário consultar a bula para advertências e contraindicações.
- **Interações Medicamentosas**: foram identificadas 38 interações. A de maior gravidade é com **bupropiona (Major)**. Interações de gravidade moderada: ácido picossulfúrico, polietilenoglicol (3350 com eletrólitos) e sulfato de sódio. As demais têm gravidade não classificada (por exemplo, ácido acetilsalicílico, metronidazol, vancomicina, morfina, metformina).

## Conclusão e Próximos Passos

**Decisão: Hold**

**Justificativa:**
- Não há ensaios clínicos para artrite bacteriana; o suporte vem de relatos de caso e coortes, com vários estudos pouco pertinentes. A pontuação elevada do modelo é apenas uma previsão.

**Para prosseguir, é necessário:**
- Estudos clínicos comparativos (idealmente randomizados) de ertapenem em artrite séptica/infecções osteoarticulares
- Dados de mecanismo de ação e análise de sensibilidade dos patógenos mais comuns
- Advertências e contraindicações da bula da ANVISA para a triagem de segurança
- Avaliação das interações medicamentosas relevantes, em especial com bupropiona

<!-- review:begin log -->

## Registro de verificação

Abaixo está o registro de verificação desta página: afirmações conferidas com os dados oficiais de registro (dados abertos de medicamentos da ANVISA). As correções se limitam a fatos básicos; as previsões do modelo, os níveis de evidência e as conclusões não foram reescritos. A frase que dizia não haver dados sobre o mecanismo de ação foi substituída por um trecho da bula oficial ou da base de dados citada (com tradução não oficial).

| Data da verificação | Item | Ação | Fonte |
|------|------|------|------|
| 2026-11-19 | Frase “não há dados sobre o mecanismo de ação” substituída por trecho da bula dos EUA | Frase sobre a falta de dados do mecanismo de ação substituída por um trecho com fonte | [DailyMed: Invanz (ertapenem sodium) prescribing information, Merck Sharp & Dohme LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=33f3b99b-fa82-42e0-26bf-f49891ae3d22) |
| 2026-12-25 | Resumo dos fatos dos registros da ANVISA no Brasil (contagem sobre 4 registros vigentes) | Seção com fontes acrescentada | [ANVISA — dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-12-25 | Ensaios registrados no Brasil: 2 (selecionados no ClinicalTrials.gov pelo país do centro de pesquisa) | Seção com fontes acrescentada | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Aviso de isenção de responsabilidade

Este conteúdo é apenas para fins de pesquisa e não constitui aconselhamento médico.
É necessária validação clínica antes de qualquer aplicação clínica.

---


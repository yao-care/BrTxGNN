---
layout: default
title: Dapsona
parent: Evidência Alta (L1-L2)
nav_order: 282
evidence_level: L1
indication_count: 1
drugbank_id: DB00250
monitor_inn: "Dapsone"
predicted_indications: ["pneumocystosis"]
last_modified_at: 2026-12-22
description: "Dapsona: nova indicação prevista, pneumocistose (pneumocystosis) (nível de evidência L1). No Brasil, registros na ANVISA: 10 (ativos: 2)"
---

# Dapsona
{: .fs-9 }

Nível de evidência: **L1** | Indicações previstas: **1** 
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

## Dapsona: pneumocistose (pneumocystosis)
{: .text-alpha }

## Resumo em Uma Frase

Dapsona é uma sulfona com ação antimicrobiana e anti-inflamatória.
O modelo TxGNN prevê que pode ser eficaz para **pneumocistose (pneumocystosis)**,
atualmente com **10 ensaios clínicos** listados e **19 publicações** associadas a esta direção. Desses ensaios, 5 são de Fase 3 concluídos e comparam regimes com dapsona na profilaxia ou no tratamento da pneumonia por *Pneumocystis*.

## Visão Geral Rápida

| Item | Conteúdo |
|------|------|
| Indicação Original | Não consta nos dados locais |
| Nova Indicação Prevista | pneumocistose (pneumocystosis) |
| Pontuação de Previsão TxGNN | 0.9973 |
| Nível de Evidência | L1 |
| Situação no Mercado Brasileiro | Comercializado (registros ativos: 2 de 10) |
| Número de Registros | 10 (ativos: 2) |
| Decisão Recomendada | Proceed with Guardrails |

## Por que Esta Previsão é Razoável?

Segundo a seção “Mechanism of Action” da bula aprovada pela FDA dos EUA (Prescribing Information) para Dapsona (tradução não oficial): “O mecanismo de ação na dermatite herpetiforme não foi estabelecido. Pelo método cinético em camundongos, a dapsona é bactericida, bem como bacteriostática, contra Mycobacterium leprae.” Texto original em inglês: "The mechanism of action in Dermatitis herpetiformis has not been established. By the kinetic method in mice, Dapsone is bactericidal as well as bacteriostatic against Mycobacterium leprae." ([DailyMed: dapsone prescribing information, Proficient Rx LP](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=347c753b-8daa-40f8-9391-0339c9d6679c), versão de 2026-10-01; acessado em 2026-12-21). Segundo o conhecimento farmacológico geral, a dapsona inibe a di-hidropteroato sintase, enzima da via de síntese de folato, o mesmo alvo das sulfonamidas, como o sulfametoxazol.

O *Pneumocystis jirovecii* depende dessa via metabólica. Isso fornece um mecanismo plausível e bem estabelecido para a prevenção e o tratamento da pneumonia por *Pneumocystis* (PCP). A pontuação elevada do TxGNN (0,9973) é coerente com esse mecanismo e com os dados clínicos.

Vale observar que se trata de um uso já reconhecido em diretrizes (por exemplo, as diretrizes ECIL para profilaxia em pacientes com neoplasias hematológicas, nas quais a dapsona aparece como alternativa quando o sulfametoxazol-trimetoprima não pode ser usado). A previsão está, portanto, mais próxima de uma confirmação de uso conhecido do que de um reposicionamento inédito.

## Evidências de Ensaios Clínicos

| Número do Ensaio | Fase | Status | Participantes | Principais Achados |
|---------|------|------|------|---------|
| [NCT00000802](https://clinicaltrials.gov/study/NCT00000802) | Phase 3 | Concluído | 700 | Dapsona diária vs. atovaquona diária na profilaxia de PCP em pacientes com HIV intolerantes a trimetoprima/sulfonamidas |
| [NCT00000991](https://clinicaltrials.gov/study/NCT00000991) | Phase 3 | Concluído | 600 | Três regimes anti-Pneumocystis associados a zidovudina na prevenção primária em HIV avançado |
| [NCT00001028](https://clinicaltrials.gov/study/NCT00001028) | Phase 3 | Concluído | 400 | Pentamidina em aerossol mensal vs. dapsona três vezes por semana na profilaxia de PCP em pacientes intolerantes a trimetoprima/sulfonamidas |
| [NCT00000640](https://clinicaltrials.gov/study/NCT00000640) | Phase 3 | Concluído | 290 | Dapsona/trimetoprima e clindamicina/primaquina vs. sulfametoxazol/trimetoprima no tratamento de PCP leve a moderada em AIDS |
| [NCT00002043](https://clinicaltrials.gov/study/NCT00002043) | NA | Concluído | Não informado | Dapsona 100 mg vs. 50 mg na profilaxia primária de PCP em pacientes com complexo relacionado à AIDS |
| [NCT00002283](https://clinicaltrials.gov/study/NCT00002283) | NA | Concluído | Não informado | Dapsona (com trimetoprima) vs. sulfametoxazol/trimetoprima no primeiro episódio de PCP em AIDS |
| [NCT00000739](https://clinicaltrials.gov/study/NCT00000739) | Phase 1 | Concluído | 96 | Dapsona diária vs. semanal em crianças com HIV: toxicidade e farmacocinética |
| [NCT00002120](https://clinicaltrials.gov/study/NCT00002120) | Phase 1 | Concluído | 20 | Trimetrexato com leucovorina e dapsona vs. sulfametoxazol/trimetoprima em PCP moderadamente grave |
| [NCT02550080](https://clinicaltrials.gov/study/NCT02550080) | Phase 4 | Desconhecido | 3130 | Triagem genética (HLA-B*1301) para prevenir a síndrome de hipersensibilidade à dapsona; não avalia eficácia na PCP |

## Evidências da Literatura

| PMID | Ano | Tipo | Periódico | Principais Achados |
|------|-----|------|------|---------|
| [38583518](https://pubmed.ncbi.nlm.nih.gov/38583518/) | 2024 | Revisão sistemática e meta-análise em rede | Clin Microbiol Infect | Compara eficácia e segurança dos regimes de profilaxia de PCP (incluindo os baseados em dapsona) em pessoas com HIV |
| [39732393](https://pubmed.ncbi.nlm.nih.gov/39732393/) | 2025 | Revisão sistemática e meta-análise em rede | Clin Microbiol Infect | Compara regimes de tratamento de PCP em pessoas com HIV |
| [27550992](https://pubmed.ncbi.nlm.nih.gov/27550992/) | 2016 | Diretriz | J Antimicrob Chemother | Diretrizes ECIL para prevenção de PCP em neoplasias hematológicas e transplante de células-tronco; sulfametoxazol/trimetoprima é a primeira escolha |
| [26369753](https://pubmed.ncbi.nlm.nih.gov/26369753/) | 2015 | Coorte | Transpl Infect Dis | Compara dapsona semanal com sulfametoxazol/trimetoprima na profilaxia de PCP pós-transplante |
| [33870843](https://pubmed.ncbi.nlm.nih.gov/33870843/) | 2021 | Revisão | Expert Opin Pharmacother | Revisão sobre prevenção e tratamento da infecção por *P. jirovecii* |
| [28782390](https://pubmed.ncbi.nlm.nih.gov/28782390/) | 2017 | Revisão | Expert Rev Anti Infect Ther | Revisão do tratamento da PCP em pacientes com HIV |
| [18971152](https://pubmed.ncbi.nlm.nih.gov/18971152/) | 2008 | Revisão | J Formos Med Assoc | Revisão sobre pneumonia por *Pneumocystis* |
| [33280223](https://pubmed.ncbi.nlm.nih.gov/33280223/) | 2021 | Revisão retrospectiva de casos | Pediatr Transplant | Metemoglobinemia por dapsona em crianças transplantadas renais usando-a na profilaxia de PCP |
| [9606476](https://pubmed.ncbi.nlm.nih.gov/9606476/) | 1998 | Relato de caso | Ann Pharmacother | Metemoglobinemia em paciente em uso de dapsona para profilaxia de PCP |
| [32714715](https://pubmed.ncbi.nlm.nih.gov/32714715/) | 2020 | Relato de caso | Cureus | Hipoxia por metemoglobinemia associada à dapsona |

<!-- review:begin br-lt-20261225-dapsona-1 -->

## Ensaios clínicos registrados no Brasil

Esta tabela lista os ensaios clínicos intervencionais registrados no ClinicalTrials.gov que indicam Dapsona como intervenção estudada e que têm pelo menos um centro de pesquisa no Brasil. Ela não é a mesma coisa que a seção “Evidências de Ensaios Clínicos” desta página: aquela seção trata dos ensaios das indicações previstas pelo modelo, sem filtro de país, enquanto esta tabela responde se o medicamento tem ensaios registrados no Brasil. Os títulos dos ensaios e os nomes dos centros são transcritos do registro e não foram traduzidos. O registro de um ensaio não é evidência de que o medicamento funcione para aquela indicação e não altera o nível de evidência nem a recomendação desta página.

| Número de registro | Título do ensaio | Fase | Situação | Participantes | Centro de pesquisa no Brasil | Período |
|------|------|------|------|------|------|------|
| [NCT00669643](https://clinicaltrials.gov/study/NCT00669643) | Uniform Multidrug Therapy Regimen for Leprosy Patients | Phase 4 | Completed | 859 | Centro de Referência Nacional Alfredo da Matta - FUAM · Centro de Referência Nacional Dona Libânia - CDERM | 2007-02 – 2016-12-31 |

Fonte: ClinicalTrials.gov (filtro AREA[LocationCountry]Brazil AND AREA[StudyType]INTERVENTIONAL); 1 registro encontrado, 1 exibido, em ordem de fase e número de participantes. Consultado em 2026-12-25.

<!-- review:end br-lt-20261225-dapsona-1 -->

## Informações de Comercialização no Brasil

<!-- licenses:begin -->

| Registro | Produto | Empresa detentora | Situação |
|------|------|------|------|
| 110390061 | FURP-DAPSONA | FUNDAÇÃO PARA O REMÉDIO POPULAR - FURP | Ativo |
| 126250048 | LFM-DAPSONA | LABORATÓRIO FARMACÊUTICO DA MARINHA | Ativo |
| 102350388 | MB-MULTIBACILAR | EMS S/A | Cancelado |
| 102980091 | HANSON | CRISTÁLIA PRODUTOS QUÍMICOS FARMACÊUTICOS LTDA. | Cancelado |
| 102980167 | MULTIBACILAR | CRISTÁLIA PRODUTOS QUÍMICOS FARMACÊUTICOS LTDA. | Cancelado |
| 103700214 | DAPSYN | LABORATÓRIO TEUTO BRASILEIRO S/A | Cancelado |
| 104970199 | DAPS | UNIÃO QUÍMICA FARMACÊUTICA NACIONAL S/A | Cancelado |
| 107150147 | DAPSONA | CAZI QUIMICA FARMACEUTICA INDUSTRIA E COMERCIO LTD | Cancelado |
| 110630076 | FARMANGUINHOS - DAPSONA | FUNDAÇÃO OSWALDO CRUZ | Cancelado |
| 112080030 | LQFEX DAPSONA | LABORATÓRIO QUÍMICO FARMACÊUTICO DO EXÉRCITO | Cancelado |

<!-- licenses:end -->

Os dois registros acima são os que estão válidos. Os demais registros listados nos dados compilados estão cancelados.

## Citotoxicidade

Não se aplica: a dapsona não é um fármaco antineoplásico.

<!-- review:begin br-lf-20261225-dapsona-1 -->

## Resumo dos fatos dos registros no Brasil

Esta tabela é gerada pelo programa a partir dos dados abertos de medicamentos da ANVISA usados neste relatório. Os dados de Dapsona têm 10 registros: 2 vigente(s) e 8 cancelado(s). Os números da tabela contam apenas os registros vigentes, e o texto da coluna de itens é transcrito da ANVISA, sem tradução.

| Categoria | Item (como consta na ANVISA) | Registros vigentes |
|------|------|------|
| Classe terapêutica | HANSENOSTATICOS | 2 |
| Categoria regulatória | Similar | 2 |
| Composição | Monofármaco | 2 |
| Empresa detentora | 43640754000119 - FUNDAÇÃO PARA O REMÉDIO POPULAR - FURP | 1 |
| Empresa detentora | 00394502007157 - LABORATÓRIO FARMACÊUTICO DA MARINHA | 1 |

Fonte: dados abertos de medicamentos da ANVISA, conforme os dados usados neste relatório; contagem sobre 2 registros vigentes. O programa recalcula esta tabela sempre que os dados de registro mudam. Consultado em 2026-12-25.

<!-- review:end br-lf-20261225-dapsona-1 -->

## Considerações de Segurança

Os dados compilados para este relatório não trazem advertências, contraindicações nem interações medicamentosas da bula. Consulte a bula para informações de segurança.

Na literatura listada, os eventos adversos descritos com a dapsona incluem metemoglobinemia, complicações hepáticas e pancreatite aguda (relatos de caso e revisões). Há também a síndrome de hipersensibilidade à dapsona, estudada quanto à triagem genética para HLA-B*1301.

## Conclusão e Próximos Passos

**Decisão: Proceed with Guardrails**

**Justificativa:**
Há vários ensaios de Fase 3 concluídos que avaliam diretamente regimes com dapsona na profilaxia e no tratamento da pneumonia por *Pneumocystis*, além de meta-análises e diretrizes. Trata-se de um uso já conhecido, mas os dados de segurança da bula brasileira estão ausentes e a dapsona costuma ser alternativa ao sulfametoxazol/trimetoprima, não a primeira escolha.

**Para prosseguir, é necessário:**
- Obter e analisar a bula da ANVISA (advertências e contraindicações), pois a ausência desses dados bloqueia a triagem de segurança
- Complementar os dados de mecanismo de ação a partir de fonte farmacológica oficial
- Confirmar se a indicação para pneumocistose consta no texto de bula dos registros válidos
- Definir monitoramento de metemoglobinemia, hemólise e função hepática, e avaliar a triagem de deficiência de G6PD antes do uso

<!-- review:begin log -->

## Registro de verificação

Abaixo está o registro de verificação desta página: afirmações conferidas com os dados oficiais de registro (dados abertos de medicamentos da ANVISA). As correções se limitam a fatos básicos; as previsões do modelo, os níveis de evidência e as conclusões não foram reescritos. A frase que dizia não haver dados sobre o mecanismo de ação foi substituída por um trecho da bula oficial ou da base de dados citada (com tradução não oficial).

| Data da verificação | Item | Ação | Fonte |
|------|------|------|------|
| 2026-12-21 | Frase “não há dados sobre o mecanismo de ação” substituída por trecho da bula dos EUA | Frase sobre a falta de dados do mecanismo de ação substituída por um trecho com fonte | [DailyMed: dapsone prescribing information, Proficient Rx LP](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=347c753b-8daa-40f8-9391-0339c9d6679c) |
| 2026-12-25 | Resumo dos fatos dos registros da ANVISA no Brasil (contagem sobre 2 registros vigentes) | Seção com fontes acrescentada | [ANVISA — dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-12-25 | Ensaios registrados no Brasil: 1 (selecionados no ClinicalTrials.gov pelo país do centro de pesquisa) | Seção com fontes acrescentada | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Aviso de isenção de responsabilidade

Este conteúdo é apenas para fins de pesquisa e não constitui aconselhamento médico.
É necessária validação clínica antes de qualquer aplicação clínica.

---


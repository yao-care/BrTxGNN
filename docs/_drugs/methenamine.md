---
layout: default
title: Methenamine
parent: Apenas Predição do Modelo (L5)
nav_order: 449
evidence_level: L5
indication_count: 4
last_modified_at: 2026-11-24
description: "Methenamine: nova indicação prevista, Uretrite por Ureaplasma (Ureaplasma urethritis) (nível de evidência L5). Indicação original: Antissépticos urinários – associações medicamentosas"
monitor_inn: "methenamine"
predicted_indications: ["Ureaplasma urethritis", "gonococcal urethritis", "uterine inflammatory disease", "xanthogranulomatous pyelonephritis"]
---

# Methenamine
{: .fs-9 }

Nível de evidência: **L5** | Indicações previstas: **4** 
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

## Metenamina: De antissépticos urinários para uretrite por Ureaplasma
{: .text-alpha }

## Resumo em Uma Frase

Metenamina é um antisséptico urinário, originalmente registrado no Brasil como associação medicamentosa de antissépticos urinários.
O modelo TxGNN prevê que pode ser eficaz para **uretrite por Ureaplasma (Ureaplasma urethritis)**,
mas atualmente há **0 ensaios clínicos** e **0 publicações** que apoiem diretamente esta direção.

## Visão Geral Rápida

| Item | Conteúdo |
|------|------|
| Indicação Original | Antissépticos urinários – associações medicamentosas |
| Nova Indicação Prevista | Uretrite por Ureaplasma (Ureaplasma urethritis) |
| Pontuação de Previsão TxGNN | 0,9979 |
| Nível de Evidência | L5 |
| Situação no Mercado Brasileiro | Comercializado (registros ativos: 3 de 7) |
| Número de Registros | 7 (ativos: 3) |
| Decisão Recomendada | Hold |

## Por que Esta Previsão é Razoável?

Segundo o ChEMBL (EMBL-EBI), o mecanismo de ação registrado para Methenamine é (tradução não oficial): “Inibidor do DNA”. Texto original em inglês: "DNA inhibitor" ([ChEMBL CHEMBL1201104 (methenamine hippurate): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1201104), CC BY-SA 3.0; acessado em 2026-12-01). Segundo informações conhecidas, a metenamina é um pró-fármaco antisséptico urinário: em urina ácida (pH < 6), é hidrolisada em formaldeído, que exerce atividade bactericida inespecífica. Seu uso estabelecido é a profilaxia de infecções do trato urinário.

A uretrite é uma infecção da uretra, de modo que há exposição urinária plausível ao fármaco. Isso explica, em parte, a pontuação elevada do modelo.

Há, porém, limitações importantes. O *Ureaplasma* produz urease, o que pode elevar o pH urinário e prejudicar a liberação de formaldeído. Além disso, a uretrite é principalmente uma infecção da mucosa, e não do lúmen urinário, o que limita a exposição ao fármaco. A pontuação do TxGNN é apenas uma previsão computacional, sem respaldo de evidências clínicas.

### Outras previsões do modelo (todas sem suporte clínico)

| Indicação prevista | Pontuação TxGNN | Comentário |
|------|------|------|
| Uretrite gonocócica | 0,9979 | Tratada com antibióticos sistêmicos (ex.: ceftriaxona); a metenamina é profilática e sem papel estabelecido em infecção tecidual ativa. Uso de agente não comprovado seria inadequado do ponto de vista de resistência antimicrobiana e saúde pública. |
| Doença inflamatória uterina | 0,9977 | O fármaco não atinge concentrações antibacterianas relevantes no tecido uterino; vínculo mecanístico fraco. |
| Pielonefrite xantogranulomatosa | 0,9973 | Infecção parenquimatosa e obstrutiva; a metenamina atua apenas na urina e a urease de *Proteus* bloqueia a liberação de formaldeído. O tratamento é cirúrgico mais antibióticos sistêmicos. |

## Evidências de Ensaios Clínicos

Atualmente não há ensaios clínicos relacionados registrados.

## Evidências da Literatura

Para a indicação principal (uretrite por Ureaplasma), atualmente não há literatura relacionada. Para as demais previsões, as publicações recuperadas não mostram eficácia da metenamina:

| PMID | Ano | Tipo | Periódico | Principais Achados |
|------|-----|------|------|---------|
| [29369919](https://pubmed.ncbi.nlm.nih.gov/29369919/) | 2019 | Relato/série de casos | Int J Gynecol Pathol | Sete casos de endometrite actinomicótica em biópsias endometriais, a maioria com DIU de longa permanência. Patógeno e contexto diferentes; a metenamina aparece apenas como coloração histológica (prata metenamina), sem dados de eficácia do fármaco. |
| [19642728](https://pubmed.ncbi.nlm.nih.gov/19642728/) | 2009 | Série patológica/revisão | Arch Pathol Lab Med | Doenças renais não neoplásicas são comuns em peças de nefrectomia por tumor. Não há evidência sobre tratamento com metenamina. |

<!-- review:begin br-lt-20261225-methenamine-1 -->

## Ensaios clínicos registrados no Brasil

Esta tabela lista os ensaios clínicos intervencionais registrados no ClinicalTrials.gov que indicam Methenamine como intervenção estudada e que têm pelo menos um centro de pesquisa no Brasil. Ela não é a mesma coisa que a seção “Evidências de Ensaios Clínicos” desta página: aquela seção trata dos ensaios das indicações previstas pelo modelo, sem filtro de país, enquanto esta tabela responde se o medicamento tem ensaios registrados no Brasil. Os títulos dos ensaios e os nomes dos centros são transcritos do registro e não foram traduzidos. O registro de um ensaio não é evidência de que o medicamento funcione para aquela indicação e não altera o nível de evidência nem a recomendação desta página.

| Número de registro | Título do ensaio | Fase | Situação | Participantes | Centro de pesquisa no Brasil | Período |
|------|------|------|------|------|------|------|
| [NCT03379389](https://clinicaltrials.gov/study/NCT03379389) | Clinical Assessment of Urinary Antiseptics Methenamine and Methylthioninium in Recurrent Cystitis | Phase 4 | Completed | 284 | Centro Universitário Serra dos Órgãos - UNIFESO | 2018-03-31 – 2021-06-01 |
| [NCT01657448](https://clinicaltrials.gov/study/NCT01657448) | Efficacy Study of Methenamine + Methylthioninium Chloride vs Phenazopyridine for the Symptomatic Control of Dysuria | Phase 3 | Completed | 316 | Centro de Medicina Reprodutiva Carlos Isaia Filho Ltda · Marcio Antonio Pereira Clinica de Endocrinologia · AFIP e mais 1 | 2016-06-27 – 2017-12-22 |

Fonte: ClinicalTrials.gov (filtro AREA[LocationCountry]Brazil AND AREA[StudyType]INTERVENTIONAL); 2 registros encontrados, 2 exibidos, em ordem de fase e número de participantes. Consultado em 2026-12-25.

<!-- review:end br-lt-20261225-methenamine-1 -->

## Informações de Comercialização no Brasil

<!-- licenses:begin -->

| Registro | Produto | Empresa detentora | Situação |
|------|------|------|------|
| 102350283 | CYSTEX | EMS S/A | Ativo |
| 102351376 | CYSTEX DUO | EMS S/A | Ativo |
| 104440066 | SEPURIN | LABORATÓRIO GROSS S. A. | Ativo |
| 102870034 | URODONAL | SA FTCA BRASILEIRA FARMABRAZ | Cancelado |
| 102980119 | METENAMINA | CRISTÁLIA PRODUTOS QUÍMICOS FARMACÊUTICOS LTDA. | Cancelado |
| 103420052 | URODONAL | FARMABRAZ BETA ATALAIA FARMACEUTICA LTDA. | Cancelado |
| 109220199 | UROSALIN | H B FARMA LABORATÓRIOS LTDA | Cancelado |

<!-- licenses:end -->

<!-- review:begin br-lf-20261225-methenamine-1 -->

## Resumo dos fatos dos registros no Brasil

Esta tabela é gerada pelo programa a partir dos dados abertos de medicamentos da ANVISA usados neste relatório. Os dados de Methenamine têm 7 registros: 3 vigente(s) e 4 cancelado(s). Os números da tabela contam apenas os registros vigentes, e o texto da coluna de itens é transcrito da ANVISA, sem tradução.

| Categoria | Item (como consta na ANVISA) | Registros vigentes |
|------|------|------|
| Classe terapêutica | ANTISSEPTICOS URINARIOS-ASSOCIACOES MEDICAMENTOSAS | 3 |
| Categoria regulatória | Similar | 2 |
| Categoria regulatória | Novo | 1 |
| Composição | Associação | 3 |
| Empresa detentora | 57507378000365 - EMS S/A | 2 |
| Empresa detentora | 33145194000172 - LABORATÓRIO GROSS S. A. | 1 |

Fonte: dados abertos de medicamentos da ANVISA, conforme os dados usados neste relatório; contagem sobre 3 registros vigentes. O programa recalcula esta tabela sempre que os dados de registro mudam. Consultado em 2026-12-25.

<!-- review:end br-lf-20261225-methenamine-1 -->

## Considerações de Segurança

Não há advertências ou contraindicações da bula nos dados compilados; consulte a bula para essas informações.

- **Contraindicações descritas no grafo de conhecimento** (relações fármaco-doença do TxGNN/PrimeKG, não texto de bula): insuficiência hepática e doenças hepáticas (incluindo cirrose), doença renal, hipertensão, insuficiência cardíaca congestiva, doença arterial coronariana, parada cardíaca súbita, doenças da condução cardíaca, diabetes mellitus e cetoacidose diabética, hiperplasia prostática benigna, distúrbios de coagulação e hemofilia, anemias (incluindo macrocítica), deficiência de G6PD, hipercalcemia, nefrocalcinose, distúrbios do metabolismo do fósforo, doenças da vesícula biliar, gastrite, piureter, cistinúria, galactosemia, doença de depósito de glicogênio, miastenia gravis e doenças da junção neuromuscular.
- **Interações medicamentosas** (14 identificadas):
  - **Maior gravidade**: sulfassalazina e sulfametizol (as sulfonamidas podem formar precipitados insolúveis com o formaldeído na urina).
  - **Gravidade moderada**: agentes alcalinizantes da urina e antiácidos, que reduzem a acidez urinária e, com isso, a liberação de formaldeído — hidróxido de alumínio, carbonato de cálcio, magaldrato, carbonato, hidróxido e óxido de magnésio, citrato de potássio, citrato de sódio, acetato de sódio, bicarbonato de sódio e trometamina; além de picossulfato.

## Conclusão e Próximos Passos

**Decisão: Hold**

**Justificativa:**
- A previsão tem apenas respaldo computacional (L5), sem ensaios clínicos nem literatura direta. Há obstáculos mecanísticos relevantes (urease do *Ureaplasma*, infecção de mucosa).

<!-- review:begin br-lic-20261106-methenamine-1 -->

> **Correção de verificação (2026-11-06)**: Texto original: “Há obstáculos mecanísticos relevantes (urease do *Ureaplasma*, infecção de mucosa) e os registros brasileiros estão todos cancelados.” Removido: a afirmação de que os registros estariam cancelados, vencidos ou inválidos não correspondia aos dados de registro (dados abertos de medicamentos da ANVISA, em 2026-11-06). Os números atualizados de registros estão no resumo rápido e nas informações de comercialização. Fonte: [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv).

<!-- review:end br-lic-20261106-methenamine-1 -->

**Para prosseguir, é necessário:**
- Obter e analisar a bula na ANVISA (advertências e contraindicações), pois a lacuna de segurança bloqueia a triagem de segurança.
- Obter dados do mecanismo de ação (ex.: via DrugBank).
- Estudos in vitro de atividade do formaldeído contra *Ureaplasma* em diferentes pHs e na presença de urease.
- Revisão sistemática da literatura sobre metenamina em uretrite e infecções genitais.
- Avaliar a viabilidade regulatória.

<!-- review:begin br-lic-20261106-methenamine-2 -->

> **Correção de verificação (2026-11-06)**: Texto original: “Avaliar a viabilidade regulatória, dado que não há registro vigente no Brasil.” Removido: a afirmação de que os registros estariam cancelados, vencidos ou inválidos não correspondia aos dados de registro (dados abertos de medicamentos da ANVISA, em 2026-11-06). Os números atualizados de registros estão no resumo rápido e nas informações de comercialização. Fonte: [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv).

<!-- review:end br-lic-20261106-methenamine-2 -->

<!-- review:begin log -->

## Registro de verificação

Abaixo está o registro de verificação desta página: afirmações conferidas com os dados oficiais de registro (dados abertos de medicamentos da ANVISA). As correções se limitam a fatos básicos; as previsões do modelo, os níveis de evidência e as conclusões não foram reescritos. A frase que dizia não haver dados sobre o mecanismo de ação foi substituída por um trecho da bula oficial ou da base de dados citada (com tradução não oficial).

| Data da verificação | Item | Ação | Fonte |
|------|------|------|------|
| 2026-11-06 | Removido: “e os registros brasileiros estão todos cancelados” | Corrigido (revisado em 2026-11-24; versão anterior guardada no registro) | [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-11-06 | Removido: “dado que não há registro vigente no Brasil” | Corrigido (revisado em 2026-11-24; versão anterior guardada no registro) | [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-12-01 | Frase “não há dados sobre o mecanismo de ação” substituída por trecho da base de dados ChEMBL | Frase sobre a falta de dados do mecanismo de ação substituída por um trecho com fonte | [ChEMBL CHEMBL1201104 (methenamine hippurate): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1201104) |
| 2026-12-25 | Resumo dos fatos dos registros da ANVISA no Brasil (contagem sobre 3 registros vigentes) | Seção com fontes acrescentada | [ANVISA — dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-12-25 | Ensaios registrados no Brasil: 2 (selecionados no ClinicalTrials.gov pelo país do centro de pesquisa) | Seção com fontes acrescentada | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Aviso de isenção de responsabilidade

Este conteúdo é apenas para fins de pesquisa e não constitui aconselhamento médico.
É necessária validação clínica antes de qualquer aplicação clínica.

---


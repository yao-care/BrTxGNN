---
layout: default
title: Abatacepte
parent: Evidência Moderada (L3-L4)
nav_order: 12
evidence_level: L3
indication_count: 7
drugbank_id: DB01281
monitor_inn: "Abatacept"
predicted_indications: ["ankylosing spondylitis", "hypermobility of coccyx", "inflammatory spondylopathy", "Kummell disease", "vertebral disease", "brachydactyly-syndactyly syndrome", "colobomatous microphthalmia-rhizomelic dysplasia syndrome"]
last_modified_at: 2026-11-24
description: "Abatacepte: nova indicação prevista, Espondilite anquilosante (ankylosing spondylitis) (nível de evidência L3). No Brasil, registros na ANVISA: 1 (ativos: 1)"
---

# Abatacepte
{: .fs-9 }

Nível de evidência: **L3** | Indicações previstas: **7** 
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

## Abatacepte: Espondilite anquilosante (ankylosing spondylitis)
{: .text-alpha }

## Resumo em Uma Frase

Abatacepte é uma proteína de fusão que bloqueia a coestimulação de células T; nos dados da ANVISA, consta com a marca ORENCIA.
O modelo TxGNN prevê que pode ser eficaz para **Espondilite anquilosante (ankylosing spondylitis)**, mas a evidência real é fraca: há apenas **1 ensaio clínico piloto direto** (fase 2, aberto, 30 pacientes) e a literatura de revisão descreve o abatacepte como pouco eficaz na doença axial.

<!-- review:begin br-lic-20261201s-abatacepte-1 -->

> **Correção de verificação (2026-12-01)**: Texto original: “, comercializada no Brasil sob a marca ORENCIA” Removidos números ou situação fixos dos registros (revisão de 2026-12-01): mudam com os dados semanais da ANVISA; os números e a situação atualizados estão no resumo rápido e na tabela de registros da seção de comercialização. Fonte: [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv).

<!-- review:end br-lic-20261201s-abatacepte-1 -->

## Visão Geral Rápida

| Item | Conteúdo |
|------|------|
| Indicação Original | Não consta nos dados locais |
| Nova Indicação Prevista | Espondilite anquilosante (ankylosing spondylitis) |
| Pontuação de Previsão TxGNN | 0.9991 |
| Nível de Evidência | L3 |
| Situação no Mercado Brasileiro | Comercializado (registros ativos: 1 de 1) |
| Número de Registros | 1 (ativos: 1) |
| Decisão Recomendada | Hold |

## Por que Esta Previsão é Razoável?

Segundo a seção “Mechanism of Action” da bula aprovada pela FDA dos EUA (Prescribing Information) para Abatacepte (tradução não oficial): “O abatacepte, um modulador seletivo da coestimulação, inibe a ativação de células T (linfócitos T) ao se ligar a CD80 e CD86, bloqueando assim a interação com CD28. Essa interação fornece um sinal coestimulatório necessário para a ativação completa dos linfócitos T.” Texto original em inglês: "Abatacept, a selective costimulation modulator, inhibits T-cell (T lymphocyte) activation by binding to CD80 and CD86, thereby blocking interaction with CD28. This interaction provides a costimulatory signal necessary for full activation of T lymphocytes." ([DailyMed: Orencia (abatacept) prescribing information, E.R. Squibb & Sons, L.L.C.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=0836c6ac-ee37-5640-2fed-a3185a0b16eb), versão de 2025-11-13; acessado em 2026-11-19). Pelo conhecimento geral, o abatacepte (CTLA4-Ig) bloqueia a coestimulação mediada por CD28 e, com isso, reduz a ativação de linfócitos T. Isso é plausível em doenças inflamatórias dirigidas por células T.

Entretanto, a espondilite anquilosante é conduzida principalmente pelos eixos do TNF e da IL-17/IL-23. Revisões da literatura (por exemplo, Sieper, 2016) indicam que biológicos direcionados a IL-1, IL-6 e células T (abatacepte) não são eficazes na doença axial, ao contrário dos bloqueadores de TNF. A pontuação TxGNN muito alta (0,9991) não é sustentada por dados clínicos; o vínculo mecanístico é fraco e se baseia em conhecimento geral.

## Evidências de Ensaios Clínicos

| Número do Ensaio | Fase | Status | Participantes | Principais Achados |
|---------|------|------|------|---------|
| [NCT00558506](https://clinicaltrials.gov/study/NCT00558506) | Phase 2 | Desconhecido | 30 | Piloto aberto avaliando eficácia e segurança do abatacepte intravenoso em espondilite anquilosante, até a semana 30; sem grupo controle |
| [NCT07138898](https://clinicaltrials.gov/study/NCT07138898) | Phase 2 | Recrutando | 80 | Manejo perioperatório de imunossupressores em pacientes reumatológicos submetidos a artroplastia de ombro; não testa eficácia na espondilite anquilosante |
| [NCT01965132](https://clinicaltrials.gov/study/NCT01965132) | N/A | Recrutando | 10.000 | Registro coreano observacional de biológicos em artrite reumatoide, espondilite anquilosante e artrite psoriásica; contexto de segurança em vida real |

## Evidências da Literatura

| PMID | Ano | Tipo | Periódico | Principais Achados |
|------|-----|------|------|---------|
| [27856659](https://pubmed.ncbi.nlm.nih.gov/27856659/) | 2016 | Review | Rheumatology (Oxford) | Bloqueadores de TNF são muito eficazes na espondiloartrite axial; DMARDs convencionais e biológicos contra IL-1, IL-6 e células T (abatacepte) não são eficazes |
| [31171316](https://pubmed.ncbi.nlm.nih.gov/31171316/) | 2018 | Review | Best Pract Res Clin Rheumatol | Opções emergentes de tratamento da espondiloartrite, com foco em inibidores de TNF e de IL-17 |
| [25488787](https://pubmed.ncbi.nlm.nih.gov/25488787/) | 2014 | Review | Best Pract Res Clin Rheumatol | Tratamento da espondiloartrite além do bloqueio de TNF |
| [39963138](https://pubmed.ncbi.nlm.nih.gov/39963138/) | 2025 | Diretriz/Recomendações | Front Immunol | Manejo do risco de tuberculose em artrites autoimunes sob imunossupressores biológicos |
| [29278210](https://pubmed.ncbi.nlm.nih.gov/29278210/) | 2017 | Review | Curr Pharm Biotechnol | Biológicos em artrites inflamatórias, incluindo espondilite anquilosante |
| [33596386](https://pubmed.ncbi.nlm.nih.gov/33596386/) | 2022 | Série de casos | Ocul Immunol Inflamm | Uveíte induzida por biológicos; sem avaliação de eficácia na espondilite anquilosante |

## Informações de Comercialização no Brasil

<!-- licenses:begin -->

| Registro | Produto | Empresa detentora | Situação |
|------|------|------|------|
| 101800390 | ORENCIA | BRISTOL-MYERS SQUIBB FARMACÊUTICA LTDA | Ativo |

<!-- licenses:end -->

<!-- review:begin br-lf-20261225-abatacepte-1 -->

## Resumo dos fatos dos registros no Brasil

Esta tabela é gerada pelo programa a partir dos dados abertos de medicamentos da ANVISA usados neste relatório. Os dados de Abatacepte têm 1 registros: 1 vigentes e 0 cancelados. Os números da tabela contam apenas os registros vigentes, e o texto da coluna de itens é transcrito da ANVISA, sem tradução.

| Categoria | Item (como consta na ANVISA) | Registros vigentes |
|------|------|------|
| Classe terapêutica | ANTINFLAMATORIOS ANTIREUMATICOS | 1 |
| Categoria regulatória | Biológico | 1 |
| Composição | Monofármaco | 1 |
| Empresa detentora | 56998982000107 - BRISTOL-MYERS SQUIBB FARMACÊUTICA LTDA | 1 |

Fonte: dados abertos de medicamentos da ANVISA, conforme os dados usados neste relatório; contagem sobre os 1 registros vigentes. O programa recalcula esta tabela sempre que os dados de registro mudam. Consultado em 2026-12-25.

<!-- review:end br-lf-20261225-abatacepte-1 -->

## Considerações de Segurança

Consulte a bula para informações de segurança. Entre os dados compilados, a literatura menciona risco aumentado de infecções (incluindo tuberculose e herpes zoster) com imunossupressores biológicos, o que exige rastreamento prévio.

## Conclusão e Próximos Passos

**Decisão: Hold**

**Justificativa:**
- A única evidência direta é um piloto aberto pequeno e sem controle, com status desconhecido, e as revisões indicam ineficácia do abatacepte na doença axial. A pontuação TxGNN alta não se traduz em suporte clínico.

**Para prosseguir, é necessário:**
- Obter os resultados publicados do piloto NCT00558506 ou ensaios controlados específicos para espondilite anquilosante.
- Complementar os dados de mecanismo de ação e as advertências e contraindicações da bula da ANVISA.
- Avaliar a posição do abatacepte frente aos inibidores de TNF e de IL-17, já estabelecidos na doença.

<!-- review:begin log -->

## Registro de verificação

Abaixo está o registro de verificação desta página: afirmações conferidas com os dados oficiais de registro (dados abertos de medicamentos da ANVISA). As correções se limitam a fatos básicos; as previsões do modelo, os níveis de evidência e as conclusões não foram reescritos. A frase que dizia não haver dados sobre o mecanismo de ação foi substituída por um trecho da bula oficial ou da base de dados citada (com tradução não oficial).

| Data da verificação | Item | Ação | Fonte |
|------|------|------|------|
| 2026-11-19 | Frase “não há dados sobre o mecanismo de ação” substituída por trecho da bula dos EUA | Frase sobre a falta de dados do mecanismo de ação substituída por um trecho com fonte | [DailyMed: Orencia (abatacept) prescribing information, E.R. Squibb & Sons, L.L.C.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=0836c6ac-ee37-5640-2fed-a3185a0b16eb) |
| 2026-12-01 | „, comercializada no Brasil sob a marca ORENCIA“ → „; nos dados da ANVISA, consta com a marca ORENCIA“ | Corrigido | [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-12-25 | Resumo dos fatos dos registros da ANVISA no Brasil (contagem sobre 1 registros vigentes) | Seção com fontes acrescentada | [ANVISA — dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |

<!-- review:end log -->

## Aviso de isenção de responsabilidade

Este conteúdo é apenas para fins de pesquisa e não constitui aconselhamento médico.
É necessária validação clínica antes de qualquer aplicação clínica.

---


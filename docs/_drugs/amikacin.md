---
layout: default
title: Amikacin
parent: Apenas Predição do Modelo (L5)
nav_order: 50
drugbank_id: DB00479
evidence_level: L5
indication_count: 10
last_modified_at: 2026-11-24
description: "Amikacin: nova indicação prevista, Febre paratifoide (paratyphoid fever) (nível de evidência L5). Indicação original: Aminoglicosídeos"
monitor_inn: "Amikacin"
predicted_indications: ["paratyphoid fever", "diffuse scleroderma", "punctate epithelial keratoconjunctivitis", "typhoid fever", "epiglottitis", "salmonellosis", "congenital analbuminemia", "hyperamylasemia", "polyclonal hyperviscosity syndrome", "meningococcemia"]
---

# Amikacin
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

## Amicacina: De aminoglicosídeo antibacteriano à febre paratifoide
{: .text-alpha }

## Resumo em Uma Frase

Amicacina (amikacin) é um antibiótico aminoglicosídeo, registrado na ANVISA com a indicação genérica "aminoglicosídeos".
O modelo TxGNN prevê que pode ser eficaz para **febre paratifoide (paratyphoid fever)**, mas **nenhum ensaio clínico** foi registrado e as **8 publicações** encontradas são, em sua maioria, estudos epidemiológicos e de perfil de sensibilidade, sem avaliação direta da amicacina como tratamento.

## Visão Geral Rápida

| Item | Conteúdo |
|------|------|
| Indicação Original | Aminoglicosídeos (texto do registro na ANVISA) |
| Nova Indicação Prevista | Febre paratifoide (paratyphoid fever) |
| Pontuação de Previsão TxGNN | 0,9982 |
| Nível de Evidência | L5 |
| Situação no Mercado Brasileiro | Comercializado (registros ativos: 3 de 18) |
| Número de Registros | 18 (ativos: 3) |
| Decisão Recomendada | Hold |

## Por que Esta Previsão é Razoável?

Segundo a seção “Mechanism of Action” da bula aprovada pela FDA dos EUA (Prescribing Information) para Amikacin (tradução não oficial): “A amicacina, um aminoglicosídeo, liga-se ao ribossomo procariótico, inibindo a síntese proteica em bactérias sensíveis. Ela é bactericida in vitro contra bactérias Gram-positivas e Gram-negativas.” Texto original em inglês: "Amikacin, an aminoglycoside, binds to the prokaryotic ribosome, inhibiting protein synthesis in susceptible bacteria. It is bactericidal in vitro against Gram-positive and Gram-negative bacteria." ([DailyMed: amikacin sulfate prescribing information, Sagent Pharmaceuticals](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=f260ff2a-76a0-4672-9516-91c344b67890), versão de 2026-07-27; acessado em 2026-11-19). Segundo informações conhecidas, a amicacina pertence à classe dos aminoglicosídeos, antibióticos com ampla atividade contra bactérias Gram-negativas. A *Salmonella paratyphi* é, em princípio, um microrganismo Gram-negativo suscetível, o que explica a lógica da previsão.

Contudo, a previsão tem limitações importantes. A *Salmonella* é um patógeno intracelular e os aminoglicosídeos penetram mal nas células. Por isso, apesar da atividade in vitro, esses fármacos geralmente são clinicamente ineficazes na febre entérica. Os estudos disponíveis tratam sobretudo de epidemiologia e antibiogramas, não de ensaios de tratamento com amicacina.

Outras indicações previstas pelo modelo também têm pontuações altas (acima de 99%), mas apoio fraco. Febre tifoide, salmonelose e meningococcemia têm apenas literatura indireta (nível L4). Esclerodermia difusa, ceratoconjuntivite epitelial punctata, epiglotite, analbuminemia congênita, síndrome de hiperviscosidade policlonal e hiperamilasemia não têm nenhuma evidência (nível L5) nem plausibilidade mecanística.

## Evidências da Literatura

| PMID | Ano | Tipo | Periódico | Principais Achados |
|------|-----|------|------|---------|
| [14596347](https://pubmed.ncbi.nlm.nih.gov/14596347/) | 2003 | Epidemiologia | The New Microbiologica | Ocorrência de *S. typhi* e *S. paratyphi* na Jordânia entre 1988 e 2000, com foco em casos de diarreia |
| [27407999](https://pubmed.ncbi.nlm.nih.gov/27407999/) | 2007 | Coorte | Medical Journal, Armed Forces India | Perfil de sensibilidade de *S. typhi* e *S. paratyphi* A em 45 casos de febre entérica no norte da Índia, com reaparecimento da sensibilidade ao cloranfenicol |
| [18383953](https://pubmed.ncbi.nlm.nih.gov/18383953/) | 2007 | Coorte | Journal of the Indian Medical Association | Estudo clínico e microbiológico de 145 crianças com febre entérica e perfil de sensibilidade a antibióticos |
| [26905550](https://pubmed.ncbi.nlm.nih.gov/26905550/) | 2014 | Coorte | JNMA (Nepal) | Frequência de isolados de hemocultura e antibiograma em hospital de ensino |
| [16410091](https://pubmed.ncbi.nlm.nih.gov/16410091/) | 2006 | Série de casos | Journal of Pediatric Surgery | Quatro crianças com abscesso esplênico tratadas com aspiração por agulha e antibióticos |
| [30724049](https://pubmed.ncbi.nlm.nih.gov/30724049/) | 2018 | Epidemiologia | Pakistan Journal of Biological Sciences | Isolamento e identificação de *S. paratyphi* em pacientes com febre entérica em Quetta |
| [2516600](https://pubmed.ncbi.nlm.nih.gov/2516600/) | 1989 | Série de casos | Mikrobiyoloji Bülteni | Antibióticos usados em 48 pacientes com infecção por *S. paratyphi* B resistente ao tratamento clássico |
| [10505326](https://pubmed.ncbi.nlm.nih.gov/10505326/) | 1999 | Relato de caso | Pediatric Hematology and Oncology | Colecistite alitiásica por *S. paratyphi* B em criança com leucemia, tratada com cefepima, amicacina e fator estimulador de granulócitos |

Também há um estudo de sensibilidade de *S. typhi* (PMID 8354556, 1993) em que as cepas foram sensíveis a aminoglicosídeos e ciprofloxacino, mas ele se refere à febre tifoide, não à paratifoide.

<!-- review:begin br-lt-20261225-amikacin-1 -->

## Ensaios clínicos registrados no Brasil

Esta tabela lista os ensaios clínicos intervencionais registrados no ClinicalTrials.gov que indicam Amikacin como intervenção estudada e que têm pelo menos um centro de pesquisa no Brasil. Ela não é a mesma coisa que a seção “Evidências de Ensaios Clínicos” desta página: aquela seção trata dos ensaios das indicações previstas pelo modelo, sem filtro de país, enquanto esta tabela responde se o medicamento tem ensaios registrados no Brasil. Os títulos dos ensaios e os nomes dos centros são transcritos do registro e não foram traduzidos. O registro de um ensaio não é evidência de que o medicamento funcione para aquela indicação e não altera o nível de evidência nem a recomendação desta página.

| Número de registro | Título do ensaio | Fase | Situação | Participantes | Centro de pesquisa no Brasil | Período |
|------|------|------|------|------|------|------|
| [NCT01799993](https://clinicaltrials.gov/study/NCT01799993) | Inhaled Amikacin Solution BAY41-6551 as Adjunctive Therapy in the Treatment of Gram-Negative Pneumonia | Phase 3 | Completed | 725 | Belo Horizonte · Campinas · São José do Rio Preto | 2013-04-13 – 2017-04-07 |

Fonte: ClinicalTrials.gov (filtro AREA[LocationCountry]Brazil AND AREA[StudyType]INTERVENTIONAL); 1 registro encontrado, 1 exibido, em ordem de fase e número de participantes. Consultado em 2026-12-25.

<!-- review:end br-lt-20261225-amikacin-1 -->

## Informações de Comercialização no Brasil

<!-- licenses:begin -->

| Registro | Produto | Empresa detentora | Situação |
|------|------|------|------|
| 103700297 | SULFATO DE AMICACINA | LABORATÓRIO TEUTO BRASILEIRO S/A | Ativo |
| 110110002 | SULFATO DE AMICACINA | NEWCOM FARMACEUTICA LTDA. | Ativo |
| 113430141 | SULFATO DE AMICACINA | HIPOLABOR FARMACEUTICA LTDA | Ativo |
| 100410217 | SULFATO DE AMICACINA | FRESENIUS KABI BRASIL LTDA | Cancelado |
| 100430718 | SULFATO DE AMICACINA | EUROFARMA LABORATORIOS S.A. | Cancelado |
| 101800106 | NOVAMIN | BRISTOL-MYERS SQUIBB FARMACÊUTICA LTDA | Cancelado |
| 102350446 | SULFATO DE AMICACINA | EMS S/A | Cancelado |
| 102700055 | AMICILON | ARISTON INDS QUIMS FTCAS LTDA | Cancelado |
| 103110059 | HICACINA | HALEX ISTAR INDÚSTRIA FARMACÊUTICA SA | Cancelado |
| 103870048 | HYMYCIN | HYPOFARMA - INSTITUTO DE HYPODERMIA E FARMÁCIA LTD | Cancelado |
| 104080023 | AMICALIN | ROYTON QUÍMICA FARMACÊUTICA LTDA | Cancelado |
| 108580248 | AMICAN | PRODOTTI LABORATÓRIO FARMACÊUTICO LTDA. | Cancelado |
| 110390139 | SULFATO DE AMICACINA | FUNDAÇÃO PARA O REMÉDIO POPULAR - FURP | Cancelado |
| 114020008 | NOVAMICACIM | NOVAFARMA INDÚSTRIA FARMACÊUTICA LTDA | Cancelado |
| 114020044 | SULFATO DE AMICACINA | NOVAFARMA INDÚSTRIA FARMACÊUTICA LTDA | Cancelado |
| 116370107 | AMICILON | BLAU FARMACÊUTICA S.A. | Cancelado |
| 120190055 | KLEBICIL | GREENPHARMA QUÍMICA E FARMACÊUTICA LTDA | Cancelado |
| 189000008 | AMICILON | ARISTON INDÚSTRIAS QUÍMICAS E FARMACÊUTICAS LTDA | Cancelado |

<!-- licenses:end -->

<!-- review:begin br-lf-20261225-amikacin-1 -->

## Resumo dos fatos dos registros no Brasil

Esta tabela é gerada pelo programa a partir dos dados abertos de medicamentos da ANVISA usados neste relatório. Os dados de Amikacin têm 18 registros: 3 vigente(s) e 15 cancelado(s). Os números da tabela contam apenas os registros vigentes, e o texto da coluna de itens é transcrito da ANVISA, sem tradução.

| Categoria | Item (como consta na ANVISA) | Registros vigentes |
|------|------|------|
| Classe terapêutica | AMINOGLICOSIDEOS | 3 |
| Categoria regulatória | Genérico | 3 |
| Composição | Monofármaco | 3 |
| Empresa detentora | 17159229000176 - LABORATÓRIO TEUTO BRASILEIRO S/A | 1 |
| Empresa detentora | 59088333000167 - NEWCOM FARMACEUTICA LTDA. | 1 |
| Empresa detentora | 19570720000110 - HIPOLABOR FARMACEUTICA LTDA | 1 |

Fonte: dados abertos de medicamentos da ANVISA, conforme os dados usados neste relatório; contagem sobre 3 registros vigentes. O programa recalcula esta tabela sempre que os dados de registro mudam. Consultado em 2026-12-25.

<!-- review:end br-lf-20261225-amikacin-1 -->

## Considerações de Segurança

- **Contraindicações (baseadas no grafo de conhecimento, não na bula)**: doença renal, piureter, hipercalcemia, nefrocalcinose, distúrbios do metabolismo do fósforo, vertigem de origem no sistema nervoso central, miastenia gravis (inclusive de início na idade adulta), doenças da junção neuromuscular, parkinsonismo e doença de Parkinson.
- **Interações medicamentosas**: foram identificadas 100 interações, das quais as principais são:
  - **Maiores**: sulfato de magnésio e manitol.
  - **Moderadas**: anfotericina B (e suas formulações), canamicina, neomicina, ácido acetilsalicílico, inibidores da bomba de prótons (omeprazol, esomeprazol, lansoprazol, dexlansoprazol, pantoprazol, rabeprazol), mesalazina, balsalazida, olsalazina e exenatida.
- Aminoglicosídeos podem causar toxicidade ocular de superfície, e a nefrotoxicidade pode confundir a avaliação de parâmetros laboratoriais.
- Advertências e contraindicações da bula brasileira não estavam disponíveis; consulte a bula para informações complementares.

## Conclusão e Próximos Passos

**Decisão: Hold**

**Justificativa:**
- Apesar da pontuação alta do TxGNN (0,9982), não há ensaios clínicos e a literatura é indireta (epidemiologia e antibiogramas). Um estudo comparativo em febre tifoide relatou eficácia clínica de apenas 36,4% com amicacina, contra 100% com ofloxacino. A penetração intracelular limitada dos aminoglicosídeos e a existência de alternativas estabelecidas (azitromicina, cefalosporinas de terceira geração, fluoroquinolonas) reduzem o interesse da proposta. Além disso, há registros válidos e cancelados no Brasil (números atualizados no resumo rápido).

<!-- review:begin br-lic-20261112-amikacin-1 -->

> **Correção de verificação (2026-11-24)**: Texto original: “os três registros no Brasil estão cancelados” Corrigido conforme os dados abertos de medicamentos da ANVISA: o número ou a situação dos registros informado não correspondia aos dados; o texto não traz mais números fixos, e os números atualizados estão no resumo rápido e na tabela de registros desta página. Fonte: [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv).

<!-- review:end br-lic-20261112-amikacin-1 -->

**Para prosseguir, é necessário:**
- Obter a bula da ANVISA com advertências e contraindicações (lacuna bloqueante na triagem de segurança).
- Obter dados do mecanismo de ação (por exemplo, via DrugBank).
- Gerar dados clínicos comparativos de amicacina na febre paratifoide ou entérica, incluindo a penetração intracelular e o desempenho frente a esquemas padrão.
- Definir via de administração e forma farmacêutica compatíveis e verificar a situação regulatória atual.
- Avaliar o perfil de risco de nefrotoxicidade e ototoxicidade e o plano de monitoramento, dadas as contraindicações indicadas.

<!-- review:begin br-lic-20261106-amikacin-1 -->

> **Correção de verificação (2026-11-06)**: Texto original: “Definir via de administração e forma farmacêutica compatíveis e verificar a situação regulatória atual (não há registro vigente no Brasil).” Removido: a afirmação de que os registros estariam cancelados, vencidos ou inválidos não correspondia aos dados de registro (dados abertos de medicamentos da ANVISA, em 2026-11-06). Os números atualizados de registros estão no resumo rápido e nas informações de comercialização. Fonte: [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv).

<!-- review:end br-lic-20261106-amikacin-1 -->

<!-- review:begin log -->

## Registro de verificação

Abaixo está o registro de verificação desta página: afirmações conferidas com os dados oficiais de registro (dados abertos de medicamentos da ANVISA). As correções se limitam a fatos básicos; as previsões do modelo, os níveis de evidência e as conclusões não foram reescritos. A frase que dizia não haver dados sobre o mecanismo de ação foi substituída por um trecho da bula oficial ou da base de dados citada (com tradução não oficial).

| Data da verificação | Item | Ação | Fonte |
|------|------|------|------|
| 2026-11-06 | Removido: “(não há registro vigente no Brasil)” | Corrigido (revisado em 2026-11-24; versão anterior guardada no registro) | [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-11-24 | “os três registros no Brasil estão cancelados” → “há registros válidos e cancelados no Brasil (números atualizados no resumo rápido)” | Corrigido (revisado em 2026-11-24; versão anterior guardada no registro) | [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-11-19 | Frase “não há dados sobre o mecanismo de ação” substituída por trecho da bula dos EUA | Frase sobre a falta de dados do mecanismo de ação substituída por um trecho com fonte | [DailyMed: amikacin sulfate prescribing information, Sagent Pharmaceuticals](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=f260ff2a-76a0-4672-9516-91c344b67890) |
| 2026-12-25 | Resumo dos fatos dos registros da ANVISA no Brasil (contagem sobre 3 registros vigentes) | Seção com fontes acrescentada | [ANVISA — dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-12-25 | Ensaios registrados no Brasil: 1 (selecionados no ClinicalTrials.gov pelo país do centro de pesquisa) | Seção com fontes acrescentada | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Aviso de isenção de responsabilidade

Este conteúdo é apenas para fins de pesquisa e não constitui aconselhamento médico.
É necessária validação clínica antes de qualquer aplicação clínica.

---


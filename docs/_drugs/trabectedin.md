---
layout: default
title: Trabectedin
parent: Apenas Predição do Modelo (L5)
nav_order: 648
evidence_level: L5
indication_count: 1
last_modified_at: 2026-11-24
description: "Trabectedin: nova indicação prevista, Carcinoma de mama feminino (female breast carcinoma) (nível de evidência L5). Indicação original: Antineoplásico"
monitor_inn: "trabectedin"
predicted_indications: ["female breast carcinoma"]
---

# Trabectedin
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

## Trabectedina: De antineoplásico (sem indicação detalhada) para carcinoma de mama feminino
{: .text-alpha }

## Resumo em Uma Frase

Trabectedina (YONDELIS) é um agente antitumoral de origem marinha, registrado na ANVISA apenas com a indicação genérica de "antineoplásico".
O modelo TxGNN prevê que pode ser eficaz para **carcinoma de mama feminino (female breast carcinoma)**,
atualmente com **1 ensaio clínico** (de baixa relevância) e **20 publicações** relacionadas a esta direção, incluindo estudos de fase 2 em câncer de mama avançado.

## Visão Geral Rápida

| Item | Conteúdo |
|------|------|
| Indicação Original | Antineoplásico (texto genérico do registro, sem detalhamento) |
| Nova Indicação Prevista | Carcinoma de mama feminino (female breast carcinoma) |
| Pontuação de Previsão TxGNN | 0,9973 |
| Nível de Evidência | L5 (apenas de forma frágil: o único ensaio listado é de fase 2, mas não avalia eficácia; há estudos de fase 2 na literatura) |
| Situação no Mercado Brasileiro | Comercializado (registros ativos: 1 de 2) |
| Número de Registros | 2 (ativos: 1) |
| Decisão Recomendada | Hold |

## Por que Esta Previsão é Razoável?

Segundo a seção “Mechanism of Action” da bula aprovada pela FDA dos EUA (Prescribing Information) para Trabectedin (tradução não oficial): “A trabectedina é um fármaco alquilante que se liga a resíduos de guanina no sulco menor do DNA, formando adutos e resultando em uma curvatura da hélice do DNA em direção ao sulco maior. A formação de adutos desencadeia uma cascata de eventos que pode afetar a atividade subsequente de proteínas de ligação ao DNA, incluindo alguns fatores de transcrição, e as vias de reparo do DNA, resultando em perturbação do ciclo celular e eventual morte celular.” Texto original em inglês: "Trabectedin is an alkylating drug that binds guanine residues in the minor groove of DNA, forming adducts and resulting in a bending of the DNA helix towards the major groove. Adduct formation triggers a cascade of events that can affect the subsequent activity of DNA binding proteins, including some transcription factors, and DNA repair pathways, resulting in perturbation of the cell cycle and eventual cell death." ([DailyMed: Evdi (trabectedin) prescribing information, Apotex Corp.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=c1d50f5c-4202-27f3-4798-a9708114ddea), versão de 2026-06-29; acessado em 2026-11-19). Segundo a literatura, a trabectedina é um agente alquilante que se liga ao sulco menor do DNA, modula a transcrição e atua sobre o microambiente tumoral, reduzindo macrófagos associados ao tumor.

Por depender do reparo por excisão de nucleotídeos acoplado à transcrição, a trabectedina é especialmente ativa em células com deficiência de recombinação homóloga, como tumores com deficiência de BRCA1/2. Isso fornece uma base plausível para atividade no câncer de mama, sobretudo nos subtipos associados a BRCA e triplo-negativos. Um estudo pré-clínico recente (PMID 39777457) também sugere sinergia com IL-12 no câncer de mama triplo-negativo.

A indicação original registrada no Brasil é apenas "antineoplásico", sem especificar o tipo de tumor. A literatura descreve uso em sarcomas de partes moles e câncer de ovário. A relação com o câncer de mama é, portanto, a de um mesmo agente citotóxico aplicado a outro tumor sólido. Este raciocínio mecanístico baseia-se no conhecimento da literatura, não em dados do registro.

## Evidências de Ensaios Clínicos

| Número do Ensaio | Fase | Status | Participantes | Principais Achados |
|---------|------|------|------|---------|
| [NCT00786838](https://clinicaltrials.gov/study/NCT00786838) | Phase 2 | Concluído | 76 | Estudo cego, controlado por placebo, que avaliou o efeito de uma dose única de trabectedina no intervalo QT do ECG em tumores sólidos avançados. Não é um ensaio de eficácia em câncer de mama (relevância baixa). |

## Evidências da Literatura

| PMID | Ano | Tipo | Periódico | Principais Achados |
|------|-----|------|------|---------|
| [25239225](https://pubmed.ncbi.nlm.nih.gov/25239225/) | 2014 | Fase 2 randomizado | Clin Breast Cancer | Eficácia e segurança da trabectedina isolada em câncer de mama avançado após antraciclina e taxano, comparando dois esquemas de administração |
| [24692579](https://pubmed.ncbi.nlm.nih.gov/24692579/) | 2014 | Fase 2 | Ann Oncol | Atividade da trabectedina em câncer de mama metastásico pré-tratado com mutação germinativa de BRCA1/2 |
| [27266804](https://pubmed.ncbi.nlm.nih.gov/27266804/) | 2016 | Fase 2 | Clin Breast Cancer | Eficácia da trabectedina (1,3 mg/m² em 3 h, a cada 3 semanas) em câncer de mama avançado RH+/HER2- conforme expressão de XPG |
| [19114300](https://pubmed.ncbi.nlm.nih.gov/19114300/) | 2009 | Fase 1 | Eur J Cancer | Trabectedina + doxorrubicina em sarcoma de partes moles e câncer de mama avançado (38 pacientes, 9 com câncer de mama) |
| [26592307](https://pubmed.ncbi.nlm.nih.gov/26592307/) | 2016 | Revisão | Expert Opin Investig Drugs | Revisão do uso de trabectedina em câncer de mama, com destaque para o mecanismo único e a modulação de macrófagos |
| [27710871](https://pubmed.ncbi.nlm.nih.gov/27710871/) | 2016 | Revisão | Cancer Treat Rev | Trabectedina como opção de quimioterapia em pacientes com deficiência de BRCA |
| [18410797](https://pubmed.ncbi.nlm.nih.gov/18410797/) | 2008 | Revisão | Semin Oncol | Agentes emergentes em câncer de mama metastásico refratário a antraciclinas e taxanos |
| [39777457](https://pubmed.ncbi.nlm.nih.gov/39777457/) | 2025 | Pré-clínico | Cancer Immunol Res | Trabectedina potencializa o efeito antitumoral da IL-12 no câncer de mama triplo-negativo |
| [24941346](https://pubmed.ncbi.nlm.nih.gov/24941346/) | 2014 | Pré-clínico | Eur Cytokine Netw | Efeitos antiangiogênicos da trabectedina em células de câncer de mama humano |
| [23792433](https://pubmed.ncbi.nlm.nih.gov/23792433/) | 2013 | Pré-clínico | Toxicol Lett | Indução diversa de apoptose em linhagens MCF-7 e MDA-MB-453 |

<!-- review:begin br-lt-20261225-trabectedin-1 -->

## Ensaios clínicos registrados no Brasil

Esta tabela lista os ensaios clínicos intervencionais registrados no ClinicalTrials.gov que indicam Trabectedin como intervenção estudada e que têm pelo menos um centro de pesquisa no Brasil. Ela não é a mesma coisa que a seção “Evidências de Ensaios Clínicos” desta página: aquela seção trata dos ensaios das indicações previstas pelo modelo, sem filtro de país, enquanto esta tabela responde se o medicamento tem ensaios registrados no Brasil. Os títulos dos ensaios e os nomes dos centros são transcritos do registro e não foram traduzidos. O registro de um ensaio não é evidência de que o medicamento funcione para aquela indicação e não altera o nível de evidência nem a recomendação desta página.

| Número de registro | Título do ensaio | Fase | Situação | Participantes | Centro de pesquisa no Brasil | Período |
|------|------|------|------|------|------|------|
| [NCT00113607](https://clinicaltrials.gov/study/NCT00113607) | An Efficacy and Safety Study for Yondelis (Trabectedin) in Patients With Advanced Relapsed Ovarian Cancer | Phase 3 | Completed | 672 | Barretos · Belo Horizonte · Cerqueira César e mais 3 | 2005-04 – 2010-11 |
| [NCT01343277](https://clinicaltrials.gov/study/NCT01343277) | A Study of Trabectedin or Dacarbazine for the Treatment of Patients With Advanced Liposarcoma or Leiomyosarcoma | Phase 3 | Completed | 579 | Bahia · Barretos · Ijuí e mais 2 | 2011-06 – 2016-04 |

Fonte: ClinicalTrials.gov (filtro AREA[LocationCountry]Brazil AND AREA[StudyType]INTERVENTIONAL); 2 registros encontrados, 2 exibidos, em ordem de fase e número de participantes. Consultado em 2026-12-25.

<!-- review:end br-lt-20261225-trabectedin-1 -->

## Informações de Comercialização no Brasil

<!-- licenses:begin -->

| Registro | Produto | Empresa detentora | Situação |
|------|------|------|------|
| 122140133 | YONDELIS | ADIUM S.A. | Ativo |
| 112363395 | YONDELIS | JANSSEN-CILAG FARMACÊUTICA LTDA | Cancelado |

<!-- licenses:end -->

## Citotoxicidade

| Item | Conteúdo |
|------|------|
| Classificação de Citotoxicidade | Citotóxico convencional (agente alquilante de origem marinha, que se liga ao DNA) |
| Risco de Mielossupressão | Alto a médio: a literatura descreve neutropenia grau 3-4 em cerca de 50% e trombocitopenia em cerca de 20% dos pacientes; toxicidade hepática também é relatada |
| Classificação de Emetogenicidade | Consulte as advertências e precauções na bula |
| Itens de Monitoramento | Hemograma completo com diferencial, função hepática (transaminases, bilirrubina) e função renal; considerar monitoramento de ECG, dado o estudo de intervalo QT |
| Proteção no Manuseio | Seguir os regulamentos de manuseio de citotóxicos |

<!-- review:begin br-lf-20261225-trabectedin-1 -->

## Resumo dos fatos dos registros no Brasil

Esta tabela é gerada pelo programa a partir dos dados abertos de medicamentos da ANVISA usados neste relatório. Os dados de Trabectedin têm 2 registros: 1 vigente(s) e 1 cancelado(s). Os números da tabela contam apenas os registros vigentes, e o texto da coluna de itens é transcrito da ANVISA, sem tradução.

| Categoria | Item (como consta na ANVISA) | Registros vigentes |
|------|------|------|
| Classe terapêutica | ANTINEOPLASICO | 1 |
| Categoria regulatória | Novo | 1 |
| Composição | Monofármaco | 1 |
| Empresa detentora | 55980684000127 - ADIUM S.A. | 1 |

Fonte: dados abertos de medicamentos da ANVISA, conforme os dados usados neste relatório; contagem sobre 1 registro vigente. O programa recalcula esta tabela sempre que os dados de registro mudam. Consultado em 2026-12-25.

<!-- review:end br-lf-20261225-trabectedin-1 -->

## Considerações de Segurança

- **Interações Medicamentosas**: foram identificadas 450 interações potenciais. Entre as exibidas, destaca-se a de nível **grave** com **claritromicina**. As demais, de nível **moderado**, incluem aprepitanto, dexametasona, cimetidina, metronidazol, miconazol, levofloxacino, minociclina, bupropiona, naltrexona, rosuvastatina, sinvastatina, pioglitazona, rosiglitazona, acarbose, orlistate, oxandrolona, oximetolona, ácido quenodesoxicólico e metreleptina.

Para advertências e contraindicações, consulte a bula.

## Conclusão e Próximos Passos

**Decisão: Hold**

**Justificativa:**
- O único ensaio clínico registrado não avalia eficácia em câncer de mama, e as evidências de fase 2 estão na literatura, sem confirmação de fase 3. As advertências e contraindicações da bula não estão disponíveis, o que impede a triagem de segurança.

<!-- review:begin br-lic-20261106-trabectedin-1 -->

> **Correção de verificação (2026-11-06)**: Texto original: “O registro brasileiro está cancelado e as advertências e contraindicações da bula não estão disponíveis, o que impede a triagem de segurança.” Removido: a afirmação de que os registros estariam cancelados, vencidos ou inválidos não correspondia aos dados de registro (dados abertos de medicamentos da ANVISA, em 2026-11-06). Os números atualizados de registros estão no resumo rápido e nas informações de comercialização. Fonte: [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv).

<!-- review:end br-lic-20261106-trabectedin-1 -->

**Para prosseguir, é necessário:**
- Obter e analisar a bula na ANVISA (advertências e contraindicações)
- Obter dados oficiais do mecanismo de ação (por exemplo, no DrugBank)
- Revisar os resultados completos dos estudos de fase 2 em câncer de mama (PMIDs 25239225, 24692579, 27266804) e definir subpopulações-alvo (BRCA1/2, triplo-negativo)
- Esclarecer a situação regulatória e a disponibilidade do produto no Brasil
- Verificar a forma farmacêutica e a via de administração

<!-- review:begin br-lic-20261106-trabectedin-2 -->

> **Correção de verificação (2026-11-06)**: Texto original: “Esclarecer a situação regulatória e a disponibilidade do produto no Brasil, já que o único registro está cancelado” Removido: a afirmação de que os registros estariam cancelados, vencidos ou inválidos não correspondia aos dados de registro (dados abertos de medicamentos da ANVISA, em 2026-11-06). Os números atualizados de registros estão no resumo rápido e nas informações de comercialização. Fonte: [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv).

<!-- review:end br-lic-20261106-trabectedin-2 -->

<!-- review:begin log -->

## Registro de verificação

Abaixo está o registro de verificação desta página: afirmações conferidas com os dados oficiais de registro (dados abertos de medicamentos da ANVISA). As correções se limitam a fatos básicos; as previsões do modelo, os níveis de evidência e as conclusões não foram reescritos. A frase que dizia não haver dados sobre o mecanismo de ação foi substituída por um trecho da bula oficial ou da base de dados citada (com tradução não oficial).

| Data da verificação | Item | Ação | Fonte |
|------|------|------|------|
| 2026-11-06 | Removido: “O registro brasileiro está cancelado e a” | Corrigido (revisado em 2026-11-24; versão anterior guardada no registro) | [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-11-06 | Removido: “já que o único registro está cancelado” | Corrigido (revisado em 2026-11-24; versão anterior guardada no registro) | [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-11-19 | Frase “não há dados sobre o mecanismo de ação” substituída por trecho da bula dos EUA | Frase sobre a falta de dados do mecanismo de ação substituída por um trecho com fonte | [DailyMed: Evdi (trabectedin) prescribing information, Apotex Corp.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=c1d50f5c-4202-27f3-4798-a9708114ddea) |
| 2026-12-25 | Resumo dos fatos dos registros da ANVISA no Brasil (contagem sobre 1 registro vigente) | Seção com fontes acrescentada | [ANVISA — dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-12-25 | Ensaios registrados no Brasil: 2 (selecionados no ClinicalTrials.gov pelo país do centro de pesquisa) | Seção com fontes acrescentada | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Aviso de isenção de responsabilidade

Este conteúdo é apenas para fins de pesquisa e não constitui aconselhamento médico.
É necessária validação clínica antes de qualquer aplicação clínica.

---


---
layout: default
title: Dobutamine Hydrochloride
parent: Apenas Predição do Modelo (L5)
nav_order: 325
evidence_level: L5
indication_count: 10
drugbank_id: DB00841
monitor_inn: "Dobutamine"
predicted_indications: ["alopecia", "hypotrichosis simplex of the scalp", "congenital hypotrichosis milia", "diffuse alopecia areata", "open-angle glaucoma", "Raynaud disease", "primary hereditary glaucoma", "headache disorder", "hypertrichosis (disease)", "migraine disorder"]
last_modified_at: 2026-12-22
description: "Dobutamine Hydrochloride: nova indicação prevista, Alopecia (nível de evidência L5). Indicação original: MEDICAMENTOS C/ ACAO NO MIOCARDIO"
---

# Dobutamine Hydrochloride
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

## Dobutamine Hydrochloride: Alopecia
{: .text-alpha }

## Resumo em Uma Frase

A dobutamina (cloridrato de dobutamina) é um fármaco com ação no miocárdio, usado como suporte inotrópico cardíaco.
O modelo TxGNN prevê que ela poderia ser eficaz para **alopecia (alopecia)**, mas atualmente há **0 ensaios clínicos** e **1 publicação** (um relato de caso veterinário sobre intoxicação por minoxidil, sem relação com eficácia da dobutamina) ligados a esta previsão. Na prática, a previsão não tem respaldo em evidências reais.

## Visão Geral Rápida

| Item | Conteúdo |
|------|------|
| Indicação Original | MEDICAMENTOS C/ ACAO NO MIOCARDIO; OUTROS PRODUTOS COM ACAO NO MIOCARDIO E SISTEMA DE CONDUCAO; OUTROS MEDICAMENTOS DE ACAO NO APARELHO CARDIOVASCULAR |
| Nova Indicação Prevista | Alopecia |
| Pontuação de Previsão TxGNN | 0.9985 |
| Nível de Evidência | L5 |
| Situação no Mercado Brasileiro | Comercializado (registros ativos: 8 de 9) |
| Número de Registros | 9 (ativos: 8) |
| Decisão Recomendada | Hold |

## Por que Esta Previsão é Razoável?

Segundo a seção “Clinical Pharmacology” da bula aprovada pela FDA dos EUA (Prescribing Information) para Dobutamine Hydrochloride (tradução não oficial): “O cloridrato de dobutamina é um agente inotrópico de ação direta cuja atividade primária resulta da estimulação dos receptores beta do coração, produzindo ao mesmo tempo efeitos cronotrópicos, hipertensivos, arritmogênicos e vasodilatadores comparativamente leves. Ele não causa a liberação de norepinefrina endógena, como faz a dopamina.” Texto original em inglês: "Dobutamine hydrochloride is a direct-acting inotropic agent whose primary activity results from stimulation of the beta-receptors of the heart while producing comparatively mild chronotropic, hypertensive, arrhythmogenic, and vasodilative effects. It does not cause the release of endogenous norepinephrine, as does dopamine." ([DailyMed: Dobutamine Hydrochloride In Dextrose (dobutamine hydrochloride) prescribing information, Baxter Healthcare Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=6b17b98b-e06d-42ed-925f-69aa2699dead), versão de 2023-09-08; acessado em 2026-12-21). Segundo o conhecimento farmacológico geral, a dobutamina é um agonista beta-1 adrenérgico com efeito inotrópico, administrado por via intravenosa para suporte cardíaco.

A pontuação alta provavelmente reflete a semelhança de rede com agentes vasoativos, como o minoxidil (vasodilatador usado para o crescimento de cabelo), e não um mecanismo real. Não há mecanismo estabelecido pelo qual a estimulação beta-1 promova o crescimento capilar.

A única publicação encontrada trata de insuficiência cardíaca causada por intoxicação por minoxidil em um gato; a dobutamina aparece apenas como parte do manejo da hipotensão. Ela não avalia a eficácia da dobutamina na alopecia e, portanto, não sustenta a previsão. Esta previsão deve ser vista como hipótese computacional sem plausibilidade biológica demonstrada.

## Evidências de Ensaios Clínicos

Atualmente não há ensaios clínicos relacionados registrados.

## Evidências da Literatura

| PMID | Ano | Tipo | Periódico | Principais Achados |
|------|-----|------|------|---------|
| [41046802](https://pubmed.ncbi.nlm.nih.gov/41046802/) | 2025 | Relato de caso (veterinário) | Journal of Veterinary Cardiology | Gata de 13 meses com insuficiência cardíaca congestiva por intoxicação por minoxidil; a dobutamina foi usada para tratar a hipotensão. Não avalia eficácia em alopecia. |

<!-- review:begin br-lt-20261225-dobutamine_hydrochloride-1 -->

## Ensaios clínicos registrados no Brasil

Esta tabela lista os ensaios clínicos intervencionais registrados no ClinicalTrials.gov que indicam Dobutamine Hydrochloride como intervenção estudada e que têm pelo menos um centro de pesquisa no Brasil. Ela não é a mesma coisa que a seção “Evidências de Ensaios Clínicos” desta página: aquela seção trata dos ensaios das indicações previstas pelo modelo, sem filtro de país, enquanto esta tabela responde se o medicamento tem ensaios registrados no Brasil. Os títulos dos ensaios e os nomes dos centros são transcritos do registro e não foram traduzidos. O registro de um ensaio não é evidência de que o medicamento funcione para aquela indicação e não altera o nível de evidência nem a recomendação desta página.

| Número de registro | Título do ensaio | Fase | Situação | Participantes | Centro de pesquisa no Brasil | Período |
|------|------|------|------|------|------|------|
| [NCT02361801](https://clinicaltrials.gov/study/NCT02361801) | Liberal Versus Restrictive Use of Dobutamine in Cardiac Surgery | Phase 3 | Completed | 160 | Heart Institute | 2015-02 – 2018-06 |
| [NCT05953142](https://clinicaltrials.gov/study/NCT05953142) | Use of Dobutamine in Patients With Sepsis and Maintained Hypoperfusion After Initial Volemic Resuscitation. | Phase 2 | Unknown | 120 | Federal University of São Paulo | 2024-02-01 – 2026-03-31 |

Fonte: ClinicalTrials.gov (filtro AREA[LocationCountry]Brazil AND AREA[StudyType]INTERVENTIONAL); 2 registros encontrados, 2 exibidos, em ordem de fase e número de participantes. Consultado em 2026-12-25.

<!-- review:end br-lt-20261225-dobutamine_hydrochloride-1 -->

## Informações de Comercialização no Brasil

<!-- licenses:begin -->

| Registro | Produto | Situação |
|------|------|------|
| 103700582 | CLORIDRATO DE DOBUTAMINA | Ativo |
| 103700583 | DOBU | Ativo |
| 103870057 | CLORIDRATO DE DOBUTAMINA | Ativo |
| 104970256 | DOBTAN | Ativo |
| 113430117 | CLORIDRATO DE DOBUTAMINA | Ativo |
| 116370085 | DOBUTARISTON | Ativo |
| 116370139 | CLORIDRATO DE DOBUTAMINA | Ativo |
| 155620008 | DOBUTREX | Ativo |
| 100410194 | CLORIDRATO DE DOBUTAMINA | Cancelado |

<!-- licenses:end -->

<!-- review:begin br-lf-20261225-dobutamine_hydrochloride-1 -->

## Resumo dos fatos dos registros no Brasil

Esta tabela é gerada pelo programa a partir dos dados abertos de medicamentos da ANVISA usados neste relatório. Os dados de Dobutamine Hydrochloride têm 9 registros: 8 vigente(s) e 1 cancelado(s). Os números da tabela contam apenas os registros vigentes, e o texto da coluna de itens é transcrito da ANVISA, sem tradução.

| Categoria | Item (como consta na ANVISA) | Registros vigentes |
|------|------|------|
| Classe terapêutica | MEDICAMENTOS C/ ACAO NO MIOCARDIO | 3 |
| Classe terapêutica | OUTROS PRODUTOS COM ACAO NO MIOCARDIO E SISTEMA DE CONDUCAO | 3 |
| Classe terapêutica | OUTROS MEDICAMENTOS DE ACAO NO APARELHO CARDIOVASCULAR | 2 |

Fonte: dados abertos de medicamentos da ANVISA, conforme os dados usados neste relatório; contagem sobre 8 registros vigentes. O programa recalcula esta tabela sempre que os dados de registro mudam. Consultado em 2026-12-25.

<!-- review:end br-lf-20261225-dobutamine_hydrochloride-1 -->

## Considerações de Segurança

Consulte a bula para informações de segurança.

## Conclusão e Próximos Passos

**Decisão: Hold**

**Justificativa:**
- A previsão para alopecia baseia-se apenas na pontuação do modelo (nível L5), sem ensaios clínicos, sem estudos que avaliem a dobutamina nessa condição e sem mecanismo plausível. A única publicação é um relato veterinário sobre minoxidil.

**Para prosseguir, é necessário:**
- Dados do mecanismo de ação da dobutamina e uma hipótese biológica plausível para o folículo piloso
- Estudos pré-clínicos (in vitro ou em modelos animais) que avaliem efeito sobre o crescimento capilar
- Avaliação de viabilidade da via de administração, já que o fármaco é intravenoso e usado em ambiente hospitalar
- Dados completos de advertências e contraindicações da bula na ANVISA

<!-- review:begin log -->

## Registro de verificação

Abaixo está o registro de verificação desta página: afirmações conferidas com os dados oficiais de registro (dados abertos de medicamentos da ANVISA). As correções se limitam a fatos básicos; as previsões do modelo, os níveis de evidência e as conclusões não foram reescritos. A frase que dizia não haver dados sobre o mecanismo de ação foi substituída por um trecho da bula oficial ou da base de dados citada (com tradução não oficial).

| Data da verificação | Item | Ação | Fonte |
|------|------|------|------|
| 2026-12-21 | Frase “não há dados sobre o mecanismo de ação” substituída por trecho da bula dos EUA | Frase sobre a falta de dados do mecanismo de ação substituída por um trecho com fonte | [DailyMed: Dobutamine Hydrochloride In Dextrose (dobutamine hydrochloride) prescribing information, Baxter Healthcare Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=6b17b98b-e06d-42ed-925f-69aa2699dead) |
| 2026-12-25 | Resumo dos fatos dos registros da ANVISA no Brasil (contagem sobre 8 registros vigentes) | Seção com fontes acrescentada | [ANVISA — dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-12-25 | Ensaios registrados no Brasil: 2 (selecionados no ClinicalTrials.gov pelo país do centro de pesquisa) | Seção com fontes acrescentada | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Aviso de isenção de responsabilidade

Este conteúdo é apenas para fins de pesquisa e não constitui aconselhamento médico.
É necessária validação clínica antes de qualquer aplicação clínica.

---


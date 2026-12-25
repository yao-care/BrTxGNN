---
layout: default
title: Acarbose
parent: Apenas Predição do Modelo (L5)
nav_order: 16
evidence_level: L5
indication_count: 9
monitor_inn: "ACARBOSE"
predicted_indications: ["classic stiff person syndrome", "focal stiff limb syndrome", "thiamine-responsive dysfunction syndrome", "opsismodysplasia", "drug-induced localized lipodystrophy", "centrifugal lipodystrophy", "pressure-induced localized lipoatrophy", "idiopathic localized lipodystrophy", "pancreatic agenesis"]
last_modified_at: 2026-11-20
description: "Acarbose: nova indicação prevista, Síndrome da pessoa rígida clássica (nível de evidência L5). Indicação original: Diabetes mellitus tipo 2"
---

# Acarbose
{: .fs-9 }

Nível de evidência: **L5** | Indicações previstas: **9** 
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

## Acarbose: Do diabetes mellitus tipo 2 à síndrome da pessoa rígida clássica
{: .text-alpha }

## Resumo em Uma Frase

Acarbose é um inibidor da alfa-glicosidase intestinal, originalmente usado no tratamento do diabetes mellitus tipo 2.
O modelo TxGNN prevê que pode ser eficaz para a **síndrome da pessoa rígida clássica (classic stiff person syndrome)**, mas há **0 ensaios clínicos** e **0 publicações** que estudem diretamente essa doença; trata-se de uma previsão exclusivamente computacional.

## Visão Geral Rápida

| Item | Conteúdo |
|------|------|
| Indicação Original | Diabetes mellitus tipo 2 (relação registrada no grafo de conhecimento; os registros locais não trazem texto de indicação aprovada) |
| Nova Indicação Prevista | Síndrome da pessoa rígida clássica |
| Pontuação de Previsão TxGNN | 0,9965 |
| Nível de Evidência | L5 |
| Situação no Mercado Brasileiro | Comercializado (registros ativos: 1 de 4) |
| Número de Registros | 4 (ativos: 1) |
| Decisão Recomendada | Hold |

## Por que Esta Previsão é Razoável?

Segundo a seção “Mechanism of Action” da bula aprovada pela FDA dos EUA (Prescribing Information) para Acarbose (tradução não oficial): “Ao contrário das sulfonilureias, Acarbose Comprimidos não aumenta a secreção de insulina. A ação anti-hiperglicêmica da acarbose resulta de uma inibição competitiva e reversível da alfa-amilase pancreática e das enzimas alfa-glicosídeo hidrolases intestinais ligadas à membrana.” Texto original em inglês: "In contrast to sulfonylureas, Acarbose Tablets do not enhance insulin secretion. The antihyperglycemic action of acarbose results from a competitive, reversible inhibition of pancreatic alpha-amylase and membrane-bound intestinal alpha-glucoside hydrolase enzymes." ([DailyMed: acarbose prescribing information, Bryant Ranch Prepack](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=1ba7a072-03b0-41f2-be7a-101145bdef3a), versão de 2026-08-11; acessado em 2026-11-19). Segundo informações conhecidas, a acarbose atua na luz intestinal inibindo as alfa-glicosidases, o que retarda a absorção de carboidratos e reduz a glicemia pós-prandial.

A síndrome da pessoa rígida é um distúrbio autoimune da neurotransmissão GABAérgica, geralmente associado a anticorpos anti-GAD65. Não foi identificado vínculo mecanístico plausível com a acarbose. A pontuação alta (0,9965) vem do modelo TxGNN (deep learning) e pode refletir semelhanças que o modelo aprendeu entre doenças relacionadas, possivelmente a autoimunidade a GAD65 compartilhada com o diabetes, e não evidência biológica.

Em conclusão, a previsão não tem sustentação biológica nem clínica nos dados disponíveis e deve ser tratada como hipótese computacional.

Outras previsões do modelo também têm nível L5 e carecem de estudos diretos: síndrome do membro rígido focal, síndrome de disfunção responsiva à tiamina, opsismodisplasia, lipodistrofias localizadas (induzida por fármacos, centrífuga, induzida por pressão e idiopática) e agenesia pancreática.

## Evidências de Ensaios Clínicos

Atualmente não há ensaios clínicos relacionados registrados.

## Evidências da Literatura

Atualmente não há literatura relacionada para a síndrome da pessoa rígida clássica. (As publicações recuperadas para a previsão de agenesia pancreática, de menor posição, tratam de diabetes tipo 2, síndrome autoimune da insulina e modelos animais, e não abordam a doença prevista aqui.)

<!-- review:begin br-lt-20261225-acarbose-1 -->

## Ensaios clínicos registrados no Brasil

Esta tabela lista os ensaios clínicos intervencionais registrados no ClinicalTrials.gov que indicam Acarbose como intervenção estudada e que têm pelo menos um centro de pesquisa no Brasil. Ela não é a mesma coisa que a seção “Evidências de Ensaios Clínicos” desta página: aquela seção trata dos ensaios das indicações previstas pelo modelo, sem filtro de país, enquanto esta tabela responde se o medicamento tem ensaios registrados no Brasil. Os títulos dos ensaios e os nomes dos centros são transcritos do registro e não foram traduzidos. O registro de um ensaio não é evidência de que o medicamento funcione para aquela indicação e não altera o nível de evidência nem a recomendação desta página.

| Número de registro | Título do ensaio | Fase | Situação | Participantes | Centro de pesquisa no Brasil | Período |
|------|------|------|------|------|------|------|
| [NCT01316861](https://clinicaltrials.gov/study/NCT01316861) | Efficacy and Safety of Oral Acarbose Treatment in Patients With Type 2 Diabetes Mellitus | Phase 3 | Completed | 79 | Marcio Antonio Pereira Clinica | 2012-09 – 2013-05 |

Fonte: ClinicalTrials.gov (filtro AREA[LocationCountry]Brazil AND AREA[StudyType]INTERVENTIONAL); 1 registro encontrado, 1 exibido, em ordem de fase e número de participantes. Consultado em 2026-12-25.

<!-- review:end br-lt-20261225-acarbose-1 -->

## Informações de Comercialização no Brasil

<!-- licenses:begin -->

| Registro | Produto | Empresa detentora | Situação |
|------|------|------|------|
| 135690035 | AGLUCOSE | EMS SIGMA PHARMA LTDA | Ativo |
| 100200132 | STABILIC | UNIAO QUIMICA INTERNACIONAL LTDA | Cancelado |
| 104290084 | GLUCOBAY | BAYER S.A. | Cancelado |
| 170560074 | GLUCOBAY | BAYER S.A. | Cancelado |

<!-- licenses:end -->

<!-- review:begin br-lf-20261225-acarbose-1 -->

## Resumo dos fatos dos registros no Brasil

Esta tabela é gerada pelo programa a partir dos dados abertos de medicamentos da ANVISA usados neste relatório. Os dados de Acarbose têm 4 registros: 1 vigente(s) e 3 cancelado(s). Os números da tabela contam apenas os registros vigentes, e o texto da coluna de itens é transcrito da ANVISA, sem tradução.

| Categoria | Item (como consta na ANVISA) | Registros vigentes |
|------|------|------|
| Classe terapêutica | ANTIDIABETICOS | 1 |
| Categoria regulatória | Similar | 1 |
| Composição | Monofármaco | 1 |
| Empresa detentora | 00923140000131 - EMS SIGMA PHARMA LTDA | 1 |

Fonte: dados abertos de medicamentos da ANVISA, conforme os dados usados neste relatório; contagem sobre 1 registro vigente. O programa recalcula esta tabela sempre que os dados de registro mudam. Consultado em 2026-12-25.

<!-- review:end br-lf-20261225-acarbose-1 -->

## Considerações de Segurança

- **Contraindicações registradas no grafo de conhecimento** (não são texto de bula): doença renal, piureter, doença hepática, doença da vesícula biliar, cirrose hepática, doença inflamatória intestinal, hipoglicemia e lesão.
- **Interações medicamentosas**: foram identificadas 100 interações no total; as 20 listadas incluem principalmente nível moderado, por exemplo acetazolamida, salbutamol, babosa (folha de Aloe vera), alpelisibe, amprenavir, aripiprazol, asenapina, asparaginases, atazanavir, bedaquilina, bendroflumetiazida, benzfetamina, benzotiazida e betametasona. Há também interações de nível leve, como albiglutida, alclometasona tópica, ácido lipoico, amcinonida e anisindiona.

Consulte a bula para advertências e contraindicações oficiais.

## Conclusão e Próximos Passos

**Decisão: Hold**

**Justificativa:**
- A previsão é puramente computacional (L5), sem ensaios nem publicações sobre a síndrome da pessoa rígida clássica, e sem vínculo mecanístico plausível com a acarbose.

**Para prosseguir, é necessário:**
- Obter e analisar a bula da ANVISA (advertências e contraindicações), ainda ausente.
- Complementar os dados de mecanismo de ação (por exemplo, via DrugBank).
- Demonstrar um racional biológico direto, com estudos pré-clínicos ou clínicos na doença-alvo, antes de qualquer reavaliação.

<!-- review:begin log -->

## Registro de verificação

Abaixo está o registro de verificação desta página: afirmações conferidas com os dados oficiais de registro (dados abertos de medicamentos da ANVISA). As correções se limitam a fatos básicos; as previsões do modelo, os níveis de evidência e as conclusões não foram reescritos. A frase que dizia não haver dados sobre o mecanismo de ação foi substituída por um trecho da bula oficial ou da base de dados citada (com tradução não oficial).

| Data da verificação | Item | Ação | Fonte |
|------|------|------|------|
| 2026-11-19 | Frase “não há dados sobre o mecanismo de ação” substituída por trecho da bula dos EUA | Frase sobre a falta de dados do mecanismo de ação substituída por um trecho com fonte | [DailyMed: acarbose prescribing information, Bryant Ranch Prepack](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=1ba7a072-03b0-41f2-be7a-101145bdef3a) |
| 2026-12-25 | Resumo dos fatos dos registros da ANVISA no Brasil (contagem sobre 1 registro vigente) | Seção com fontes acrescentada | [ANVISA — dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-12-25 | Ensaios registrados no Brasil: 1 (selecionados no ClinicalTrials.gov pelo país do centro de pesquisa) | Seção com fontes acrescentada | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Aviso de isenção de responsabilidade

Este conteúdo é apenas para fins de pesquisa e não constitui aconselhamento médico.
É necessária validação clínica antes de qualquer aplicação clínica.

---


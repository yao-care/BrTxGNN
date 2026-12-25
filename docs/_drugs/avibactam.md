---
layout: default
title: Avibactam
parent: Apenas Predição do Modelo (L5)
nav_order: 94
drugbank_id: DB09060
evidence_level: L5
indication_count: 4
monitor_inn: "Avibactam"
predicted_indications: ["ureter tuberculosis", "urinary schistosomiasis", "polyclonal hyperviscosity syndrome", "hyperamylasemia"]
last_modified_at: 2026-11-24
description: "Avibactam: nova indicação prevista, Tuberculose do ureter (nível de evidência L5). Indicação original: Pielonefrite"
---

# Avibactam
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

## Avibactam: Da pielonefrite à tuberculose do ureter
{: .text-alpha }

## Resumo em Uma Frase

Avibactam é um inibidor de beta-lactamases, usado em combinação com um antibiótico beta-lactâmico; sua indicação original registrada no grafo de conhecimento é a pielonefrite.
O modelo TxGNN prevê que pode ser eficaz para **tuberculose do ureter (ureter tuberculosis)**, mas atualmente há **0 ensaios clínicos** e **0 publicações** apoiando esta direção.

---

## Visão Geral Rápida

| Item | Conteúdo |
|------|------|
| Indicação Original | Pielonefrite (relação registrada no grafo de conhecimento; os registros locais não trazem texto de indicação aprovada) |
| Nova Indicação Prevista | Tuberculose do ureter |
| Pontuação de Previsão TxGNN | 0,9911 |
| Nível de Evidência | L5 |
| Situação no Mercado Brasileiro | Comercializado (registros ativos: 2 de 3) |
| Número de Registros | 3 (ativos: 2) |
| Decisão Recomendada | Hold |

---

## Por que Esta Previsão é Razoável?

Segundo o ChEMBL (EMBL-EBI), o mecanismo de ação registrado para Avibactam é (tradução não oficial): “Inibidor da beta-lactamase bacteriana TEM”. Texto original em inglês: "Bacterial beta-lactamase TEM inhibitor" ([ChEMBL CHEMBL2107817 (avibactam sodium): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL2107817), CC BY-SA 3.0; acessado em 2026-12-01). Segundo informações conhecidas, o avibactam é um inibidor de beta-lactamases que não é um beta-lactâmico (cobre enzimas das classes A e C de Ambler e algumas da classe D) e é comercializado em combinação com a ceftazidima. A relação com a pielonefrite vem do modelo TxGNN (deep learning), e não de texto de bula; pode refletir similaridades que o modelo aprendeu entre doenças relacionadas, não evidência biológica.

A pontuação alta (0,9911) provavelmente reflete similaridades que o modelo TxGNN (deep learning) aprendeu entre doenças relacionadas, como infecções do trato urinário, e não evidência biológica. Há, porém, uma justificativa mecanística teórica: o *Mycobacterium tuberculosis* produz uma beta-lactamase de classe A codificada no cromossomo (BlaC), e o avibactam demonstrou, in vitro, inibir essa enzima. Isso é apenas raciocínio de contexto, sem respaldo em estudos incluídos nos dados compilados.

Qualquer uso clínico dependeria de associação com um beta-lactâmico. Como não há ensaios nem literatura sobre esta indicação, o mecanismo não pôde ser verificado com os dados disponíveis.

---

<!-- review:begin br-lt-20261225-avibactam-1 -->

## Ensaios clínicos registrados no Brasil

Esta tabela lista os ensaios clínicos intervencionais registrados no ClinicalTrials.gov que indicam Avibactam como intervenção estudada e que têm pelo menos um centro de pesquisa no Brasil. Ela não é a mesma coisa que a seção “Evidências de Ensaios Clínicos” desta página: aquela seção trata dos ensaios das indicações previstas pelo modelo, sem filtro de país, enquanto esta tabela responde se o medicamento tem ensaios registrados no Brasil. Os títulos dos ensaios e os nomes dos centros são transcritos do registro e não foram traduzidos. O registro de um ensaio não é evidência de que o medicamento funcione para aquela indicação e não altera o nível de evidência nem a recomendação desta página.

| Número de registro | Título do ensaio | Fase | Situação | Participantes | Centro de pesquisa no Brasil | Período |
|------|------|------|------|------|------|------|
| [NCT01808092](https://clinicaltrials.gov/study/NCT01808092) | A Study Comparing Ceftazidime-Avibactam Versus Meropenem in Hospitalized Adults With Nosocomial Pneumonia | Phase 3 | Completed | 969 | Research Site | 2013-04 – 2016-01 |
| [NCT01595438](https://clinicaltrials.gov/study/NCT01595438) | Ceftazidime-Avibactam Compared With Doripenem Followed by Oral Therapy for Hospitalized Adults With Complicated UTIs (Urinary Tract Infections) | Phase 3 | Completed | 598 | Research Site | 2012-10 – 2014-08 |

Fonte: ClinicalTrials.gov (filtro AREA[LocationCountry]Brazil AND AREA[StudyType]INTERVENTIONAL); 2 registros encontrados, 2 exibidos, em ordem de fase e número de participantes. Consultado em 2026-12-25.

<!-- review:end br-lt-20261225-avibactam-1 -->

## Informações de Comercialização no Brasil

<!-- licenses:begin -->

| Registro | Produto | Empresa detentora | Situação |
|------|------|------|------|
| 121100443 | TORGENA | PFIZER BRASIL LTDA | Ativo |
| 121100486 | RYAMBIC | PFIZER BRASIL LTDA | Ativo |
| 121100485 | CEFTAZIDIMA PENTAIDRATADA + AVIBACTAM SODICO | PFIZER BRASIL LTDA | Cancelado |

<!-- licenses:end -->

Os três registros pertencem à Pfizer Brasil Ltda. O texto de indicação aprovada não consta nos registros compilados.

---

<!-- review:begin br-lf-20261225-avibactam-1 -->

## Resumo dos fatos dos registros no Brasil

Esta tabela é gerada pelo programa a partir dos dados abertos de medicamentos da ANVISA usados neste relatório. Os dados de Avibactam têm 3 registros: 2 vigente(s) e 1 cancelado(s). Os números da tabela contam apenas os registros vigentes, e o texto da coluna de itens é transcrito da ANVISA, sem tradução.

| Categoria | Item (como consta na ANVISA) | Registros vigentes |
|------|------|------|
| Classe terapêutica | ANTIBACTERIANOS PARA USO SISTÊMICO | 2 |
| Categoria regulatória | Novo | 1 |
| Categoria regulatória | Similar | 1 |
| Empresa detentora | 61072393000133 - PFIZER BRASIL LTDA | 2 |

Fonte: dados abertos de medicamentos da ANVISA, conforme os dados usados neste relatório; contagem sobre 2 registros vigentes. O programa recalcula esta tabela sempre que os dados de registro mudam. Consultado em 2026-12-25.

<!-- review:end br-lf-20261225-avibactam-1 -->

## Considerações de Segurança

Consulte a bula para informações de segurança. Não foram encontradas interações medicamentosas nos dados compilados.

---

## Conclusão e Próximos Passos

**Decisão: Hold**

**Justificativa:**
A previsão para tuberculose do ureter tem pontuação alta, mas não conta com nenhum ensaio clínico ou publicação, sendo classificada como L5. O racional mecanístico (inibição in vitro da BlaC) é apenas teórico e não foi verificado com os dados disponíveis.

**Para prosseguir, é necessário:**
- Obter e analisar a bula da ANVISA (advertências e contraindicações), etapa bloqueante para a triagem de segurança
- Complementar os dados de mecanismo de ação (MOA) do avibactam
- Levantar estudos pré-clínicos e clínicos sobre avibactam associado a beta-lactâmicos na tuberculose, em especial a urogenital
- Confirmar os textos de indicação aprovada e as formas farmacêuticas dos registros brasileiros
- Avaliar a compatibilidade de via de administração (ainda pendente)

**Observação sobre as demais previsões:** as indicações de ranking inferior (esquistossomose urinária, síndrome de hiperviscosidade policlonal e hiperamilasemia) também são L5 e não têm justificativa mecanística plausível. Provavelmente refletem similaridades que o modelo TxGNN (deep learning) aprendeu entre doenças relacionadas, não evidência biológica, e não são recomendadas para avanço.

<!-- review:begin log -->

## Registro de verificação

Abaixo está o registro de verificação desta página: afirmações conferidas com os dados oficiais de registro (dados abertos de medicamentos da ANVISA). As correções se limitam a fatos básicos; as previsões do modelo, os níveis de evidência e as conclusões não foram reescritos. A frase que dizia não haver dados sobre o mecanismo de ação foi substituída por um trecho da bula oficial ou da base de dados citada (com tradução não oficial).

| Data da verificação | Item | Ação | Fonte |
|------|------|------|------|
| 2026-12-01 | Frase “não há dados sobre o mecanismo de ação” substituída por trecho da base de dados ChEMBL | Frase sobre a falta de dados do mecanismo de ação substituída por um trecho com fonte | [ChEMBL CHEMBL2107817 (avibactam sodium): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL2107817) |
| 2026-12-25 | Resumo dos fatos dos registros da ANVISA no Brasil (contagem sobre 2 registros vigentes) | Seção com fontes acrescentada | [ANVISA — dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-12-25 | Ensaios registrados no Brasil: 2 (selecionados no ClinicalTrials.gov pelo país do centro de pesquisa) | Seção com fontes acrescentada | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Aviso de isenção de responsabilidade

Este conteúdo é apenas para fins de pesquisa e não constitui aconselhamento médico.
É necessária validação clínica antes de qualquer aplicação clínica.

---


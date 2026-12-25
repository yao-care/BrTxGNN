---
layout: default
title: Relebactam
parent: Apenas Predição do Modelo (L5)
nav_order: 562
drugbank_id: DB12377
evidence_level: L5
indication_count: 3
monitor_inn: "Relebactam"
predicted_indications: ["hyperamylasemia", "polyclonal hyperviscosity syndrome", "congenital analbuminemia"]
last_modified_at: 2026-11-24
description: "Relebactam: nova indicação prevista, Hiperamilasemia (nível de evidência L5). Indicação original: Infecção do trato urinário e pielonefrite"
---

# Relebactam
{: .fs-9 }

Nível de evidência: **L5** | Indicações previstas: **3** 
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

## Relebactam: Da infecção do trato urinário à hiperamilasemia
{: .text-alpha }

## Resumo em Uma Frase

Relebactam é um inibidor de beta-lactamase, originalmente usado no tratamento de infecção do trato urinário e pielonefrite.
O modelo TxGNN prevê que pode ser eficaz para **Hiperamilasemia (Hyperamylasemia)**, mas atualmente há **0 ensaios clínicos** e **0 publicações** apoiando esta direção. Trata-se apenas de uma previsão do modelo.

---

## Visão Geral Rápida

| Item | Conteúdo |
|------|------|
| Indicação Original | Infecção do trato urinário e pielonefrite (relação registrada no grafo de conhecimento; o texto de indicação do registro local está vazio) |
| Nova Indicação Prevista | Hiperamilasemia |
| Pontuação de Previsão TxGNN | 0,9922 |
| Nível de Evidência | L5 |
| Situação no Mercado Brasileiro | Comercializado (registros ativos: 1 de 1) |
| Número de Registros | 1 (ativos: 1) |
| Decisão Recomendada | Hold |

---

## Por que Esta Previsão é Razoável?

Segundo o ChEMBL (EMBL-EBI), o mecanismo de ação registrado para Relebactam é (tradução não oficial): “Inibidor da beta-lactamase SHV-1; Inibidor da beta-lactamase bacteriana TEM; Inibidor de beta-lactamase; Inibidor da beta-lactamase hidrolisadora de carbapenêmicos KPC”. Texto original em inglês: "Beta-lactamase SHV-1 inhibitor; Bacterial beta-lactamase TEM inhibitor; Beta-lactamase inhibitor; Carbapenem-hydrolyzing beta-lactamase KPC inhibitor" ([ChEMBL CHEMBL3301605 (relebactam): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL3301605), CC BY-SA 3.0; acessado em 2026-11-19). Segundo informações conhecidas, o relebactam é um inibidor de beta-lactamase (classe dos diazabiciclooctanos), usado em associação com imipenem/cilastatina para restaurar a atividade contra bactérias Gram-negativas resistentes.

Não foi identificado um vínculo mecanístico claro entre o relebactam e a hiperamilasemia. O fármaco não tem efeito conhecido sobre o metabolismo da amilase nem sobre a regulação de enzimas pancreáticas. Qualquer associação seria especulativa (por exemplo, via comprometimento pancreático ou salivar relacionado a infecções) e não é sustentada pelos dados disponíveis.

A pontuação alta (0,9922) é uma previsão do modelo TxGNN (aprendizado profundo) e, isoladamente, não constitui evidência biológica ou clínica. Outras previsões do modelo, como a síndrome de hiperviscosidade policlonal e a analbuminemia congênita, também não têm fundamento mecanístico plausível.

---

## Informações de Comercialização no Brasil

<!-- licenses:begin -->

| Registro | Produto | Empresa detentora | Situação |
|------|------|------|------|
| 101710236 | RECARBRIO | MERCK SHARP & DOHME FARMACEUTICA LTDA. | Ativo |

<!-- licenses:end -->

---

<!-- review:begin br-lf-20261225-relebactam-1 -->

## Resumo dos fatos dos registros no Brasil

Esta tabela é gerada pelo programa a partir dos dados abertos de medicamentos da ANVISA usados neste relatório. Os dados de Relebactam têm 1 registros: 1 vigentes e 0 cancelados. Os números da tabela contam apenas os registros vigentes, e o texto da coluna de itens é transcrito da ANVISA, sem tradução.

| Categoria | Item (como consta na ANVISA) | Registros vigentes |
|------|------|------|
| Classe terapêutica | ANTIBACTERIANO | 1 |
| Categoria regulatória | Novo | 1 |
| Empresa detentora | 03560974000118 - MERCK SHARP & DOHME FARMACEUTICA LTDA. | 1 |

Fonte: dados abertos de medicamentos da ANVISA, conforme os dados usados neste relatório; contagem sobre os 1 registros vigentes. O programa recalcula esta tabela sempre que os dados de registro mudam. Consultado em 2026-12-25.

<!-- review:end br-lf-20261225-relebactam-1 -->

## Considerações de Segurança

Consulte a bula para informações de segurança.

Não foram encontradas interações medicamentosas registradas nos dados compilados.

---

## Conclusão e Próximos Passos

**Decisão: Hold**

**Justificativa:**
- Não há ensaios clínicos nem literatura sobre relebactam em hiperamilasemia, e não existe vínculo mecanístico plausível. A previsão é apenas do modelo (nível L5).

**Para prosseguir, é necessário:**
- Obter e analisar a bula da ANVISA (advertências e contraindicações), hoje uma lacuna bloqueante para a triagem de segurança.
- Obter os dados de mecanismo de ação no DrugBank.
- Realizar busca sistemática de literatura e de registros de ensaios sobre relebactam e elevação de amilase (inclusive como possível evento adverso, e não como indicação).
- Gerar evidência pré-clínica ou mecanística antes de qualquer consideração de reposicionamento.

<!-- review:begin log -->

## Registro de verificação

Abaixo está o registro de verificação desta página: afirmações conferidas com os dados oficiais de registro (dados abertos de medicamentos da ANVISA). As correções se limitam a fatos básicos; as previsões do modelo, os níveis de evidência e as conclusões não foram reescritos. A frase que dizia não haver dados sobre o mecanismo de ação foi substituída por um trecho da bula oficial ou da base de dados citada (com tradução não oficial).

| Data da verificação | Item | Ação | Fonte |
|------|------|------|------|
| 2026-11-19 | Frase “não há dados sobre o mecanismo de ação” substituída por trecho da base de dados ChEMBL | Frase sobre a falta de dados do mecanismo de ação substituída por um trecho com fonte (revisado em 2026-11-20; versão anterior guardada no registro) | [ChEMBL CHEMBL3301605 (relebactam): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL3301605) |
| 2026-12-25 | Resumo dos fatos dos registros da ANVISA no Brasil (contagem sobre 1 registros vigentes) | Seção com fontes acrescentada | [ANVISA — dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |

<!-- review:end log -->

## Aviso de isenção de responsabilidade

Este conteúdo é apenas para fins de pesquisa e não constitui aconselhamento médico.
É necessária validação clínica antes de qualquer aplicação clínica.

---


---
layout: default
title: Cloroquina Dihydrochloride
parent: Apenas Predição do Modelo (L5)
nav_order: 257
evidence_level: L5
indication_count: 4
drugbank_id: DB00608
monitor_inn: "Chloroquine"
predicted_indications: ["rheumatoid factor-positive polyarticular juvenile idiopathic arthritis", "rheumatoid nodulosis", "juvenile chronic polyarthritis", "juvenile idiopathic arthritis"]
last_modified_at: 2026-12-22
description: "Cloroquina Dihydrochloride: nova indicação prevista, Artrite idiopática juvenil poliarticular com fator reumatoide positivo (rheumatoid factor-positive polyarticular juvenile idiopathic arthritis) (nível de evidência L5)."
---

# Cloroquina Dihydrochloride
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

## Cloroquina Dihydrochloride: Artrite idiopática juvenil poliarticular com fator reumatoide positivo (rheumatoid factor-positive polyarticular juvenile idiopathic arthritis)
{: .text-alpha }

## Resumo em Uma Frase

A cloroquina é um medicamento da classe dos antimaláricos, com registros ativos no Brasil.
O modelo TxGNN prevê que ela possa ser eficaz para **artrite idiopática juvenil poliarticular com fator reumatoide positivo (rheumatoid factor-positive polyarticular juvenile idiopathic arthritis)**, mas **não há ensaios clínicos registrados** e a única publicação associada diretamente a esta previsão trata de outro fármaco (leflunomida), de modo que a previsão se apoia apenas no modelo.

## Visão Geral Rápida

| Item | Conteúdo |
|------|------|
| Indicação Original | ANTIMALARICOS |
| Nova Indicação Prevista | Artrite idiopática juvenil poliarticular com fator reumatoide positivo (rheumatoid factor-positive polyarticular juvenile idiopathic arthritis) |
| Pontuação de Previsão TxGNN | 0.9941 |
| Nível de Evidência | L5 |
| Situação no Mercado Brasileiro | Comercializado (registros ativos: 2 de 2) |
| Número de Registros | 2 (ativos: 2) |
| Decisão Recomendada | Hold |

## Por que Esta Previsão é Razoável?

Segundo a seção “Mechanism of Action” da bula aprovada pela FDA dos EUA (Prescribing Information) para Cloroquina Dihydrochloride (tradução não oficial): “A cloroquina, uma 4-aminoquinolina, é um agente antiprotozoário. O mecanismo preciso pelo qual a cloroquina apresenta atividade não é conhecido. A cloroquina pode exercer seu efeito contra espécies de Plasmodium concentrando-se nas vesículas ácidas do parasita e inibindo a polimerização do heme.” Texto original em inglês: "Chloroquine, a 4-aminoquinoline, is an anti-protozoal agent. The precise mechanism by which chloroquine exhibits activity is not known. Chloroquine, may exert its effect against Plasmodium species by concentrating in the acid vesicles of the parasite and by inhibiting polymerization of heme." ([DailyMed: chloroquine phosphate prescribing information, Rising Pharma Holdings, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=06c69e2b-211b-4746-9f3a-f86d36520570), versão de 2026-10-21; acessado em 2026-12-21). Segundo informações conhecidas, a cloroquina pertence à classe dos antimaláricos e tem efeitos imunomoduladores: inibição da função lisossomal, da sinalização dos receptores TLR7/TLR9 e da apresentação de antígenos. Esses mecanismos são biologicamente plausíveis em artrites autoimunes.

A relação com a nova indicação é indireta. Os antimaláricos foram historicamente usados como agentes antirreumáticos de ação lenta, e textos antigos sobre artrite crônica juvenil os mencionam em estratégias terapêuticas. Porém, a única publicação ligada a esta previsão específica descreve uma coorte com leflunomida, não com cloroquina. Não há, portanto, evidência clínica direta para este fármaco nesta doença.

A pontuação alta do modelo indica associação estatística, não demonstração de eficácia.

## Evidências de Ensaios Clínicos

Atualmente não há ensaios clínicos relacionados registrados.

## Evidências da Literatura

| PMID | Ano | Tipo | Periódico | Principais Achados |
|------|-----|------|------|---------|
| [24334641](https://pubmed.ncbi.nlm.nih.gov/24334641/) | 2014 | Coorte | The Journal of Rheumatology | Descreve a experiência prática prospectiva de longo prazo com leflunomida na artrite idiopática juvenil. Não avalia a cloroquina. |

## Informações de Comercialização no Brasil

<!-- licenses:begin -->

| Registro | Produto | Situação |
|------|------|------|
| 102980110 | QUINACRIS | Ativo |
| 112080031 | LQFEX - CLOROQUINA | Ativo |

<!-- licenses:end -->

<!-- review:begin br-lf-20261225-cloroquina_dihydrochloride-1 -->

## Resumo dos fatos dos registros no Brasil

Esta tabela é gerada pelo programa a partir dos dados abertos de medicamentos da ANVISA usados neste relatório. Os dados de Cloroquina Dihydrochloride têm 2 registros: 2 vigentes e 0 cancelados. Os números da tabela contam apenas os registros vigentes, e o texto da coluna de itens é transcrito da ANVISA, sem tradução.

| Categoria | Item (como consta na ANVISA) | Registros vigentes |
|------|------|------|
| Classe terapêutica | ANTIMALARICOS | 2 |

Fonte: dados abertos de medicamentos da ANVISA, conforme os dados usados neste relatório; contagem sobre os 2 registros vigentes. O programa recalcula esta tabela sempre que os dados de registro mudam. Consultado em 2026-12-25.

<!-- review:end br-lf-20261225-cloroquina_dihydrochloride-1 -->

## Considerações de Segurança

Consulte a bula para informações de segurança.

Observação: entre as publicações associadas às previsões deste fármaco há um relato de caso de bloqueio atrioventricular de terceiro grau durante tratamento com cloroquina. Isso reforça a necessidade de monitoramento cardíaco e oftalmológico, especialmente em crianças.

## Conclusão e Próximos Passos

**Decisão: Hold**

**Justificativa:**
A previsão tem pontuação alta no modelo, mas não há ensaios clínicos nem estudo que avalie a cloroquina diretamente nesta doença. O nível de evidência é L5. Os dados de segurança da bula também não estão disponíveis.

**Para prosseguir, é necessário:**
- Obter e analisar a bula da ANVISA (advertências e contraindicações)
- Levantar os dados de mecanismo de ação em fontes como o DrugBank
- Realizar revisão sistemática da literatura sobre cloroquina e hidroxicloroquina na artrite idiopática juvenil
- Comparar cloroquina com hidroxicloroquina, esta com melhor perfil de segurança
- Definir plano de monitoramento cardíaco e retiniano para uso pediátrico

<!-- review:begin log -->

## Registro de verificação

Abaixo está o registro de verificação desta página: afirmações conferidas com os dados oficiais de registro (dados abertos de medicamentos da ANVISA). As correções se limitam a fatos básicos; as previsões do modelo, os níveis de evidência e as conclusões não foram reescritos. A frase que dizia não haver dados sobre o mecanismo de ação foi substituída por um trecho da bula oficial ou da base de dados citada (com tradução não oficial).

| Data da verificação | Item | Ação | Fonte |
|------|------|------|------|
| 2026-12-21 | Frase “não há dados sobre o mecanismo de ação” substituída por trecho da bula dos EUA | Frase sobre a falta de dados do mecanismo de ação substituída por um trecho com fonte | [DailyMed: chloroquine phosphate prescribing information, Rising Pharma Holdings, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=06c69e2b-211b-4746-9f3a-f86d36520570) |
| 2026-12-25 | Resumo dos fatos dos registros da ANVISA no Brasil (contagem sobre 2 registros vigentes) | Seção com fontes acrescentada | [ANVISA — dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |

<!-- review:end log -->

## Aviso de isenção de responsabilidade

Este conteúdo é apenas para fins de pesquisa e não constitui aconselhamento médico.
É necessária validação clínica antes de qualquer aplicação clínica.

---


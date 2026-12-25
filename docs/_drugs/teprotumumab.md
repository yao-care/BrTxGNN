---
layout: default
title: Teprotumumab
parent: Apenas Predição do Modelo (L5)
nav_order: 613
evidence_level: L5
indication_count: 10
last_modified_at: 2026-11-24
description: "Teprotumumab: nova indicação prevista, Monossomia do X (Monosomy X) (nível de evidência L5). Indicação original: Imunossupressor"
monitor_inn: "teprotumumab"
predicted_indications: ["monosomy X", "esophageal varices with bleeding", "esophageal varices without bleeding", "mixed gonadal dysgenesis", "mitochondrial oxidative phosphorylation disorder due to nuclear DNA anomalies", "Turner syndrome due to structural X chromosome anomalies", "mosaic monosomy X", "sex chromosome disorder of sex development", "varicose disease", "X chromosome number anomaly"]
---

# Teprotumumab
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

## Teprotumumabe: De imunossupressor para monossomia do X (previsão sem sustentação clínica)
{: .text-alpha }

## Resumo em Uma Frase

Teprotumumabe (TEPEZZA) é um anticorpo monoclonal que inibe o receptor do fator de crescimento semelhante à insulina tipo 1 (IGF-1R). Nos dados da ANVISA, o medicamento consta na classe "imunossupressor".
O modelo TxGNN (deep learning) prevê que pode ser eficaz para **monossomia do X (Monosomy X)**, mas há **0 ensaios clínicos** e **0 publicações** apoiando esta direção. A pontuação vem do modelo TxGNN (deep learning) e pode refletir semelhanças que o modelo aprendeu entre doenças relacionadas, não evidência biológica.

<!-- review:begin br-lic-20261201s-teprotumumab-1 -->

> **Correção de verificação (2026-12-01)**: Texto original: “No Brasil, o único registro existente o classifica como "imunossupressor".” Removidos números ou situação fixos dos registros (revisão de 2026-12-01): mudam com os dados semanais da ANVISA; os números e a situação atualizados estão no resumo rápido e na tabela de registros da seção de comercialização. Fonte: [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv).

<!-- review:end br-lic-20261201s-teprotumumab-1 -->

## Visão Geral Rápida

| Item | Conteúdo |
|------|------|
| Indicação Original | Imunossupressor |
| Nova Indicação Prevista | Monossomia do X (Monosomy X) |
| Pontuação de Previsão TxGNN | 0,9979 |
| Nível de Evidência | L5 |
| Situação no Mercado Brasileiro | Comercializado (registros ativos: 1 de 2) |
| Número de Registros | 2 (ativos: 1) |
| Decisão Recomendada | Hold |

## Por que Esta Previsão é Razoável?

Segundo a seção “Mechanism of Action” da bula aprovada pela FDA dos EUA (Prescribing Information) para Teprotumumab (tradução não oficial): “O mecanismo de ação do teprotumumabe-trbw em pacientes com Doença Ocular da Tireoide não foi totalmente caracterizado. O teprotumumabe-trbw liga-se ao IGF-1R e bloqueia sua ativação e sinalização.” Texto original em inglês: "Teprotumumab-trbw's mechanism of action in patients with Thyroid Eye Disease has not been fully characterized. Teprotumumab-trbw binds to IGF-1R and blocks its activation and signaling." ([DailyMed: Tepezza (teprotumumab) prescribing information, Horizon Therapeutics USA, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=3e6c54a1-cefd-4a5b-a855-ab9f268b6cce), versão de 2026-09-28; acessado em 2026-11-19). Segundo informações conhecidas, o teprotumumabe é um anticorpo monoclonal inibidor do IGF-1R, e a classificação regulatória brasileira o descreve apenas como imunossupressor.

A monossomia do X (síndrome de Turner) é uma alteração cromossômica que cursa com baixa estatura e disgenesia gonadal. O eixo do IGF-1 tem relação com o crescimento, o que pode ajudar a entender a pontuação do modelo TxGNN (deep learning), que pode refletir semelhanças aprendidas entre doenças relacionadas, não evidência biológica.

No entanto, a lógica terapêutica é contrária: bloquear o IGF-1R tende a prejudicar o crescimento, e não a favorecê-lo. Não há justificativa terapêutica plausível. A pontuação elevada do TxGNN (deep learning) pode refletir semelhanças aprendidas pelo modelo entre doenças relacionadas, não evidência biológica, e não tem respaldo de ensaios ou literatura.

## Outras Indicações Previstas (Todas L5, Hold)

Nenhuma das demais previsões apresenta ensaios clínicos ou literatura.

| Posição | Doença prevista | Pontuação TxGNN | Observação |
|------|------|------|------|
| 2 | Varizes esofágicas com sangramento | 0,9964 | Sem vínculo mecanístico claro; hipertensão portal não tem o IGF-1R como alvo estabelecido |
| 3 | Varizes esofágicas sem sangramento | 0,9964 | Pontuação idêntica à anterior, o que pode refletir semelhanças aprendidas pelo modelo TxGNN (deep learning), não evidência biológica |
| 4 | Disgenesia gonadal mista | 0,9950 | Pode refletir semelhanças aprendidas pelo modelo TxGNN (deep learning) com a monossomia do X, não evidência biológica |
| 5 | Distúrbio da fosforilação oxidativa mitocondrial por alterações do DNA nuclear | 0,9944 | Vínculo apenas especulativo via metabolismo |
| 6 | Síndrome de Turner por anomalias estruturais do X | 0,9937 | Mesma ressalva da monossomia do X |
| 7 | Monossomia do X em mosaico | 0,9937 | Mesma ressalva da monossomia do X |
| 8 | Distúrbio do desenvolvimento sexual por cromossomos sexuais | 0,9934 | Categoria ampla, derivada de vizinhança ontológica |
| 9 | Doença varicosa | 0,9933 | Remodelação vascular é hipótese especulativa |
| 10 | Anomalia do número de cromossomos X | 0,9932 | Categoria geral sem justificativa mecanística |

## Informações de Comercialização no Brasil

<!-- licenses:begin -->

| Registro | Produto | Empresa detentora | Situação |
|------|------|------|------|
| 102440025 | TEPEZZA | AMGEN BIOTECNOLOGIA DO BRASIL LTDA. | Ativo |
| 154280002 | TEPEZZA | HORIZON THERAPEUTICS BRASIL LTDA. | Cancelado |

<!-- licenses:end -->

<!-- review:begin br-lf-20261225-teprotumumab-1 -->

## Resumo dos fatos dos registros no Brasil

Esta tabela é gerada pelo programa a partir dos dados abertos de medicamentos da ANVISA usados neste relatório. Os dados de Teprotumumab têm 2 registros: 1 vigentes e 1 cancelados. Os números da tabela contam apenas os registros vigentes, e o texto da coluna de itens é transcrito da ANVISA, sem tradução.

| Categoria | Item (como consta na ANVISA) | Registros vigentes |
|------|------|------|
| Classe terapêutica | IMUNOSUPRESSOR | 1 |
| Categoria regulatória | Biológico | 1 |
| Composição | Monofármaco | 1 |
| Empresa detentora | 18774815000193 - AMGEN BIOTECNOLOGIA DO BRASIL LTDA. | 1 |

Fonte: dados abertos de medicamentos da ANVISA, conforme os dados usados neste relatório; contagem sobre os 1 registros vigentes. O programa recalcula esta tabela sempre que os dados de registro mudam. Consultado em 2026-12-25.

<!-- review:end br-lf-20261225-teprotumumab-1 -->

## Considerações de Segurança

- **Interações Medicamentosas**: foram identificadas 45 interações, todas de gravidade moderada nos 20 itens detalhados. Todas envolvem medicamentos antidiabéticos, entre eles acarbose, albiglutida, alogliptina, metformina, pioglitazona, canagliflozina, clorpropamida, dapagliflozina, saxagliptina, dulaglutida, empagliflozina, linagliptina, glimepirida, semaglutida, acetoexamida, ertugliflozina, exenatida, glipizida, glibenclamida e insulina humana. Recomenda-se monitorar a glicemia em pacientes diabéticos.

Para demais informações de segurança, consulte a bula.

## Conclusão e Próximos Passos

**Decisão: Hold**

**Justificativa:**
Não há ensaios clínicos nem literatura para nenhuma das indicações previstas (nível L5). Além disso, o mecanismo conhecido (inibição do IGF-1R) é contrário ao benefício esperado em doenças com déficit de crescimento.

<!-- review:begin br-lic-20261106-teprotumumab-1 -->

> **Correção de verificação (2026-11-06)**: Texto original: “Além disso, o mecanismo conhecido (inibição do IGF-1R) é contrário ao benefício esperado em doenças com déficit de crescimento, e o único registro brasileiro está cancelado.” Removido: a afirmação de que os registros estariam cancelados, vencidos ou inválidos não correspondia aos dados de registro (dados abertos de medicamentos da ANVISA, em 2026-11-06). Os números atualizados de registros estão no resumo rápido e nas informações de comercialização. Fonte: [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv).

<!-- review:end br-lic-20261106-teprotumumab-1 -->

**Para prosseguir, é necessário:**
- Dados do mecanismo de ação detalhado, obtidos de fontes como o DrugBank
- Bula do ANVISA com advertências e contraindicações, hoje ausente e que impede a triagem de segurança
- Evidências pré-clínicas ou clínicas que sustentem qualquer das indicações previstas
- Avaliação de compatibilidade de via de administração e de similaridade com a indicação original
- Reavaliação do status regulatório

<!-- review:begin br-lic-20261106-teprotumumab-2 -->

> **Correção de verificação (2026-11-06)**: Texto original: “Reavaliação do status regulatório, já que o registro está cancelado” Removido: a afirmação de que os registros estariam cancelados, vencidos ou inválidos não correspondia aos dados de registro (dados abertos de medicamentos da ANVISA, em 2026-11-06). Os números atualizados de registros estão no resumo rápido e nas informações de comercialização. Fonte: [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv).

<!-- review:end br-lic-20261106-teprotumumab-2 -->

<!-- review:begin log -->

## Registro de verificação

Abaixo está o registro de verificação desta página: afirmações conferidas com os dados oficiais de registro (dados abertos de medicamentos da ANVISA). As correções se limitam a fatos básicos; as previsões do modelo, os níveis de evidência e as conclusões não foram reescritos. A frase que dizia não haver dados sobre o mecanismo de ação foi substituída por um trecho da bula oficial ou da base de dados citada (com tradução não oficial).

| Data da verificação | Item | Ação | Fonte |
|------|------|------|------|
| 2026-11-06 | Removido: “e o único registro brasileiro está cancelado” | Corrigido (revisado em 2026-11-24; versão anterior guardada no registro) | [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-11-06 | Removido: “já que o registro está cancelado” | Corrigido (revisado em 2026-11-24; versão anterior guardada no registro) | [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-11-19 | Frase “não há dados sobre o mecanismo de ação” substituída por trecho da bula dos EUA | Frase sobre a falta de dados do mecanismo de ação substituída por um trecho com fonte | [DailyMed: Tepezza (teprotumumab) prescribing information, Horizon Therapeutics USA, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=3e6c54a1-cefd-4a5b-a855-ab9f268b6cce) |
| 2026-12-01 | „No Brasil, o único registro existente o classifica como "imunossupressor".“ → „Nos dados da ANVISA, o medicamento consta na classe "imunossupressor".“ | Corrigido | [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-12-25 | Resumo dos fatos dos registros da ANVISA no Brasil (contagem sobre 1 registros vigentes) | Seção com fontes acrescentada | [ANVISA — dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |

<!-- review:end log -->

## Aviso de isenção de responsabilidade

Este conteúdo é apenas para fins de pesquisa e não constitui aconselhamento médico.
É necessária validação clínica antes de qualquer aplicação clínica.

---


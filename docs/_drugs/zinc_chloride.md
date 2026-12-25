---
layout: default
title: Zinc Chloride
parent: Apenas Predição do Modelo (L5)
nav_order: 681
evidence_level: L5
indication_count: 3
last_modified_at: 2026-12-01
description: "Zinc Chloride: nova indicação prevista, Retinopatia Diabética Não Proliferativa Grave (severe nonproliferativ… (nível de evidência L5). No Brasil, registros na ANVISA: 1 (ativos: 1)"
monitor_inn: "ZINC CHLORIDE"
predicted_indications: ["severe nonproliferative diabetic retinopathy", "Sjogren syndrome", "dry eye syndrome"]
---

# Zinc Chloride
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

## Cloreto de Zinco: De nutriente parenteral para retinopatia diabética não proliferativa grave
{: .text-alpha }

## Resumo em Uma Frase

Cloreto de zinco é um oligoelemento originalmente usado como nutriente parenteral (nutrição parenteral).
O modelo TxGNN prevê que pode ser eficaz para **Retinopatia Diabética Não Proliferativa Grave (severe nonproliferative diabetic retinopathy)**,
mas atualmente há **0 ensaios clínicos** e **0 publicações** apoiando esta direção; trata-se apenas de uma previsão computacional.

## Visão Geral Rápida

| Item | Conteúdo |
|------|------|
| Indicação Original | Não consta nos dados locais |
| Nova Indicação Prevista | Retinopatia Diabética Não Proliferativa Grave (severe nonproliferative diabetic retinopathy) |
| Pontuação de Previsão TxGNN | 0,9934 |
| Nível de Evidência | L5 |
| Situação no Mercado Brasileiro | Comercializado (registros ativos: 1 de 1) |
| Número de Registros | 1 (ativos: 1) |
| Decisão Recomendada | Hold |

<!-- review:begin br-lic-20261201y-zinc_chloride-1 -->

> **Correção de verificação (2026-12-01)**: Texto original: “Indicação Original / Nutrientes parenterais” O texto anterior era a classe/indicação de um produto com vários componentes (ADDAVEN), no qual Zinc Chloride é apenas um dos componentes; os dados locais não têm produto próprio deste fármaco com indicação. Fonte: [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv).

<!-- review:end br-lic-20261201y-zinc_chloride-1 -->

## Por que Esta Previsão é Razoável?

Segundo a seção “Mechanism of Action” da bula aprovada pela FDA dos EUA (Prescribing Information) para Zinc Chloride (tradução não oficial): “O zinco é um oligoelemento essencial. O zinco atua como cofator de várias enzimas, incluindo DNA polimerases, RNA polimerases, álcool desidrogenase e fosfatases alcalinas. O zinco é um coordenador do dobramento estrutural de proteínas, como o dobramento do motivo “dedo de zinco”, que interage com uma variedade de proteínas, lipídios e ácidos nucleicos.” Texto original em inglês: "Zinc is an essential trace element. Zinc functions as a cofactor of various enzymes including DNA polymerases, RNA polymerases, alcohol dehydrogenase, and alkaline phosphatases. Zinc is a coordinator of protein structural folding, such as folding of “Zinc finger” motif that interacts with a variety of proteins, lipids, and nucleic acids." ([DailyMed: zinc sulfate prescribing information, Camber Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=49698d00-f44b-4b1f-ae34-6b9067911757), versão de 2026-03-04; acessado em 2026-11-19). Segundo informações conhecidas, o cloreto de zinco é uma fonte de zinco usada em nutrição parenteral para repor as necessidades desse oligoelemento. Sua eficácia como suplemento nutricional é estabelecida, e mecanisticamente poderia ser aplicável à retinopatia diabética.

O zinco participa da defesa antioxidante (por exemplo, na superóxido dismutase Cu/Zn) e do metabolismo da retina, o que pode se relacionar ao estresse oxidativo na retinopatia diabética. Essa ligação, porém, é especulativa e não é sustentada por evidências nos dados compilados para este relatório. A pontuação do modelo (0.9934) é muito alta, mas vem do modelo TxGNN (deep learning) e pode refletir similaridades que o modelo aprendeu entre doenças relacionadas, não evidência biológica.

Vale notar que o uso original (infusão intravenosa como nutriente) é muito diferente do uso previsto (doença ocular). A via de administração e a segurança ocular do cloreto de zinco para essa finalidade não foram avaliadas.

### Outras previsões do modelo

| Indicação Prevista | Pontuação TxGNN | Nível de Evidência | Comentário |
|------|------|------|------|
| Síndrome de Sjögren (Sjogren syndrome) | 0,9918 | L5 | Zinco atua na regulação imune e na função epitelial/mucosa; hipótese sem evidência de apoio |
| Síndrome do olho seco (dry eye syndrome) | 0,9918 | L5 | Racional plausível (integridade epitelial, cicatrização, ação antioxidante), mas não verificado; provavelmente não é independente da previsão de Sjögren, pois o olho seco é característica central dessa doença |

## Informações de Comercialização no Brasil

<!-- licenses:begin -->

| Registro | Produto | Situação |
|------|------|------|
| 100410165 | ADDAVEN | Ativo |

<!-- licenses:end -->

<!-- review:begin br-lf-20261225-zinc_chloride-1 -->

## Resumo dos fatos dos registros no Brasil

Esta tabela é gerada pelo programa a partir dos dados abertos de medicamentos da ANVISA usados neste relatório. Os dados de Zinc Chloride têm 1 registros: 1 vigentes e 0 cancelados. Os números da tabela contam apenas os registros vigentes, e o texto da coluna de itens é transcrito da ANVISA, sem tradução.

| Categoria | Item (como consta na ANVISA) | Registros vigentes |
|------|------|------|
| Classe terapêutica | NUTRIENTES PARENTERAIS | 1 |

Fonte: dados abertos de medicamentos da ANVISA, conforme os dados usados neste relatório; contagem sobre os 1 registros vigentes. O programa recalcula esta tabela sempre que os dados de registro mudam. Consultado em 2026-12-25.

<!-- review:end br-lf-20261225-zinc_chloride-1 -->

## Considerações de Segurança

- **Contraindicações sugeridas pelo grafo de conhecimento** (relações do modelo, não texto de bula): meta-hemoglobinemia, sulfo-hemoglobinemia, deficiência de G6PD, doença de depósito de glicogênio, cistinúria, galactosemia, deficiência de piruvato desidrogenase E3, meta-hemoglobinemia por deficiência de meta-hemoglobina redutase, doença de Wilson, doenças do metabolismo do ferro e hemocromatose hereditária.
- **Interações Medicamentosas**: foram identificadas 76 interações no total; as 20 listadas nos dados compilados incluem:
  - **Moderadas**: tetraciclina, minociclina, levofloxacino (provável redução da absorção por quelação; separar os horários de administração é uma medida usual, a confirmar em fontes oficiais).
  - **Leves**: corticosteroides (hidrocortisona, triamcinolona, dexametasona, betametasona, budesonida, prednisona, prednisolona) e imunossupressores/imunobiológicos (abatacepte, adalimumabe, alefacepte, anakinra, imunoglobulinas antilinfocitárias/antitimocitárias, azatioprina, baricitinibe, basiliximabe, belatacepte).

Para advertências e contraindicações da bula, consulte a bula; não foi possível obter esses dados da ANVISA.

## Conclusão e Próximos Passos

**Decisão: Hold**

**Justificativa:**
- A previsão tem pontuação alta, mas é apenas computacional (L5): não há ensaios clínicos nem literatura, não há dados de mecanismo de ação e as informações de bula não foram obtidas.

<!-- review:begin br-lic-20261106-zinc_chloride-1 -->

> **Correção de verificação (2026-11-06)**: Texto original: “A previsão tem pontuação alta, mas é apenas computacional (L5): não há ensaios clínicos nem literatura, não há dados de mecanismo de ação, o único registro no Brasil está cancelado e as informações de bula não foram obtidas.” Removido: a afirmação de que os registros estariam cancelados, vencidos ou inválidos não correspondia aos dados de registro (dados abertos de medicamentos da ANVISA, em 2026-11-06). Os números atualizados de registros estão no resumo rápido e nas informações de comercialização. Fonte: [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv).

<!-- review:end br-lic-20261106-zinc_chloride-1 -->

**Para prosseguir, é necessário:**
- Obter e analisar a bula na ANVISA (advertências e contraindicações), etapa que bloqueia a triagem de segurança.
- Complementar os dados de mecanismo de ação (por exemplo, via DrugBank).
- Realizar busca sistemática de literatura pré-clínica e clínica sobre zinco em retinopatia diabética, síndrome de Sjögren e olho seco.
- Avaliar a compatibilidade de via e formulação (uso ocular/tópico vs. parenteral) e a segurança ocular.
- Considerar as previsões de Sjögren e olho seco em conjunto, dada sua relação biológica.

<!-- review:begin log -->

## Registro de verificação

Abaixo está o registro de verificação desta página: afirmações conferidas com os dados oficiais de registro (dados abertos de medicamentos da ANVISA). As correções se limitam a fatos básicos; as previsões do modelo, os níveis de evidência e as conclusões não foram reescritos. A frase que dizia não haver dados sobre o mecanismo de ação foi substituída por um trecho da bula oficial ou da base de dados citada (com tradução não oficial).

| Data da verificação | Item | Ação | Fonte |
|------|------|------|------|
| 2026-11-06 | Removido: “o único registro no Brasil está cancelado” | Corrigido (revisado em 2026-11-24; versão anterior guardada no registro) | [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-11-12 | Tabela: registro 100410165 (ADDAVEN) está ativo, não cancelado | Substituído pela tabela de registros gerada por programa (antes: Corrigido) | [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-11-19 | Frase “não há dados sobre o mecanismo de ação” substituída por trecho da bula dos EUA | Frase sobre a falta de dados do mecanismo de ação substituída por um trecho com fonte | [DailyMed: zinc sulfate prescribing information, Camber Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=49698d00-f44b-4b1f-ae34-6b9067911757) |
| 2026-12-01 | Indicação Original: «Nutrientes parenterais» → «Não consta nos dados locais» | Corrigido | [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-12-01 | description: «Nutrientes parenterais» → «Não consta nos dados locais» | Corrigido | [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-12-25 | Resumo dos fatos dos registros da ANVISA no Brasil (contagem sobre 1 registros vigentes) | Seção com fontes acrescentada | [ANVISA — dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |

<!-- review:end log -->

## Aviso de isenção de responsabilidade

Este conteúdo é apenas para fins de pesquisa e não constitui aconselhamento médico.
É necessária validação clínica antes de qualquer aplicação clínica.

---


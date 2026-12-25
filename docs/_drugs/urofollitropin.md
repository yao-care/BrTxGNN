---
layout: default
title: Urofollitropin
parent: Apenas Predição do Modelo (L5)
nav_order: 661
evidence_level: L5
indication_count: 9
last_modified_at: 2026-11-24
description: "Urofollitropin: nova indicação prevista, Enxaqueca (migraine disorder) (nível de evidência L5). Indicação original: Hormônio gonadotrófico"
monitor_inn: "urofollitropin"
predicted_indications: ["migraine disorder", "migraine with brainstem aura", "cauda equina syndrome", "His bundle tachycardia", "restless legs syndrome", "obsolete neurogenic bladder (disease)", "multifocal atrial tachycardia (disease)", "postural orthostatic tachycardia syndrome", "Raynaud disease"]
---

# Urofollitropin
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

## Urofollitropina: De hormônio gonadotrófico para enxaqueca
{: .text-alpha }

## Resumo em Uma Frase

Urofollitropina é uma gonadotrofina com atividade de FSH (hormônio folículo-estimulante), registrada na ANVISA como "hormônio gonadotrófico".
O modelo TxGNN prevê que pode ser eficaz para **enxaqueca (migraine disorder)**,
mas atualmente há **0 ensaios clínicos** e **0 publicações** apoiando esta direção: trata-se apenas de uma previsão do modelo TxGNN (aprendizado profundo).

## Visão Geral Rápida

| Item | Conteúdo |
|------|------|
| Indicação Original | Hormônio gonadotrófico |
| Nova Indicação Prevista | Enxaqueca (migraine disorder) |
| Pontuação de Previsão TxGNN | 0,9985 |
| Nível de Evidência | L5 |
| Situação no Mercado Brasileiro | Comercializado (registros ativos: 1 de 4) |
| Número de Registros | 4 (ativos: 1) |
| Decisão Recomendada | Hold |

## Por que Esta Previsão é Razoável?

Segundo o ChEMBL (EMBL-EBI), o mecanismo de ação registrado para Urofollitropin é (tradução não oficial): “Agonista do receptor do hormônio folículo-estimulante”. Texto original em inglês: "Follicle stimulating hormone receptor agonist" ([ChEMBL CHEMBL1201520 (urofollitropin): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1201520), CC BY-SA 3.0; acessado em 2026-11-19). Segundo informações conhecidas, a urofollitropina é uma gonadotrofina baseada em FSH, e sua função como hormônio gonadotrófico está registrada na ANVISA. Mecanisticamente, não há uma ligação estabelecida com a enxaqueca.

Uma hipótese especulativa seria a modulação hormonal de enxaquecas sensíveis a estrogênio ou relacionadas à menstruação. No entanto, essa hipótese não é sustentada por nenhum dado compilado para este relatório. A pontuação alta vem do modelo TxGNN (deep learning) e pode refletir semelhanças que o modelo aprendeu entre doenças relacionadas, não evidência biológica, sem ensaios ou literatura que a corroborem.

Outras indicações previstas, como enxaqueca com aura de tronco encefálico, síndrome da cauda equina, taquicardia do feixe de His, síndrome das pernas inquietas, síndrome da taquicardia postural ortostática e doença de Raynaud, também têm pontuações ≥ 0.99. Todas são de nível L5, sem evidências, e várias parecem artefatos do modelo (por exemplo, a síndrome da cauda equina, de manejo cirúrgico, e a bexiga neurogênica, cujo termo está obsoleto na ontologia).

## Informações de Comercialização no Brasil

<!-- licenses:begin -->

| Registro | Produto | Empresa detentora | Situação |
|------|------|------|------|
| 187590013 | FOSTIMON-M | BESINS HEALTHCARE BRASIL COMERCIAL E DISTRIBUIDORA | Ativo |
| 123610009 | FOSTIMON | UCB BIOPHARMA LTDA. | Cancelado |
| 123610080 | FOSTIMON-M | UCB BIOPHARMA LTDA. | Cancelado |
| 128760016 | BRAVELLE | LABORATÓRIOS FERRING LTDA | Cancelado |

<!-- licenses:end -->

<!-- review:begin br-lf-20261225-urofollitropin-1 -->

## Resumo dos fatos dos registros no Brasil

Esta tabela é gerada pelo programa a partir dos dados abertos de medicamentos da ANVISA usados neste relatório. Os dados de Urofollitropin têm 4 registros: 1 vigentes e 3 cancelados. Os números da tabela contam apenas os registros vigentes, e o texto da coluna de itens é transcrito da ANVISA, sem tradução.

| Categoria | Item (como consta na ANVISA) | Registros vigentes |
|------|------|------|
| Classe terapêutica | HORMONIO GONADOTROFICO | 1 |
| Categoria regulatória | Biológico | 1 |
| Composição | Monofármaco | 1 |
| Empresa detentora | 11082598000393 - BESINS HEALTHCARE BRASIL COMERCIAL E DISTRIBUIDORA DE MEDICAMEN | 1 |

Fonte: dados abertos de medicamentos da ANVISA, conforme os dados usados neste relatório; contagem sobre os 1 registros vigentes. O programa recalcula esta tabela sempre que os dados de registro mudam. Consultado em 2026-12-25.

<!-- review:end br-lf-20261225-urofollitropin-1 -->

## Considerações de Segurança

- **Interações Medicamentosas**: foi identificada 1 interação de gravidade moderada, com **ganirelix** (fonte: DDInter). Como o ganirelix é um antagonista do GnRH usado em protocolos de reprodução assistida, a combinação exige avaliação do contexto clínico.

Para advertências e contraindicações, consulte a bula.

## Conclusão e Próximos Passos

**Decisão: Hold**

**Justificativa:**
A previsão se baseia apenas na pontuação do modelo (L5), sem ensaios clínicos, sem literatura e sem mecanismo plausível.

<!-- review:begin br-lic-20261106-urofollitropin-1 -->

> **Correção de verificação (2026-11-06)**: Texto original: “A previsão se baseia apenas na pontuação do modelo (L5), sem ensaios clínicos, sem literatura e sem mecanismo plausível. Além disso, o único registro no Brasil está cancelado, e não há produto comercializado.” Removido: a afirmação de que os registros estariam cancelados, vencidos ou inválidos não correspondia aos dados de registro (dados abertos de medicamentos da ANVISA, em 2026-11-06). Os números atualizados de registros estão no resumo rápido e nas informações de comercialização. Fonte: [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv).

<!-- review:end br-lic-20261106-urofollitropin-1 -->

**Para prosseguir, é necessário:**
- Obter e analisar a bula na ANVISA (advertências e contraindicações), etapa que bloqueia a triagem de segurança
- Complementar os dados do mecanismo de ação via DrugBank
- Realizar revisão de literatura sobre FSH/gonadotrofinas e enxaqueca (por exemplo, enxaqueca menstrual) para verificar se há base mínima
- Avaliar a viabilidade regulatória e comercial, dado o cancelamento do registro e a ausência de dados de via de administração

<!-- review:begin log -->

## Registro de verificação

Abaixo está o registro de verificação desta página: afirmações conferidas com os dados oficiais de registro (dados abertos de medicamentos da ANVISA). As correções se limitam a fatos básicos; as previsões do modelo, os níveis de evidência e as conclusões não foram reescritos. A frase que dizia não haver dados sobre o mecanismo de ação foi substituída por um trecho da bula oficial ou da base de dados citada (com tradução não oficial).

| Data da verificação | Item | Ação | Fonte |
|------|------|------|------|
| 2026-11-06 | Removido: “Além disso, o único registro no Brasil está cancelado, e não há produto comercializado” | Corrigido (revisado em 2026-11-24; versão anterior guardada no registro) | [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-11-19 | Frase “não há dados sobre o mecanismo de ação” substituída por trecho da base de dados ChEMBL | Frase sobre a falta de dados do mecanismo de ação substituída por um trecho com fonte (revisado em 2026-11-20; versão anterior guardada no registro) | [ChEMBL CHEMBL1201520 (urofollitropin): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1201520) |
| 2026-12-25 | Resumo dos fatos dos registros da ANVISA no Brasil (contagem sobre 1 registros vigentes) | Seção com fontes acrescentada | [ANVISA — dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |

<!-- review:end log -->

## Aviso de isenção de responsabilidade

Este conteúdo é apenas para fins de pesquisa e não constitui aconselhamento médico.
É necessária validação clínica antes de qualquer aplicação clínica.

---


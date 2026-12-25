---
layout: default
title: Hidroxocobalamina Acetate
parent: Apenas Predição do Modelo (L5)
nav_order: 457
evidence_level: L5
indication_count: 2
drugbank_id: DB00200
monitor_inn: "Hydroxocobalamin"
predicted_indications: ["esophageal varices with bleeding", "esophageal varices without bleeding"]
last_modified_at: 2026-12-22
description: "Hidroxocobalamina Acetate: nova indicação prevista, varizes esofágicas com sangramento (esophageal varices with bleeding) (nível de evidência L5). Indicação original: MONOVITAMINAS EXCETO VITAMINA K"
---

# Hidroxocobalamina Acetate
{: .fs-9 }

Nível de evidência: **L5** | Indicações previstas: **2** 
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

## Hidroxocobalamina Acetate: varizes esofágicas com sangramento (esophageal varices with bleeding)
{: .text-alpha }

## Resumo em Uma Frase

Hidroxocobalamina acetato é uma forma de vitamina B12, registrada no Brasil na categoria de monovitaminas e antianêmicos.
O modelo TxGNN prevê que pode ser eficaz para **varizes esofágicas com sangramento (esophageal varices with bleeding)**, mas atualmente há **0 ensaios clínicos** e **0 publicações** apoiando esta direção.

## Visão Geral Rápida

| Item | Conteúdo |
|------|------|
| Indicação Original | MONOVITAMINAS EXCETO VITAMINA K; OUTROS ANTIANEMICOS |
| Nova Indicação Prevista | varizes esofágicas com sangramento (esophageal varices with bleeding) |
| Pontuação de Previsão TxGNN | 0.9923 |
| Nível de Evidência | L5 |
| Situação no Mercado Brasileiro | Comercializado (registros ativos: 4 de 4) |
| Número de Registros | 4 (ativos: 4) |
| Decisão Recomendada | Hold |

## Por que Esta Previsão é Razoável?

Segundo a seção “Mechanism of Action” da bula aprovada pela FDA dos EUA (Prescribing Information) para Hidroxocobalamina Acetate (tradução não oficial): “O cianeto é um veneno extremamente tóxico. Na ausência de tratamento rápido e adequado, a exposição a uma dose alta de cianeto pode resultar em morte em poucos minutos devido à inibição da citocromo oxidase, que resulta na parada da respiração celular. […] Cada molécula de hidroxocobalamina pode se ligar a um íon cianeto, substituindo por ele o ligante hidroxo ligado ao íon cobalto trivalente, para formar cianocobalamina, que é então excretada na urina.” Texto original em inglês: "Cyanide is an extremely toxic poison. In the absence of rapid and adequate treatment, exposure to a high dose of cyanide can result in death within minutes due to the inhibition of cytochrome oxidase resulting in arrest of cellular respiration. […] Each hydroxocobalamin molecule can bind one cyanide ion by substituting it for the hydroxo ligand linked to the trivalent cobalt ion, to form cyanocobalamin, which is then excreted in the urine." ([DailyMed: Cyanokit (hydroxocobalamin) prescribing information, BTG INTERNATIONAL INC.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=d56fcc8d-bd64-46ab-b0c0-2124bd745a6b), versão de 2023-04-27; acessado em 2026-12-21). Não há, portanto, uma ligação mecanística sustentada por dados entre o fármaco e a nova indicação prevista.

Uma hipótese plausível, porém especulativa e não verificada, é que a hidroxocobalamina capte óxido nítrico (NO) e possa, assim, reduzir a vasodilatação esplâncnica mediada por NO e a hipertensão portal, que é o principal fator envolvido no sangramento das varizes. Nenhum ensaio clínico ou publicação nos dados compilados sustenta essa hipótese.

O tratamento padrão do sangramento varicoso (vasoativos como terlipressina ou octreotida, ligadura endoscópica e profilaxia antibiótica) não tem relação mecanística com a cobalamina. A pontuação do TxGNN é apenas uma previsão do modelo.

## Informações de Comercialização no Brasil

<!-- licenses:begin -->

| Registro | Produto | Situação |
|------|------|------|
| 100431458 | BEDOZE | Ativo |
| 104440050 | ETNA | Ativo |
| 109740008 | CRONOBÊ | Ativo |
| 109740383 | VITAMINA B12 | Ativo |

<!-- licenses:end -->

<!-- review:begin br-lf-20261225-hidroxocobalamina_acetate-1 -->

## Resumo dos fatos dos registros no Brasil

Esta tabela é gerada pelo programa a partir dos dados abertos de medicamentos da ANVISA usados neste relatório. Os dados de Hidroxocobalamina Acetate têm 4 registros: 4 vigente(s) e 0 cancelado(s). Os números da tabela contam apenas os registros vigentes, e o texto da coluna de itens é transcrito da ANVISA, sem tradução.

| Categoria | Item (como consta na ANVISA) | Registros vigentes |
|------|------|------|
| Classe terapêutica | MONOVITAMINAS EXCETO VITAMINA K | 3 |
| Classe terapêutica | OUTROS ANTIANEMICOS | 1 |

Fonte: dados abertos de medicamentos da ANVISA, conforme os dados usados neste relatório; contagem sobre 4 registros vigentes. O programa recalcula esta tabela sempre que os dados de registro mudam. Consultado em 2026-12-25.

<!-- review:end br-lf-20261225-hidroxocobalamina_acetate-1 -->

## Considerações de Segurança

Consulte a bula para informações de segurança. Não foram encontradas interações medicamentosas nos dados compilados para este relatório.

## Conclusão e Próximos Passos

**Decisão: Hold**

**Justificativa:**
A previsão se baseia apenas no modelo (nível L5), sem ensaios clínicos nem literatura sobre varizes esofágicas, e sem dados de mecanismo ou de segurança da bula.

**Para prosseguir, é necessário:**
- Obter e analisar a bula aprovada pela ANVISA (advertências e contraindicações), etapa bloqueante para a triagem de segurança
- Complementar os dados de mecanismo de ação (por exemplo, via DrugBank)
- Realizar busca sistemática de estudos pré-clínicos e clínicos sobre captação de óxido nítrico e hipertensão portal
- Avaliar a compatibilidade das vias de administração com o cenário de sangramento agudo e de profilaxia

<!-- review:begin log -->

## Registro de verificação

Abaixo está o registro de verificação desta página: afirmações conferidas com os dados oficiais de registro (dados abertos de medicamentos da ANVISA). As correções se limitam a fatos básicos; as previsões do modelo, os níveis de evidência e as conclusões não foram reescritos. A frase que dizia não haver dados sobre o mecanismo de ação foi substituída por um trecho da bula oficial ou da base de dados citada (com tradução não oficial).

| Data da verificação | Item | Ação | Fonte |
|------|------|------|------|
| 2026-12-21 | Frase “não há dados sobre o mecanismo de ação” substituída por trecho da bula dos EUA | Frase sobre a falta de dados do mecanismo de ação substituída por um trecho com fonte | [DailyMed: Cyanokit (hydroxocobalamin) prescribing information, BTG INTERNATIONAL INC.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=d56fcc8d-bd64-46ab-b0c0-2124bd745a6b) |
| 2026-12-25 | Resumo dos fatos dos registros da ANVISA no Brasil (contagem sobre 4 registros vigentes) | Seção com fontes acrescentada | [ANVISA — dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |

<!-- review:end log -->

## Aviso de isenção de responsabilidade

Este conteúdo é apenas para fins de pesquisa e não constitui aconselhamento médico.
É necessária validação clínica antes de qualquer aplicação clínica.

---


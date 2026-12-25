---
layout: default
title: Degarelix
parent: Apenas Predição do Modelo (L5)
nav_order: 254
drugbank_id: DB06699
evidence_level: L5
indication_count: 10
monitor_inn: "DEGARELIX"
predicted_indications: ["hypertrichosis (disease)", "Ambras type hypertrichosis universalis congenita", "syndrome with a Dandy-Walker malformation as major feature", "malformation syndrome with odontal and/or periodontal component", "isolated genetic hair shaft abnormality", "allergic urticaria", "cold urticaria", "familial male-limited precocious puberty", "centra precocious puberty 1", "familial isolated trichomegaly"]
last_modified_at: 2026-11-24
description: "Degarelix: nova indicação prevista, Hipertricose (hypertrichosis (disease)) (nível de evidência L5). No Brasil, registros na ANVISA: 1 (ativos: 1)"
---

# Degarelix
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

## Degarelix: antagonista do receptor de GnRH → Hipertricose (hypertrichosis (disease))
{: .text-alpha }

## Resumo em Uma Frase

Degarelix é um antagonista do receptor do hormônio liberador de gonadotrofinas (GnRH), que reduz a produção de testosterona.
O modelo TxGNN prevê que pode ser eficaz para **Hipertricose (hypertrichosis (disease))**, mas atualmente há **0 ensaios clínicos** e **0 publicações** apoiando esta direção; trata-se apenas de uma previsão computacional.

## Visão Geral Rápida

| Item | Conteúdo |
|------|------|
| Indicação Original | Não consta nos dados locais |
| Nova Indicação Prevista | Hipertricose (hypertrichosis (disease)) |
| Pontuação de Previsão TxGNN | 0,9999 |
| Nível de Evidência | L5 |
| Situação no Mercado Brasileiro | Comercializado (registros ativos: 1 de 1) |
| Número de Registros | 1 (ativos: 1) |
| Decisão Recomendada | Hold |

## Por que Esta Previsão é Razoável?

Segundo a seção “Mechanism of Action” da bula aprovada pela FDA dos EUA (Prescribing Information) para Degarelix (tradução não oficial): “O degarelix é um antagonista do receptor de GnRH. Ele se liga de forma reversível aos receptores de GnRH da hipófise, reduzindo assim a liberação de gonadotrofinas e, consequentemente, de testosterona.” Texto original em inglês: "Degarelix is a GnRH receptor antagonist. It binds reversibly to the pituitary GnRH receptors, thereby reducing the release of gonadotropins and consequently testosterone." ([DailyMed: Firmagon (degarelix) prescribing information, Ferring Pharmaceuticals Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=ab11dd8a-0fd9-4013-89ab-e114557c7e4b), versão de 2024-01-30; acessado em 2026-11-19). Segundo o conhecimento farmacológico geral, o degarelix bloqueia o receptor de GnRH na hipófise, reduz a liberação de LH e FSH e, com isso, diminui a testosterona e os androgênios derivados.

A relação com a hipertricose é fraca. A hipertricose costuma ser um crescimento excessivo de pelos que não depende de androgênios (ao contrário do hirsutismo), de modo que suprimir androgênios não deveria, em princípio, corrigi-la. A pontuação muito alta (0,9999) reflete apenas a previsão do modelo, sem estudos que a sustentem.

Portanto, a plausibilidade mecanística é baixa e a previsão deve ser tratada como hipótese a ser investigada, não como indicação com respaldo clínico.

## Informações de Comercialização no Brasil

<!-- licenses:begin -->

| Registro | Produto | Empresa detentora | Situação |
|------|------|------|------|
| 128760017 | FIRMAGON | LABORATÓRIOS FERRING LTDA | Ativo |

<!-- licenses:end -->

<!-- review:begin br-lf-20261225-degarelix-1 -->

## Resumo dos fatos dos registros no Brasil

Esta tabela é gerada pelo programa a partir dos dados abertos de medicamentos da ANVISA usados neste relatório. Os dados de Degarelix têm 1 registros: 1 vigentes e 0 cancelados. Os números da tabela contam apenas os registros vigentes, e o texto da coluna de itens é transcrito da ANVISA, sem tradução.

| Categoria | Item (como consta na ANVISA) | Registros vigentes |
|------|------|------|
| Classe terapêutica | OUTROS HORMONIOS MEDIADORES E PRODUTOS EQUIVALENTES | 1 |
| Categoria regulatória | Novo | 1 |
| Composição | Associação | 1 |
| Empresa detentora | 74232034000148 - LABORATÓRIOS FERRING LTDA | 1 |

Fonte: dados abertos de medicamentos da ANVISA, conforme os dados usados neste relatório; contagem sobre os 1 registros vigentes. O programa recalcula esta tabela sempre que os dados de registro mudam. Consultado em 2026-12-25.

<!-- review:end br-lf-20261225-degarelix-1 -->

## Considerações de Segurança

- **Interações Medicamentosas**: foram identificadas 100 interações no total; entre as listadas, as de gravidade **maior** são com **cisaprida** e **dolasetrona**. Há interações de gravidade moderada com, entre outros, claritromicina, levofloxacino, ondansetrona, granisetrona, palonosetrona, famotidina, loperamida e diversos laxantes (bisacodil, lactulose, lactitol, polietilenoglicol, citrato e hidróxido de magnésio, óleo mineral, óleo de rícino, glicerina, ácido picossulfúrico). A interação com metronidazol é de gravidade menor. Muitas delas envolvem risco de prolongamento do intervalo QT ou distúrbios eletrolíticos.
- Os dados compilados também associam o fármaco a cautela em condições como síndrome do QT longo (congênita ou familiar), torsades de pointes, doença hepática, doença da vesícula biliar e deficiência de potássio. Isso não provém do texto da bula.

Para advertências e contraindicações formais, consulte a bula.

## Conclusão e Próximos Passos

**Decisão: Hold**

**Justificativa:**
- Não há ensaios clínicos nem publicações sobre degarelix em hipertricose, o mecanismo é pouco plausível e a previsão se apoia somente na pontuação do modelo.

**Para prosseguir, é necessário:**
- Dados detalhados do mecanismo de ação (MOA) do fármaco
- Revisão da literatura sobre antagonismo de GnRH e crescimento de pelos não dependente de androgênios
- Texto da bula da ANVISA (advertências e contraindicações) para a triagem de segurança
- Evidência pré-clínica ou clínica que sustente a hipótese antes de qualquer avanço

<!-- review:begin log -->

## Registro de verificação

Abaixo está o registro de verificação desta página: afirmações conferidas com os dados oficiais de registro (dados abertos de medicamentos da ANVISA). As correções se limitam a fatos básicos; as previsões do modelo, os níveis de evidência e as conclusões não foram reescritos. A frase que dizia não haver dados sobre o mecanismo de ação foi substituída por um trecho da bula oficial ou da base de dados citada (com tradução não oficial).

| Data da verificação | Item | Ação | Fonte |
|------|------|------|------|
| 2026-11-19 | Frase “não há dados sobre o mecanismo de ação” substituída por trecho da bula dos EUA | Frase sobre a falta de dados do mecanismo de ação substituída por um trecho com fonte | [DailyMed: Firmagon (degarelix) prescribing information, Ferring Pharmaceuticals Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=ab11dd8a-0fd9-4013-89ab-e114557c7e4b) |
| 2026-12-25 | Resumo dos fatos dos registros da ANVISA no Brasil (contagem sobre 1 registros vigentes) | Seção com fontes acrescentada | [ANVISA — dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |

<!-- review:end log -->

## Aviso de isenção de responsabilidade

Este conteúdo é apenas para fins de pesquisa e não constitui aconselhamento médico.
É necessária validação clínica antes de qualquer aplicação clínica.

---


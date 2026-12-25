---
layout: default
title: Indomethacin
parent: Apenas Predição do Modelo (L5)
nav_order: 367
evidence_level: L5
indication_count: 10
monitor_inn: "Indomethacin"
predicted_indications: ["brachydactyly-syndactyly syndrome", "colobomatous microphthalmia-rhizomelic dysplasia syndrome", "acromesomelic dysplasia, Hunter-Thompson type", "WHIM syndrome", "brachyolmia-amelogenesis imperfecta syndrome", "brachyolmia", "myosclerosis", "juvenile idiopathic arthritis", "rheumatoid factor-positive polyarticular juvenile idiopathic arthritis", "rheumatoid nodulosis"]
last_modified_at: 2026-10-31
description: "Indomethacin: nova indicação prevista, Síndrome de braquidactilia-sindactilia (brachydactyly-syndactyly syndrome) (nível de evidência L5). Indicação original: ANTINFLAMATORIOS ANTIREUMATICOS"
---

# Indomethacin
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

## Indometacina: inibidor da ciclo-oxigenase (anti-inflamatório não esteroide) → síndrome de braquidactilia-sindactilia (brachydactyly-syndactyly syndrome)
{: .text-alpha }

## Resumo em Uma Frase

Indometacina é um anti-inflamatório não esteroide, que age inibindo a ciclo-oxigenase (COX-1 e COX-2).
O modelo TxGNN prevê que pode ser eficaz para **síndrome de braquidactilia-sindactilia (brachydactyly-syndactyly syndrome)**, mas **não há ensaios clínicos nem publicações** apoiando esta previsão; trata-se de uma previsão exclusivamente computacional.

## Visão Geral Rápida

| Item | Conteúdo |
|------|------|
| Indicação Original | ANTINFLAMATORIOS ANTIREUMATICOS |
| Nova Indicação Prevista | Síndrome de braquidactilia-sindactilia (brachydactyly-syndactyly syndrome) |
| Pontuação de Previsão TxGNN | 0,9997 |
| Nível de Evidência | L5 |
| Situação no Mercado Brasileiro | Comercializado (registros ativos: 1 de 8) |
| Número de Registros | 8 (ativos: 1) |
| Decisão Recomendada | Hold |

## Por que Esta Previsão é Razoável?

Os dados compilados para este relatório não trazem uma descrição detalhada do mecanismo de ação. Segundo o conhecimento geral, a indometacina inibe as enzimas COX-1 e COX-2, reduzindo a produção de prostaglandinas e, com isso, a inflamação, a dor e a febre.

A síndrome de braquidactilia-sindactilia é uma malformação congênita rara dos membros, em geral de origem genética. A inibição da COX não tem papel plausível na correção de um defeito do desenvolvimento esquelético. Não foi estabelecida nenhuma ligação mecanística entre o fármaco e esta doença.

A pontuação alta (0,9997) provavelmente reflete um artefato da estrutura da rede de dados do modelo, e não uma justificativa biológica. A previsão deve ser tratada com grande cautela.

## Informações de Comercialização no Brasil

<!-- licenses:begin -->

| Registro | Produto | Empresa detentora | Situação |
|------|------|------|------|
| 137640119 | INDOCID | ASPEN PHARMA INDÚSTRIA FARMACÊUTICA LTDA | Ativo |
| 100290170 | INDOCID | ORGANON FARMACÊUTICA LTDA. | Cancelado |
| 102350368 | INDOMETACINA | EMS S/A | Cancelado |
| 103700236 | METACIDIL | LABORATÓRIO TEUTO BRASILEIRO S/A | Cancelado |
| 104540039 | AGILISIN | DAIICHI SANKYO BRASIL FARMACÊUTICA LTDA | Cancelado |
| 108840349 | IQUEGO - INDOMETACINA | INDÚSTRIA QUÍMICA DO ESTADO DE GOIÁS S/A - IQUEGO | Cancelado |
| 110650032 | INDOCID | PRODOME QUÍMICA E FARMACÊUTICA LTDA | Cancelado |
| 126030019 | INDOMETACINA | ÍTACA LABORATÓRIOS LTDA | Cancelado |

<!-- licenses:end -->

<!-- review:begin br-lf-20261225-indomethacin-1 -->

## Resumo dos fatos dos registros no Brasil

Esta tabela é gerada pelo programa a partir dos dados abertos de medicamentos da ANVISA usados neste relatório. Os dados de Indomethacin têm 8 registros: 1 vigentes e 7 cancelados. Os números da tabela contam apenas os registros vigentes, e o texto da coluna de itens é transcrito da ANVISA, sem tradução.

| Categoria | Item (como consta na ANVISA) | Registros vigentes |
|------|------|------|
| Classe terapêutica | ANTINFLAMATORIOS ANTIREUMATICOS | 1 |
| Categoria regulatória | Novo | 1 |
| Composição | Monofármaco | 1 |
| Empresa detentora | 02433631000120 - ASPEN PHARMA INDÚSTRIA FARMACÊUTICA LTDA | 1 |

Fonte: dados abertos de medicamentos da ANVISA, conforme os dados usados neste relatório; contagem sobre os 1 registros vigentes. O programa recalcula esta tabela sempre que os dados de registro mudam. Consultado em 2026-12-25.

<!-- review:end br-lf-20261225-indomethacin-1 -->

## Considerações de Segurança

- **Interações Medicamentosas** (100 interações registradas; exemplos): 
  - Moderadas: ácido acetilsalicílico, hidrocortisona, dexametasona, betametasona, budesonida, triamcinolona, metformina, glimepirida, clorpropamida, mesalazina, balsalazida, aprepitanto, citrato de potássio, bicarbonato de potássio, ácido picossulfúrico e polietilenoglicol com eletrólitos.
  - Leves: famotidina, ranitidina, cimetidina e linaclotida.

## Conclusão e Próximos Passos

**Decisão: Hold**

**Justificativa:**
Não há ensaios clínicos nem literatura sobre o uso da indometacina nesta síndrome, e não existe mecanismo plausível. A previsão é apenas computacional e não sustenta, por ora, investimento em desenvolvimento.

**Para prosseguir, é necessário:**
- Evidência biológica ou pré-clínica que ligue a inibição da COX à fisiopatologia desta síndrome
- Dados detalhados do mecanismo de ação
- Informações de advertências e contraindicações da bula aprovada pela ANVISA
- Revisão da previsão por especialista em doenças genéticas raras do esqueleto

<!-- review:begin log -->

## Registro de verificação

Abaixo está o registro de verificação desta página: afirmações conferidas com os dados oficiais de registro (dados abertos de medicamentos da ANVISA). As correções se limitam a fatos básicos; as previsões do modelo, os níveis de evidência e as conclusões não foram reescritos.

| Data da verificação | Item | Ação | Fonte |
|------|------|------|------|
| 2026-12-25 | Resumo dos fatos dos registros da ANVISA no Brasil (contagem sobre 1 registros vigentes) | Seção com fontes acrescentada | [ANVISA — dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |

<!-- review:end log -->

## Aviso de isenção de responsabilidade

Este conteúdo é apenas para fins de pesquisa e não constitui aconselhamento médico.
É necessária validação clínica antes de qualquer aplicação clínica.

---


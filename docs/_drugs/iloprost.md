---
layout: default
title: Iloprost
parent: Apenas Predição do Modelo (L5)
nav_order: 361
evidence_level: L5
indication_count: 4
last_modified_at: 2026-11-24
description: "Iloprost: nova indicação prevista, Hipotricose simples do couro cabeludo (hypotrichosis simplex of the s… (nível de evidência L5). Indicação original: PROSTAGLANDINAS"
monitor_inn: "iloprost"
predicted_indications: ["hypotrichosis simplex of the scalp", "congenital hypotrichosis milia", "pulmonary arteriovenous malformation (disease)", "diffuse alopecia areata"]
---

# Iloprost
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

## Iloprosta: De prostaglandinas para hipotricose simples do couro cabeludo
{: .text-alpha }

## Resumo em Uma Frase

Iloprosta (iloprost) é um análogo estável da prostaciclina, registrado no Brasil como VENTAVIS, com a indicação original descrita como "PROSTAGLANDINAS".
O modelo TxGNN prevê que pode ser eficaz para **hipotricose simples do couro cabeludo (hypotrichosis simplex of the scalp)**, porém **sem nenhum ensaio clínico e sem nenhuma publicação** apoiando esta direção específica; trata-se de uma previsão puramente computacional.

---

## Visão Geral Rápida

| Item | Conteúdo |
|------|------|
| Indicação Original | PROSTAGLANDINAS |
| Nova Indicação Prevista | Hipotricose simples do couro cabeludo (hypotrichosis simplex of the scalp) |
| Pontuação de Previsão TxGNN | 0,9945 |
| Nível de Evidência | L5 |
| Situação no Mercado Brasileiro | Comercializado (registros ativos: 1 de 2) |
| Número de Registros | 2 (ativos: 1) |
| Decisão Recomendada | Hold |

---

## Por que Esta Previsão é Razoável?

Segundo a seção “Mechanism of Action” da bula aprovada pela FDA dos EUA (Prescribing Information) para Iloprost (tradução não oficial): “O iloprosta é um análogo sintético da prostaciclina PGI 2. O iloprosta é um vasodilatador e inibe a agregação plaquetária.” Texto original em inglês: "Iloprost is a synthetic analog of prostacyclin PGI 2. Iloprost is a vasodilator and inhibits platelet aggregation." ([DailyMed: Aurlumyn (iloprost) prescribing information, BTG International Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=34036fc0-6832-d066-e063-6394a90a18a4), versão de 2026-08-13; acessado em 2026-11-19). Segundo informações conhecidas, a iloprosta é um análogo da prostaciclina: ativa os receptores IP, eleva o AMPc, causa vasodilatação e inibe a agregação plaquetária e o remodelamento vascular. É esse o mecanismo que sustenta seu uso aprovado na hipertensão arterial pulmonar (HAP).

A relação com a nova indicação é frágil. A hipotricose simples é um distúrbio genético de perda de cabelo (por exemplo, variantes em CDSN, APCDD1 e RPL21). Um efeito vasodilatador na microcirculação do couro cabeludo é apenas especulativo. A pontuação alta do TxGNN é uma previsão computacional, sem respaldo clínico.

Em resumo, **não há vínculo mecanístico sustentado pelos dados** entre a prostaciclina e esta doença.

---

## Evidências de Ensaios Clínicos

Atualmente não há ensaios clínicos relacionados registrados.

---

## Evidências da Literatura

Atualmente não há literatura relacionada.

---

## Informações de Comercialização no Brasil

<!-- licenses:begin -->

| Registro | Produto | Empresa detentora | Situação |
|------|------|------|------|
| 170560076 | VENTAVIS | BAYER S.A. | Ativo |
| 100200122 | VENTAVIS | UNIAO QUIMICA INTERNACIONAL LTDA | Cancelado |

<!-- licenses:end -->

---

<!-- review:begin br-lf-20261225-iloprost-1 -->

## Resumo dos fatos dos registros no Brasil

Esta tabela é gerada pelo programa a partir dos dados abertos de medicamentos da ANVISA usados neste relatório. Os dados de Iloprost têm 2 registros: 1 vigentes e 1 cancelados. Os números da tabela contam apenas os registros vigentes, e o texto da coluna de itens é transcrito da ANVISA, sem tradução.

| Categoria | Item (como consta na ANVISA) | Registros vigentes |
|------|------|------|
| Classe terapêutica | PROSTAGLANDINAS | 1 |
| Categoria regulatória | Novo | 1 |
| Composição | Monofármaco | 1 |
| Empresa detentora | 18459628000115 - BAYER S.A. | 1 |

Fonte: dados abertos de medicamentos da ANVISA, conforme os dados usados neste relatório; contagem sobre os 1 registros vigentes. O programa recalcula esta tabela sempre que os dados de registro mudam. Consultado em 2026-12-25.

<!-- review:end br-lf-20261225-iloprost-1 -->

## Considerações de Segurança

- **Contraindicações (associações do grafo de conhecimento, não texto de bula)**: insuficiência hepática, doença pulmonar obstrutiva crônica (DPOC), DPOC grave de início precoce, distúrbios hipotensivos, edema pulmonar e doença brônquica.
- **Interações Medicamentosas**: foram identificadas 353 interações. Entre as de nível moderado estão: epinefrina, ácido acetilsalicílico, inibidores de SGLT2 (canagliflozina, dapagliflozina, empagliflozina, ertugliflozina), insulina humana inalada, manitol, efedrina, fenfluramina, dexfenfluramina, glicerina, papaverina e sibutramina. Também constam interações de nível desconhecido com calcitriol, pantoprazol, morfina, metformina e omeprazol.

Consulte a bula para as advertências e contraindicações oficiais, que não estavam disponíveis nos dados compilados.

---

## Outras Previsões do Modelo (Contexto)

Entre as demais indicações previstas, as que apresentam alguma evidência são subgrupos da HAP, condição em que a iloprosta já é estabelecida:

| Indicação prevista | Pontuação TxGNN | Nível de Evidência | Observação |
|------|------|------|------|
| Malformação arteriovenosa pulmonar | 0,9931 | L5 | Sem racional terapêutico; a vasodilatação poderia, em teoria, piorar o shunt ou a hipoxemia. |
| Hipotricose congênita com milia | 0,9933 | L5 | Sem evidências. |
| Alopecia areata difusa | 0,9910 | L5 | Vínculo especulativo. |

A HAP associada a cardiopatia congênita e a HAP associada a doença do tecido conjuntivo são, na prática, subgrupos de uma indicação já estabelecida, e não reposicionamentos genuinamente novos.

---

## Conclusão e Próximos Passos

**Decisão: Hold**

**Justificativa:**
- Para a indicação principal prevista (hipotricose simples do couro cabeludo), não há ensaios, literatura nem vínculo mecanístico plausível; a previsão é exclusivamente computacional (nível L5).

<!-- review:begin br-lic-20261106-iloprost-1 -->

> **Correção de verificação (2026-11-06)**: Texto original: “Para a indicação principal prevista (hipotricose simples do couro cabeludo), não há ensaios, literatura nem vínculo mecanístico plausível; a previsão é exclusivamente computacional (nível L5). / O único registro brasileiro da iloprosta (VENTAVIS) está cancelado, e os dados de bula (advertências e contraindicações) não estavam disponíveis, o que impede a triagem de segurança.” Removido: a afirmação de que os registros estariam cancelados, vencidos ou inválidos não correspondia aos dados de registro (dados abertos de medicamentos da ANVISA, em 2026-11-06). Os números atualizados de registros estão no resumo rápido e nas informações de comercialização. Fonte: [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv).

<!-- review:end br-lic-20261106-iloprost-1 -->

**Para prosseguir, é necessário:**
- Obter e analisar a bula na ANVISA (advertências e contraindicações).
- Complementar os dados de mecanismo de ação no DrugBank.
- Verificar a situação regulatória atual da iloprosta no Brasil.
- Considerar priorizar os subgrupos de HAP (cardiopatia congênita e doença do tecido conjuntivo) como questões de pesquisa, por terem maior suporte (L3).
- Para hipotricose simples, gerar evidência pré-clínica de mecanismo antes de qualquer avanço.

<!-- review:begin br-lic-20261106-iloprost-2 -->

> **Correção de verificação (2026-11-06)**: Texto original: “Verificar a situação regulatória atual da iloprosta no Brasil, já que o único registro está cancelado.” Removido: a afirmação de que os registros estariam cancelados, vencidos ou inválidos não correspondia aos dados de registro (dados abertos de medicamentos da ANVISA, em 2026-11-06). Os números atualizados de registros estão no resumo rápido e nas informações de comercialização. Fonte: [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv).

<!-- review:end br-lic-20261106-iloprost-2 -->

<!-- review:begin log -->

## Registro de verificação

Abaixo está o registro de verificação desta página: afirmações conferidas com os dados oficiais de registro (dados abertos de medicamentos da ANVISA). As correções se limitam a fatos básicos; as previsões do modelo, os níveis de evidência e as conclusões não foram reescritos. A frase que dizia não haver dados sobre o mecanismo de ação foi substituída por um trecho da bula oficial ou da base de dados citada (com tradução não oficial).

| Data da verificação | Item | Ação | Fonte |
|------|------|------|------|
| 2026-11-06 | Removido: “O único registro brasileiro da iloprosta (VENTAVIS) está cancelado, e os dados de bula (advertências e contraindicações) não estavam disponí” | Corrigido (revisado em 2026-11-24; versão anterior guardada no registro) | [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-11-06 | Removido: “já que o único registro está cancelado” | Corrigido (revisado em 2026-11-24; versão anterior guardada no registro) | [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-11-19 | Frase “não há dados sobre o mecanismo de ação” substituída por trecho da bula dos EUA | Frase sobre a falta de dados do mecanismo de ação substituída por um trecho com fonte | [DailyMed: Aurlumyn (iloprost) prescribing information, BTG International Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=34036fc0-6832-d066-e063-6394a90a18a4) |
| 2026-12-25 | Resumo dos fatos dos registros da ANVISA no Brasil (contagem sobre 1 registros vigentes) | Seção com fontes acrescentada | [ANVISA — dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |

<!-- review:end log -->

## Aviso de isenção de responsabilidade

Este conteúdo é apenas para fins de pesquisa e não constitui aconselhamento médico.
É necessária validação clínica antes de qualquer aplicação clínica.

---


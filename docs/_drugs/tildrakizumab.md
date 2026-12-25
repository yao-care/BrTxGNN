---
layout: default
title: Tildrakizumab
parent: Apenas Predição do Modelo (L5)
nav_order: 638
evidence_level: L5
indication_count: 4
last_modified_at: 2026-11-24
description: "Tildrakizumab: nova indicação prevista, Retinopatia diabética não proliferativa grave (severe nonproliferativ… (nível de evidência L5). Indicação original: Imunomodulador"
monitor_inn: "tildrakizumab"
predicted_indications: ["severe nonproliferative diabetic retinopathy", "diabetic retinopathy", "diabetic cataract", "drug-induced osteoporosis"]
---

# Tildrakizumab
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

## Tildrakizumabe: De imunomodulador a retinopatia diabética não proliferativa grave
{: .text-alpha }

## Resumo em Uma Frase

Tildrakizumabe (ILUMYA) é um anticorpo monoclonal que bloqueia a subunidade p19 da IL-23. No registro da ANVISA consta apenas como "imunomodulador".
O modelo TxGNN prevê que pode ser eficaz para **retinopatia diabética não proliferativa grave (severe nonproliferative diabetic retinopathy)**, mas atualmente há **0 ensaios clínicos** e **0 publicações** apoiando esta direção. Trata-se de uma previsão puramente computacional.

## Visão Geral Rápida

| Item | Conteúdo |
|------|------|
| Indicação Original | Imunomodulador |
| Nova Indicação Prevista | Retinopatia diabética não proliferativa grave (severe nonproliferative diabetic retinopathy) |
| Pontuação de Previsão TxGNN | 0,9963 |
| Nível de Evidência | L5 |
| Situação no Mercado Brasileiro | Comercializado (registros ativos: 1 de 1) |
| Número de Registros | 1 (ativos: 1) |
| Decisão Recomendada | Hold |

## Por que Esta Previsão é Razoável?

Segundo a seção “Mechanism of Action” da bula aprovada pela FDA dos EUA (Prescribing Information) para Tildrakizumab (tradução não oficial): “O tildraquizumabe é um anticorpo monoclonal IgG1/k humanizado que se liga seletivamente à subunidade p19 da IL-23 e inibe sua interação com o receptor da IL-23. A IL-23 é uma citocina de ocorrência natural envolvida nas respostas inflamatórias e imunológicas.” Texto original em inglês: "Tildrakizumab is a humanized IgG1/k monoclonal antibody that selectively binds to the p19 subunit of IL-23 and inhibits its interaction with the IL-23 receptor. IL-23 is a naturally occurring cytokine that is involved in inflammatory and immune responses." ([DailyMed: Ilumya (tildrakizumab-asmn) prescribing information, Sun Pharmaceutical Industries, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=c6a322bb-51b9-4f0e-8642-62a9682ffcde), versão de 2026-11-02; acessado em 2026-11-19). Segundo informações conhecidas, o tildrakizumabe é um anticorpo monoclonal anti-IL-23 p19, que inibe a via IL-23/IL-17, central em doenças inflamatórias imunomediadas.

A hipótese é que a inflamação crônica de baixo grau, incluindo a sinalização de citocinas na via IL-23/IL-17, contribua para o dano vascular da retina na retinopatia diabética. Assim, bloquear essa via poderia, em teoria, atenuar parte do processo.

Essa ligação, porém, é especulativa. Os principais motores da doença (hiperglicemia e permeabilidade vascular mediada por VEGF) não são alvos diretos da inibição da IL-23. A pontuação alta do modelo é apenas uma previsão e não substitui evidência real. As terapias anti-VEGF e a fotocoagulação a laser já estabelecidas representam uma barreira alta para qualquer novo candidato.

Outras indicações previstas, todas também em nível L5 e com recomendação Hold:

| Posição | Indicação prevista | Pontuação TxGNN | Observação |
|------|------|------|------|
| 2 | Retinopatia diabética | 0,9953 | Mesma lógica inflamatória; a pontuação provavelmente está correlacionada com o subtipo vizinho e não é evidência independente |
| 3 | Catarata diabética | 0,9921 | Sem via mecanística clara; a doença é movida pela via dos polióis e estresse oxidativo, e a cirurgia é eficaz |
| 4 | Osteoporose induzida por fármacos | 0,9920 | A IL-17 promove osteoclastogênese via RANKL; é a mais plausível biologicamente, mas ainda hipotética |

## Informações de Comercialização no Brasil

<!-- licenses:begin -->

| Registro | Produto | Empresa detentora | Situação |
|------|------|------|------|
| 146820112 | ILUMYA | SUN FARMACÊUTICA DO BRASIL LTDA | Ativo |

<!-- licenses:end -->

<!-- review:begin br-lf-20261225-tildrakizumab-1 -->

## Resumo dos fatos dos registros no Brasil

Esta tabela é gerada pelo programa a partir dos dados abertos de medicamentos da ANVISA usados neste relatório. Os dados de Tildrakizumab têm 1 registros: 1 vigentes e 0 cancelados. Os números da tabela contam apenas os registros vigentes, e o texto da coluna de itens é transcrito da ANVISA, sem tradução.

| Categoria | Item (como consta na ANVISA) | Registros vigentes |
|------|------|------|
| Classe terapêutica | IMUNOMODULADOR | 1 |
| Categoria regulatória | Biológico | 1 |
| Composição | Monofármaco | 1 |
| Empresa detentora | 05035244000123 - SUN FARMACÊUTICA DO BRASIL LTDA | 1 |

Fonte: dados abertos de medicamentos da ANVISA, conforme os dados usados neste relatório; contagem sobre os 1 registros vigentes. O programa recalcula esta tabela sempre que os dados de registro mudam. Consultado em 2026-12-25.

<!-- review:end br-lf-20261225-tildrakizumab-1 -->

## Considerações de Segurança

**Interações Medicamentosas** (78 interações identificadas; principais exemplos):
- **Gravidade maior**: adalimumabe, baricitinibe, certolizumabe pegol, cladribina. A combinação com outros imunossupressores/imunobiológicos pode aumentar o risco de imunossupressão e infecções.
- **Gravidade moderada**: roflumilaste, tacrolimo, azatioprina, ciclosporina, alefacepte, alemtuzumabe, anakinra, canaquinumabe, denosumabe e vacinas (toxoide tetânico, antraz, cólera viva).
- **Gravidade menor**: sais de zinco (sulfato, acetato, gluconato, cloreto).

## Conclusão e Próximos Passos

**Decisão: Hold**

**Justificativa:**
Não há ensaios clínicos nem literatura que sustentem qualquer das indicações previstas (nível L5), a hipótese mecanística é especulativa.

<!-- review:begin br-lic-20261106-tildrakizumab-2 -->

> **Correção de verificação (2026-11-06)**: Texto original: “Não há ensaios clínicos nem literatura que sustentem qualquer das indicações previstas (nível L5), a hipótese mecanística é especulativa e o único registro brasileiro está cancelado.” Removido: a afirmação de que os registros estariam cancelados, vencidos ou inválidos não correspondia aos dados de registro (dados abertos de medicamentos da ANVISA, em 2026-11-06). Os números atualizados de registros estão no resumo rápido e nas informações de comercialização. Fonte: [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv).

<!-- review:end br-lic-20261106-tildrakizumab-2 -->

**Para prosseguir, é necessário:**
- Obter e analisar a bula (advertências e contraindicações), pois não há dados de segurança de rótulo
- Complementar os dados do mecanismo de ação (consulta ao DrugBank)
- Realizar revisão sistemática da literatura e de registros de ensaios sobre IL-23/IL-17 em retinopatia diabética
- Gerar evidência pré-clínica (modelos de retinopatia diabética) antes de qualquer avaliação clínica
- Priorizar, se houver interesse, a hipótese de osteoporose induzida por fármacos, por ser a mais plausível biologicamente
- Esclarecer a situação regulatória e a compatibilidade de via de administração, especialmente para uso ocular

<!-- review:begin br-lic-20261031-tildrakizumab-1 -->

> **Correção de verificação (2026-10-31)**: Texto original: “Esclarecer a situação regulatória (registro cancelado) e a compatibilidade de via de administração, especialmente para uso ocular” Removido: a afirmação de que os registros estariam cancelados, vencidos ou inválidos não correspondia aos dados de registro (dados abertos de medicamentos da ANVISA, em 2026-10-31). Os números atualizados de registros estão no resumo rápido e nas informações de comercialização. Fonte: [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv).

<!-- review:end br-lic-20261031-tildrakizumab-1 -->

<!-- review:begin log -->

## Registro de verificação

Abaixo está o registro de verificação desta página: afirmações conferidas com os dados oficiais de registro (dados abertos de medicamentos da ANVISA). As correções se limitam a fatos básicos; as previsões do modelo, os níveis de evidência e as conclusões não foram reescritos. A frase que dizia não haver dados sobre o mecanismo de ação foi substituída por um trecho da bula oficial ou da base de dados citada (com tradução não oficial).

| Data da verificação | Item | Ação | Fonte |
|------|------|------|------|
| 2026-10-31 | Removido: “(registro cancelado)” | Corrigido (revisado em 2026-11-24; versão anterior guardada no registro) | [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-11-06 | Removido: “e o único registro brasileiro está cancelado” | Corrigido (revisado em 2026-11-24; versão anterior guardada no registro) | [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-11-19 | Frase “não há dados sobre o mecanismo de ação” substituída por trecho da bula dos EUA | Frase sobre a falta de dados do mecanismo de ação substituída por um trecho com fonte | [DailyMed: Ilumya (tildrakizumab-asmn) prescribing information, Sun Pharmaceutical Industries, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=c6a322bb-51b9-4f0e-8642-62a9682ffcde) |
| 2026-12-25 | Resumo dos fatos dos registros da ANVISA no Brasil (contagem sobre 1 registros vigentes) | Seção com fontes acrescentada | [ANVISA — dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |

<!-- review:end log -->

## Aviso de isenção de responsabilidade

Este conteúdo é apenas para fins de pesquisa e não constitui aconselhamento médico.
É necessária validação clínica antes de qualquer aplicação clínica.

---


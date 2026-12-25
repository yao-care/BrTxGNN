---
layout: default
title: Sodium Carbonate
parent: Apenas Predição do Modelo (L5)
nav_order: 589
evidence_level: L5
indication_count: 6
last_modified_at: 2026-11-25
monitor_inn: "Sodium carbonate"
predicted_indications: ["cauda equina syndrome", "anaphylaxis", "food-dependent exercise-induced anaphylaxis", "obsolete neurogenic bladder (disease)", "dry eye syndrome", "ventricular tachycardia"]
description: "Sodium Carbonate: nova indicação prevista, Síndrome da cauda equina (cauda equina syndrome) (nível de evidência L5). Indicação original: ANTIACIDO"
---

# Sodium Carbonate
{: .fs-9 }

Nível de evidência: **L5** | Indicações previstas: **6** 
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

## Sodium Carbonate: Síndrome da cauda equina (cauda equina syndrome)
{: .text-alpha }

## Resumo em Uma Frase

O carbonato de sódio é um agente antiácido/alcalinizante, usado no Brasil em produtos para azia e má digestão (como os sais de fruta).
O modelo TxGNN prevê que ele possa ser eficaz para **síndrome da cauda equina (cauda equina syndrome)**, mas não há **nenhum ensaio clínico** nem **nenhuma publicação** que apoie essa previsão. Trata-se de uma previsão puramente computacional, sem respaldo clínico.

---

## Visão Geral Rápida

| Item | Conteúdo |
|------|------|
| Indicação Original | ANTIACIDO; ANTIACIDOS E ANTIULCEROSOS SIMPLES |
| Nova Indicação Prevista | Síndrome da cauda equina (cauda equina syndrome) |
| Pontuação de Previsão TxGNN | 0.9980 |
| Nível de Evidência | L5 |
| Situação no Mercado Brasileiro | Comercializado (registros ativos: 10 de 11) |
| Número de Registros | 11 (ativos: 10) |
| Decisão Recomendada | Hold |

---

## Por que Esta Previsão é Razoável?

Atualmente, não há dados detalhados sobre o mecanismo de ação. Segundo informações conhecidas, o carbonato de sódio é um agente alcalino que neutraliza o ácido gástrico, e sua utilização como antiácido está registrada na ANVISA.

**Não há relação mecanística plausível** entre essa ação e a síndrome da cauda equina. Essa síndrome é uma emergência neurológica compressiva, cujo tratamento depende de descompressão cirúrgica. A pontuação alta vem do modelo TxGNN (deep learning) e pode refletir semelhanças que o modelo aprendeu entre doenças relacionadas, não evidência biológica, sem respaldo clínico ou na literatura.

### Outras previsões do modelo

As demais previsões de maior pontuação também carecem de sustentação. A tabela resume o panorama:

| Doença prevista | Pontuação TxGNN | Nível | Observação |
|------|------|------|------|
| Anafilaxia | 0,9972 | L5 | Um artigo sobre formulação sublingual de epinefrina; sem relação terapêutica com o carbonato de sódio |
| Anafilaxia induzida por exercício dependente de alimento | 0,9963 | L5 | Sem mecanismo nem evidências |
| Bexiga neurogênica (termo obsoleto) | 0,9962 | L5 | Termo obsoleto na ontologia |
| Síndrome do olho seco | 0,9958 | L4 | Evidência indireta (spray oral) |
| Taquicardia ventricular | 0,9918 | L5 | Sem evidências |

---

## Evidências de Ensaios Clínicos

Atualmente não há ensaios clínicos relacionados registrados.

---

## Evidências da Literatura

Para a indicação principal (síndrome da cauda equina), atualmente não há literatura relacionada.

Para fins de contexto, as publicações encontradas para outras previsões foram:

| PMID | Ano | Tipo | Periódico | Principais Achados |
|------|-----|------|------|---------|
| [27813150](https://pubmed.ncbi.nlm.nih.gov/27813150/) | 2017 | Estudo clínico exploratório | Gerodontology | Avaliou um spray de bicarbonato/carbonato de sódio com xilitol, associado a higiene oral profissional, em pacientes com síndrome de Sjögren primária (boca seca). Relevante apenas para sintomas orais, não para a doença autoimune nem para o olho seco |
| [34600046](https://pubmed.ncbi.nlm.nih.gov/34600046/) | 2021 | Estudo pré-clínico/de formulação | Eur J Pharm Sci | Estabilidade e permeabilidade da epinefrina sublingual para anafilaxia; o carbonato de sódio, se relevante, seria apenas excipiente (ajuste de pH) |

---

## Informações de Comercialização no Brasil

Há registros **válidos** e cancelados (números atualizados no resumo rápido); o produto está comercializado.

<!-- review:begin br-lic-20261117-sodium_carbonate-1 -->

> **Correção de verificação (2026-11-24)**: Texto original: “Os 10 registros estão **válidos** (10 de 10)” Corrigido conforme os dados abertos de medicamentos da ANVISA: o número ou a situação dos registros informado não correspondia aos dados; o texto não traz mais números fixos, e os números atualizados estão no resumo rápido e na tabela de registros desta página. Fonte: [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv).

<!-- review:end br-lic-20261117-sodium_carbonate-1 -->

<!-- licenses:begin -->

| Registro | Produto | Situação |
|------|------|------|
| 103920245 | STOMVYC | Ativo |
| 104730047 | ESTOMANOL | Ativo |
| 104810124 | DIGIAZIA | Ativo |
| 104971402 | FRUTAXX | Ativo |
| 143810164 | FRUSALT | Ativo |
| 143810302 | FRUMAGNA | Ativo |
| 154230185 | STOMALIV | Ativo |
| 178170039 | ESTOMAZIL | Ativo |
| 192900003 | SAL DE FRUTA ENO | Ativo |
| 192900011 | SONRISAL | Ativo |
| 144930071 | ESTOMANOL | Cancelado |

<!-- licenses:end -->

Entre os demais estão Sal de Fruta Eno e Sonrisal.

<!-- review:begin br-lic-20261106-sodium_carbonate-1 -->

> **Correção de verificação (2026-11-06)**: Texto original: “Foram listados os 5 primeiros dos 10 registros (todos cancelados). Entre os demais estão Sal de Fruta Eno e Sonrisal.” Removido: a afirmação de que os registros estariam cancelados, vencidos ou inválidos não correspondia aos dados de registro (dados abertos de medicamentos da ANVISA, em 2026-11-06). Os números atualizados de registros estão no resumo rápido e nas informações de comercialização. Fonte: [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv).

<!-- review:end br-lic-20261106-sodium_carbonate-1 -->

---

<!-- review:begin br-lf-20261225-sodium_carbonate-1 -->

## Resumo dos fatos dos registros no Brasil

Esta tabela é gerada pelo programa a partir dos dados abertos de medicamentos da ANVISA usados neste relatório. Os dados de Sodium Carbonate têm 11 registros: 10 vigente(s) e 1 cancelado(s). Os números da tabela contam apenas os registros vigentes, e o texto da coluna de itens é transcrito da ANVISA, sem tradução.

| Categoria | Item (como consta na ANVISA) | Registros vigentes |
|------|------|------|
| Classe terapêutica | ANTIACIDO | 9 |
| Classe terapêutica | ANTIACIDOS E ANTIULCEROSOS SIMPLES | 1 |

Fonte: dados abertos de medicamentos da ANVISA, conforme os dados usados neste relatório; contagem sobre 10 registros vigentes. O programa recalcula esta tabela sempre que os dados de registro mudam. Consultado em 2026-12-25.

<!-- review:end br-lf-20261225-sodium_carbonate-1 -->

## Considerações de Segurança

Consulte a bula para informações de segurança.

Não foram encontradas interações medicamentosas nos dados compilados para este relatório. Como observação, o carbonato de sódio é um álcali mais forte que o bicarbonato, com risco de irritação se usado por via sistêmica.

---

## Conclusão e Próximos Passos

**Decisão: Hold**

**Justificativa:**
- A previsão para síndrome da cauda equina não tem ensaios, literatura nem mecanismo plausível (nível L5), e a pontuação provavelmente reflete semelhanças que o modelo TxGNN (deep learning) aprendeu entre doenças relacionadas, não evidência biológica. O medicamento está comercializado no Brasil, com registros válidos na ANVISA (números atualizados no resumo rápido).

<!-- review:begin br-lic-20261117-sodium_carbonate-2 -->

> **Correção de verificação (2026-11-24)**: Texto original: “com 10 de 10 registros válidos” Corrigido conforme os dados abertos de medicamentos da ANVISA: o número ou a situação dos registros informado não correspondia aos dados; o texto não traz mais números fixos, e os números atualizados estão no resumo rápido e na tabela de registros desta página. Fonte: [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv).

<!-- review:end br-lic-20261117-sodium_carbonate-2 -->

**Para prosseguir, é necessário:**
- Obter e analisar a bula na ANVISA (advertências e contraindicações), pendência que impede a triagem de segurança
- Obter dados do mecanismo de ação no DrugBank
- Considerar a situação atual dos registros no Brasil (resumo rápido) em qualquer planejamento de desenvolvimento

<!-- review:begin br-lic-20261117-sodium_carbonate-3 -->

> **Correção de verificação (2026-11-24)**: Texto original: “Considerar a ausência de registros válidos no Brasil em qualquer planejamento de desenvolvimento” Corrigido conforme os dados abertos de medicamentos da ANVISA: o número ou a situação dos registros informado não correspondia aos dados; o texto não traz mais números fixos, e os números atualizados estão no resumo rápido e na tabela de registros desta página. Fonte: [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv).

<!-- review:end br-lic-20261117-sodium_carbonate-3 -->

<!-- review:begin log -->

## Registro de verificação

Abaixo está o registro de verificação desta página: afirmações conferidas com os dados oficiais de registro (dados abertos de medicamentos da ANVISA). As correções se limitam a fatos básicos; as previsões do modelo, os níveis de evidência e as conclusões não foram reescritos.

| Data da verificação | Item | Ação | Fonte |
|------|------|------|------|
| 2026-11-06 | Removido: “Foram listados os 5 primeiros dos 10 registros (todos cancelados)” | Corrigido (revisado em 2026-11-24; versão anterior guardada no registro) | [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-11-24 | “Os 10 registros estão **válidos** (10 de 10)” → “Há registros **válidos** e cancelados (números atualizados no resumo rápido)” | Corrigido (revisado em 2026-11-24; versão anterior guardada no registro) | [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-11-24 | “com 10 de 10 registros válidos” → “com registros válidos na ANVISA (números atualizados no resumo rápido)” | Corrigido (revisado em 2026-11-24; versão anterior guardada no registro) | [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-11-24 | “Considerar a ausência de registros válidos no Brasil em qualquer planejamento de desenvolvimento” → “Considerar a situação atual dos registros no Brasil (resumo rápido) em qualquer planejamento de…” | Corrigido (revisado em 2026-11-24; versão anterior guardada no registro) | [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-12-25 | Resumo dos fatos dos registros da ANVISA no Brasil (contagem sobre 10 registros vigentes) | Seção com fontes acrescentada | [ANVISA — dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |

<!-- review:end log -->

## Aviso de isenção de responsabilidade

Este conteúdo é apenas para fins de pesquisa e não constitui aconselhamento médico.
É necessária validação clínica antes de qualquer aplicação clínica.

---


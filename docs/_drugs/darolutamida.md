---
layout: default
title: Darolutamida
parent: Apenas Predição do Modelo (L5)
nav_order: 284
evidence_level: L5
indication_count: 3
drugbank_id: DB12941
monitor_inn: "Darolutamide"
predicted_indications: ["homozygous familial hypercholesterolemia", "multiple endocrine neoplasia", "HIV infectious disease"]
last_modified_at: 2026-12-22
description: "Darolutamida: nova indicação prevista, hipercolesterolemia familiar homozigótica (homozygous familial hypercholesterolemia) (nível de evidência L5). No Brasil, registros na ANVISA: 1 (ativos: 1)"
---

# Darolutamida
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

## Darolutamida: hipercolesterolemia familiar homozigótica (homozygous familial hypercholesterolemia)
{: .text-alpha }

## Resumo em Uma Frase

Darolutamida é um antagonista não esteroidal do receptor de androgênio, comercializado no Brasil sob o nome NUBEQA.
O modelo TxGNN prevê que pode ser eficaz para **hipercolesterolemia familiar homozigótica (homozygous familial hypercholesterolemia)**, mas atualmente há **0 ensaios clínicos** e **0 publicações** apoiando esta direção. Trata-se apenas de uma previsão computacional.

## Visão Geral Rápida

| Item | Conteúdo |
|------|------|
| Indicação Original | Não consta nos dados locais |
| Nova Indicação Prevista | hipercolesterolemia familiar homozigótica (homozygous familial hypercholesterolemia) |
| Pontuação de Previsão TxGNN | 0.9911 |
| Nível de Evidência | L5 |
| Situação no Mercado Brasileiro | Comercializado (registros ativos: 1 de 1) |
| Número de Registros | 1 (ativos: 1) |
| Decisão Recomendada | Hold |

## Por que Esta Previsão é Razoável?

Segundo a seção “Mechanism of Action” da bula aprovada pela FDA dos EUA (Prescribing Information) para Darolutamida (tradução não oficial): “A darolutamida é um inibidor do receptor de andrógeno (AR). A darolutamida inibe competitivamente a ligação de andrógenos, a translocação nuclear do AR e a transcrição mediada pelo AR. Um metabólito principal, a cetodarolutamida, exibiu atividade in vitro semelhante à da darolutamida.” Texto original em inglês: "Darolutamide is an androgen receptor (AR) inhibitor. Darolutamide competitively inhibits androgen binding, AR nuclear translocation, and AR-mediated transcription. A major metabolite, ketodarolutamide, exhibited similar in vitro activity to darolutamide." ([DailyMed: Nubeqa (darolutamide) prescribing information, Bayer HealthCare Pharmaceuticals Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=1a7cb212-56e4-4b9d-a73d-bfee7fe4735e), versão de 2026-09-28; acessado em 2026-12-21). Segundo informações conhecidas, a darolutamida bloqueia o receptor de androgênio, e esse mecanismo é bem estabelecido na oncologia da próstata.

A hipercolesterolemia familiar homozigótica, por sua vez, decorre de defeitos na via do receptor de LDL (genes como LDLR, APOB, PCSK9 e LDLRAP1). Não foi identificado um vínculo mecanístico crível entre o bloqueio do receptor de androgênio e a redução do colesterol LDL.

A pontuação alta do TxGNN (0,9911) é apenas uma previsão do modelo e não é sustentada por nenhum ensaio clínico ou publicação. Por isso, a previsão deve ser tratada com grande cautela.

## Evidências de Ensaios Clínicos

Atualmente não há ensaios clínicos relacionados registrados.

## Evidências da Literatura

Atualmente não há literatura relacionada.

## Informações de Comercialização no Brasil

<!-- licenses:begin -->

| Registro | Produto | Empresa detentora | Situação |
|------|------|------|------|
| 170560120 | NUBEQA | BAYER S.A. | Ativo |

<!-- licenses:end -->

## Citotoxicidade

| Item | Conteúdo |
|------|------|
| Classificação de Citotoxicidade | Terapia alvo (antagonista hormonal do receptor de androgênio) |
| Risco de Mielossupressão | Consulte as advertências e precauções na bula |
| Classificação de Emetogenicidade | Consulte as advertências e precauções na bula |
| Itens de Monitoramento | Consulte as advertências e precauções na bula |
| Proteção no Manuseio | Consulte as advertências e precauções na bula |

<!-- review:begin br-lf-20261225-darolutamida-1 -->

## Resumo dos fatos dos registros no Brasil

Esta tabela é gerada pelo programa a partir dos dados abertos de medicamentos da ANVISA usados neste relatório. Os dados de Darolutamida têm 1 registros: 1 vigentes e 0 cancelados. Os números da tabela contam apenas os registros vigentes, e o texto da coluna de itens é transcrito da ANVISA, sem tradução.

| Categoria | Item (como consta na ANVISA) | Registros vigentes |
|------|------|------|
| Classe terapêutica | ANTIANDRÓGENOS | 1 |
| Categoria regulatória | Novo | 1 |
| Composição | Monofármaco | 1 |
| Empresa detentora | 18459628000115 - BAYER S.A. | 1 |

Fonte: dados abertos de medicamentos da ANVISA, conforme os dados usados neste relatório; contagem sobre os 1 registros vigentes. O programa recalcula esta tabela sempre que os dados de registro mudam. Consultado em 2026-12-25.

<!-- review:end br-lf-20261225-darolutamida-1 -->

## Considerações de Segurança

Consulte a bula para informações de segurança.

## Conclusão e Próximos Passos

**Decisão: Hold**

**Justificativa:**
Não há ensaios clínicos nem publicações para esta indicação, e não foi identificado vínculo mecanístico plausível entre o bloqueio do receptor de androgênio e a hipercolesterolemia familiar homozigótica. A previsão permanece no nível L5.

**Para prosseguir, é necessário:**
- Obter e analisar a bula da ANVISA (advertências e contraindicações), atualmente ausente nos dados compilados
- Obter dados de mecanismo de ação (por exemplo, via DrugBank)
- Gerar evidências pré-clínicas que sustentem uma relação entre o receptor de androgênio e o metabolismo do LDL
- Verificar a compatibilidade de vias de administração e a similaridade com a indicação original

<!-- review:begin log -->

## Registro de verificação

Abaixo está o registro de verificação desta página: afirmações conferidas com os dados oficiais de registro (dados abertos de medicamentos da ANVISA). As correções se limitam a fatos básicos; as previsões do modelo, os níveis de evidência e as conclusões não foram reescritos. A frase que dizia não haver dados sobre o mecanismo de ação foi substituída por um trecho da bula oficial ou da base de dados citada (com tradução não oficial).

| Data da verificação | Item | Ação | Fonte |
|------|------|------|------|
| 2026-12-21 | Frase “não há dados sobre o mecanismo de ação” substituída por trecho da bula dos EUA | Frase sobre a falta de dados do mecanismo de ação substituída por um trecho com fonte | [DailyMed: Nubeqa (darolutamide) prescribing information, Bayer HealthCare Pharmaceuticals Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=1a7cb212-56e4-4b9d-a73d-bfee7fe4735e) |
| 2026-12-25 | Resumo dos fatos dos registros da ANVISA no Brasil (contagem sobre 1 registros vigentes) | Seção com fontes acrescentada | [ANVISA — dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |

<!-- review:end log -->

## Aviso de isenção de responsabilidade

Este conteúdo é apenas para fins de pesquisa e não constitui aconselhamento médico.
É necessária validação clínica antes de qualquer aplicação clínica.

---


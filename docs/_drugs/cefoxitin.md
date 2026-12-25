---
layout: default
title: Cefoxitin
parent: Apenas Predição do Modelo (L5)
nav_order: 209
evidence_level: L5
indication_count: 8
last_modified_at: 2026-11-24
description: "Cefoxitin: nova indicação prevista, Otite média infecciosa (infectious otitis media) (nível de evidência L5). Indicação original: Cefalosporinas"
monitor_inn: "cefoxitin"
predicted_indications: ["infectious otitis media", "chronic otitis media", "suppurative otitis media", "middle ear disease", "Ureaplasma urethritis", "toxocariasis", "otosalpingitis", "non-suppurative otitis media"]
---

# Cefoxitin
{: .fs-9 }

Nível de evidência: **L5** | Indicações previstas: **8** 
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

## Cefoxitina: Das cefalosporinas à otite média infecciosa
{: .text-alpha }

## Resumo em Uma Frase

Cefoxitina é um antibiótico da classe das cefamicinas (cefalosporinas), registrado na ANVISA sob a categoria "CEFALOSPORINAS".
O modelo TxGNN prevê que pode ser eficaz para **otite média infecciosa (infectious otitis media)**, mas, até o momento, **não há ensaios clínicos** e apenas **1 publicação** (uma revisão sobre MRSA, que não sustenta a eficácia) está associada a esta previsão.

## Visão Geral Rápida

| Item | Conteúdo |
|------|------|
| Indicação Original | Cefalosporinas (texto de indicação registrado na ANVISA) |
| Nova Indicação Prevista | Otite média infecciosa (infectious otitis media) |
| Pontuação de Previsão TxGNN | 0,9930 |
| Nível de Evidência | L5 |
| Situação no Mercado Brasileiro | Comercializado (registros ativos: 3 de 17) |
| Número de Registros | 17 (ativos: 3) |
| Decisão Recomendada | Hold |

## Por que Esta Previsão é Razoável?

Segundo as seções “Mechanism of Action” e “Microbiology” da bula aprovada pela FDA dos EUA (Prescribing Information) para Cefoxitin (tradução não oficial): “A cefoxitina é um fármaco antibacteriano. […] A cefoxitina é um agente bactericida que atua por inibição da síntese da parede celular bacteriana. A cefoxitina tem atividade na presença de algumas betalactamases, tanto penicilinases quanto cefalosporinases, de bactérias Gram-negativas e Gram-positivas.” Texto original em inglês: "Cefoxitin is an antibacterial drug. […] Cefoxitin is a bactericidal agent that acts by inhibition of bacterial cell wall synthesis. Cefoxitin has activity in the presence of some beta-lactamases, both penicillinases and cephalosporinases, of Gram-negative and Gram-positive bacteria." ([DailyMed: Cefoxitin And Dextrose (cefoxitin sodium) prescribing information, B. Braun Medical Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=6c7e9485-1ede-411c-8c46-911439332864), versão de 2019-07-29; acessado em 2026-11-19). Segundo informações conhecidas, a cefoxitina é uma cefamicina beta-lactâmica que inibe a síntese da parede celular bacteriana, com atividade contra bactérias Gram-negativas e anaeróbias, incluindo o grupo *Bacteroides fragilis*.

A relação com a nova indicação é plausível no plano conceitual: a otite média é frequentemente de origem bacteriana, e um antibiótico de amplo espectro poderia, em tese, ser aplicável.

Há, porém, uma ressalva importante. A única publicação associada é uma revisão sobre MRSA (*Staphylococcus aureus* resistente à meticilina). O MRSA é intrinsecamente resistente à cefoxitina (a própria cefoxitina é usada como marcador para detectar MRSA), portanto este artigo não sustenta eficácia. A pontuação alta do modelo é uma previsão sem respaldo clínico.

## Evidências de Ensaios Clínicos

Atualmente não há ensaios clínicos relacionados registrados para a otite média infecciosa.

<!-- review:begin br-lic-20261106-cefoxitin-1 -->

> **Correção de verificação (2026-11-06)**: Texto original: “O medicamento é comercializado no Brasil, com 4 registros válidos de 4.” Removido: o número ou a situação dos registros informado não correspondia aos dados de registro (dados abertos de medicamentos da ANVISA, em 2026-11-06). Os números atualizados de registros estão no resumo rápido e nas informações de comercialização. Fonte: [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv).

<!-- review:end br-lic-20261106-cefoxitin-1 -->

## Evidências da Literatura

| PMID | Ano | Tipo | Periódico | Principais Achados |
|------|-----|------|------|---------|
| [33061472](https://pubmed.ncbi.nlm.nih.gov/33061472/) | 2020 | Revisão | Infection and Drug Resistance | Revisão sobre epidemiologia, virulência e resistência do MRSA, que cita a otite média entre as infecções que causa; não avalia a cefoxitina como tratamento |

## Informações de Comercialização no Brasil

<!-- licenses:begin -->

| Registro | Produto | Empresa detentora | Situação |
|------|------|------|------|
| 116370123 | CEFOXITINA SÓDICA | BLAU FARMACÊUTICA S.A. | Ativo |
| 116370188 | CEFTON | BLAU FARMACÊUTICA S.A. | Ativo |
| 155620007 | KEFOX | ANTIBIÓTICOS DO BRASIL LTDA | Ativo |
| 100290020 | MEFOXIN | ORGANON FARMACÊUTICA LTDA. | Cancelado |
| 100410203 | CEFOXITINA SÓDICA | FRESENIUS KABI BRASIL LTDA | Cancelado |
| 100430707 | CEFOXITINA SODICA | EUROFARMA LABORATORIOS S.A. | Cancelado |
| 102700085 | CEFTON | ARISTON INDS QUIMS FTCAS LTDA | Cancelado |
| 104080076 | CEFOXIN | ROYTON QUÍMICA FARMACÊUTICA LTDA | Cancelado |
| 104650132 | NEO CEFOX | LABORATÓRIO NEO QUÍMICA COMÉRCIO E INDÚSTRIA LTDA | Cancelado |
| 106460126 | GAMACEF | LABORATORIO QUIMICO FARMACEUTICO BERGAMO LTDA | Cancelado |
| 110110049 | CEFOXITINA SÓDICA | NEWCOM FARMACEUTICA LTDA. | Cancelado |
| 110390140 | CEFOXITINA SODICA | FUNDAÇÃO PARA O REMÉDIO POPULAR - FURP | Cancelado |
| 114020025 | CEFOX | NOVAFARMA INDÚSTRIA FARMACÊUTICA LTDA | Cancelado |
| 114020036 | CEFOXITINA SÓDICA | NOVAFARMA INDÚSTRIA FARMACÊUTICA LTDA | Cancelado |
| 116370087 | CEFTON | BLAU FARMACÊUTICA S.A. | Cancelado |
| 189000023 | CEFTON | ARISTON INDÚSTRIAS QUÍMICAS E FARMACÊUTICAS LTDA | Cancelado |
| 189000048 | CEFOXITINA SÓDICA | ARISTON INDÚSTRIAS QUÍMICAS E FARMACÊUTICAS LTDA | Cancelado |

<!-- licenses:end -->

<!-- review:begin br-lf-20261225-cefoxitin-1 -->

## Resumo dos fatos dos registros no Brasil

Esta tabela é gerada pelo programa a partir dos dados abertos de medicamentos da ANVISA usados neste relatório. Os dados de Cefoxitin têm 17 registros: 3 vigente(s) e 14 cancelado(s). Os números da tabela contam apenas os registros vigentes, e o texto da coluna de itens é transcrito da ANVISA, sem tradução.

| Categoria | Item (como consta na ANVISA) | Registros vigentes |
|------|------|------|
| Classe terapêutica | CEFALOSPORINAS | 3 |
| Categoria regulatória | Similar | 2 |
| Categoria regulatória | Genérico | 1 |
| Composição | Monofármaco | 3 |
| Empresa detentora | 58430828000160 - BLAU FARMACÊUTICA S.A. | 2 |
| Empresa detentora | 05439635000103 - ANTIBIÓTICOS DO BRASIL LTDA | 1 |

Fonte: dados abertos de medicamentos da ANVISA, conforme os dados usados neste relatório; contagem sobre 3 registros vigentes. O programa recalcula esta tabela sempre que os dados de registro mudam. Consultado em 2026-12-25.

<!-- review:end br-lf-20261225-cefoxitin-1 -->

## Considerações de Segurança

- **Contraindicações (previstas no grafo de conhecimento, não extraídas da bula)**: doença renal, piureter, colite por *Clostridium difficile*, enterocolite necrosante perinatal e colite.
- **Interações Medicamentosas**: foram identificadas 35 interações. As de nível moderado incluem:
  - aminoglicosídeos (canamicina, neomicina, estreptomicina);
  - picossulfato de sódio;
  - dicumarol (anticoagulante).

  Há também uma interação de nível leve (heparina) e várias de nível não classificado (por exemplo, vancomicina, metronidazol, omeprazol, dexametasona e morfina).

Consulte a bula para as advertências e contraindicações oficiais, que não estavam disponíveis nos dados compilados.

## Conclusão e Próximos Passos

**Decisão: Hold**

**Justificativa:**
- A previsão para otite média infecciosa tem pontuação alta, mas é apenas teórica (L5): não há ensaios clínicos, a única publicação não sustenta a eficácia e o MRSA é resistente à cefoxitina.

<!-- review:begin br-lic-20261106-cefoxitin-2 -->

> **Correção de verificação (2026-11-06)**: Texto original: “A previsão para otite média infecciosa tem pontuação alta, mas é apenas teórica (L5): não há ensaios clínicos, a única publicação não sustenta a eficácia e o MRSA é resistente à cefoxitina. No Brasil, o medicamento é comercializado, com 4 registros válidos de 4.” Removido: o número ou a situação dos registros informado não correspondia aos dados de registro (dados abertos de medicamentos da ANVISA, em 2026-11-06). Os números atualizados de registros estão no resumo rápido e nas informações de comercialização. Fonte: [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv).

<!-- review:end br-lic-20261106-cefoxitin-2 -->

**Para prosseguir, é necessário:**
- Estudos clínicos ou dados de suscetibilidade dos patógenos típicos da otite média (por exemplo, *S. pneumoniae*, *H. influenzae*, *M. catarrhalis*) à cefoxitina.
- Dados do mecanismo de ação a partir do DrugBank.
- Bula da ANVISA com advertências e contraindicações, para a triagem de segurança.
- Avaliação da viabilidade regulatória e comercial.

<!-- review:begin br-lic-20261106-cefoxitin-3 -->

> **Correção de verificação (2026-11-06)**: Texto original: “Avaliação da viabilidade regulatória e comercial, dado que não há registro vigente no Brasil.” Removido: a afirmação de que os registros estariam cancelados, vencidos ou inválidos não correspondia aos dados de registro (dados abertos de medicamentos da ANVISA, em 2026-11-06). Os números atualizados de registros estão no resumo rápido e nas informações de comercialização. Fonte: [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv).

<!-- review:end br-lic-20261106-cefoxitin-3 -->

**Observações sobre outras indicações previstas** (como contexto, sem alterar a decisão acima):
- **Uretrite gonocócica**: nível L2, com diversos estudos clínicos históricos (1979-1983) mostrando cura com dose única. Trata-se de um uso já conhecido, hoje preterido em favor da ceftriaxona.
- **Uretrite por Ureaplasma e toxocaríase**: sem respaldo mecanístico, pois o *Ureaplasma* não possui parede celular e a toxocaríase é uma parasitose; provavelmente artefatos do modelo.

<!-- review:begin log -->

## Registro de verificação

Abaixo está o registro de verificação desta página: afirmações conferidas com os dados oficiais de registro (dados abertos de medicamentos da ANVISA). As correções se limitam a fatos básicos; as previsões do modelo, os níveis de evidência e as conclusões não foram reescritos. A frase que dizia não haver dados sobre o mecanismo de ação foi substituída por um trecho da bula oficial ou da base de dados citada (com tradução não oficial).

| Data da verificação | Item | Ação | Fonte |
|------|------|------|------|
| 2026-11-06 | Removido: “O medicamento é comercializado no Brasil, com 4 registros válidos de 4” | Corrigido (revisado em 2026-11-24; versão anterior guardada no registro) | [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-11-06 | Removido: “No Brasil, o medicamento é comercializado, com 4 registros válidos de 4” | Corrigido (revisado em 2026-11-24; versão anterior guardada no registro) | [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-11-06 | Removido: “dado que não há registro vigente no Brasil” | Corrigido (revisado em 2026-11-24; versão anterior guardada no registro) | [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-11-19 | Frase “não há dados sobre o mecanismo de ação” substituída por trecho da bula dos EUA | Frase sobre a falta de dados do mecanismo de ação substituída por um trecho com fonte | [DailyMed: Cefoxitin And Dextrose (cefoxitin sodium) prescribing information, B. Braun Medical Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=6c7e9485-1ede-411c-8c46-911439332864) |
| 2026-12-25 | Resumo dos fatos dos registros da ANVISA no Brasil (contagem sobre 3 registros vigentes) | Seção com fontes acrescentada | [ANVISA — dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |

<!-- review:end log -->

## Aviso de isenção de responsabilidade

Este conteúdo é apenas para fins de pesquisa e não constitui aconselhamento médico.
É necessária validação clínica antes de qualquer aplicação clínica.

---


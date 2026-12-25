---
layout: default
title: Mupirocin
parent: Apenas Predição do Modelo (L5)
nav_order: 466
evidence_level: L5
indication_count: 2
last_modified_at: 2026-11-24
description: "Mupirocin: nova indicação prevista, Empiema Pleural (pleural empyema) (nível de evidência L5). Indicação original: Antiinfecciosos tópicos"
monitor_inn: "mupirocin"
predicted_indications: ["pleural empyema (disease)", "punctate epithelial keratoconjunctivitis"]
---

# Mupirocin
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

## Mupirocina: De antiinfeccioso tópico a empiema pleural
{: .text-alpha }

## Resumo em Uma Frase

Mupirocina é um antibiótico de uso tópico, registrado na ANVISA na categoria de antiinfecciosos tópicos.
O modelo TxGNN prevê que pode ser eficaz para **Empiema Pleural (pleural empyema)**,
mas atualmente há **0 ensaios clínicos** e **0 publicações** apoiando esta direção. Trata-se de uma previsão puramente computacional.

---

## Visão Geral Rápida

| Item | Conteúdo |
|------|------|
| Indicação Original | Antiinfecciosos tópicos |
| Nova Indicação Prevista | Empiema Pleural (pleural empyema) |
| Pontuação de Previsão TxGNN | 0,9949 |
| Nível de Evidência | L5 |
| Situação no Mercado Brasileiro | Comercializado (registros ativos: 8 de 20) |
| Número de Registros | 20 (ativos: 8) |
| Decisão Recomendada | Hold |

---

## Por que Esta Previsão é Razoável?

Segundo as seções “Mechanism of Action” e “Microbiology” da bula aprovada pela FDA dos EUA (Prescribing Information) para Mupirocin (tradução não oficial): “A mupirocina é um antibacteriano inibidor da RNA sintetase. […] A mupirocina inibe a síntese proteica bacteriana ligando-se de forma reversível e específica à isoleucil-RNA transportador (tRNA) sintetase bacteriana. A mupirocina é bactericida nas concentrações atingidas pela administração tópica.” Texto original em inglês: "Mupirocin is an RNA synthetase inhibitor antibacterial. […] Mupirocin inhibits bacterial protein synthesis by reversibly and specifically binding to bacterial isoleucyl-transfer RNA (tRNA) synthetase. Mupirocin is bactericidal at concentrations achieved by topical administration." ([DailyMed: Pirnuo (mupirocin) prescribing information, Glenmark Pharmaceuticals Inc., USA](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=89c43f7b-1a88-45bf-a356-07518d4e7870), versão de 2020-03-20; acessado em 2026-11-19). Segundo informações conhecidas, a mupirocina é um antibacteriano tópico que inibe a isoleucil-tRNA sintetase bacteriana, com atividade principalmente contra bactérias Gram-positivas, como *Staphylococcus aureus* (incluindo MRSA) e estreptococos.

Esses microrganismos são causas comuns de empiema pleural, o que cria uma ligação plausível, porém apenas teórica, entre a indicação original (infecções cutâneas tópicas) e a nova indicação.

Há, contudo, limitações importantes. A mupirocina é formulada apenas para uso tópico; não existe formulação sistêmica ou intrapleural estabelecida, nem dados de penetração pleural, segurança ou posologia. O empiema é tratado com drenagem e antibióticos sistêmicos, de modo que um agente tópico não se encaixa na via de administração necessária. A pontuação alta do TxGNN é uma previsão computacional, sem respaldo de estudos nos dados compilados.

**Segunda previsão do modelo:** ceratoconjuntivite epitelial punctata (pontuação de 0,9910). A atividade antiestafilocócica da mupirocina poderia ser relevante apenas no subconjunto bacteriano; muitos casos são virais ou não infecciosos. A pomada não é aprovada para uso oftálmico, a tolerabilidade na superfície ocular não está estabelecida e já existem antibióticos oftálmicos aprovados. Também não há ensaios ou literatura, e a decisão é Hold.

---

<!-- review:begin br-lt-20261225-mupirocin-1 -->

## Ensaios clínicos registrados no Brasil

Esta tabela lista os ensaios clínicos intervencionais registrados no ClinicalTrials.gov que indicam Mupirocin como intervenção estudada e que têm pelo menos um centro de pesquisa no Brasil. Ela não é a mesma coisa que a seção “Evidências de Ensaios Clínicos” desta página: aquela seção trata dos ensaios das indicações previstas pelo modelo, sem filtro de país, enquanto esta tabela responde se o medicamento tem ensaios registrados no Brasil. Os títulos dos ensaios e os nomes dos centros são transcritos do registro e não foram traduzidos. O registro de um ensaio não é evidência de que o medicamento funcione para aquela indicação e não altera o nível de evidência nem a recomendação desta página.

| Número de registro | Título do ensaio | Fase | Situação | Participantes | Centro de pesquisa no Brasil | Período |
|------|------|------|------|------|------|------|
| [NCT04047914](https://clinicaltrials.gov/study/NCT04047914) | Antimicrobial Photodynamic Therapy in the Nasal Decolonization of Maintenance Hemodialysis Patients | N/A | Completed | 34 | University of Nove de Julho (UNINOVE) | 2019-11-01 – 2021-07-12 |

Fonte: ClinicalTrials.gov (filtro AREA[LocationCountry]Brazil AND AREA[StudyType]INTERVENTIONAL); 1 registro encontrado, 1 exibido, em ordem de fase e número de participantes. Consultado em 2026-12-25.

<!-- review:end br-lt-20261225-mupirocin-1 -->

## Informações de Comercialização no Brasil

Há registros válidos e cancelados (números atualizados no resumo rápido); o medicamento é comercializado atualmente no Brasil.

<!-- review:begin br-lic-20261124b-mupirocin-1 -->

> **Correção de verificação (2026-11-24)**: Texto original: “Os 8 registros estão válidos (8 de 8)” Corrigido conforme os dados abertos de medicamentos da ANVISA: o número ou a situação dos registros informado não correspondia aos dados; o texto não traz mais números fixos, e os números atualizados estão no resumo rápido e na tabela de registros desta página. Fonte: [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv).

<!-- review:end br-lic-20261124b-mupirocin-1 -->

<!-- licenses:begin -->

| Registro | Produto | Empresa detentora | Situação |
|------|------|------|------|
| 100630269 | MUPIROCINA | INSTITUTO BIOCHIMICO INDÚSTRIA FARMACÊUTICA LTDA | Ativo |
| 101070078 | BACTROBAN | GLAXOSMITHKLINE BRASIL LTDA | Ativo |
| 102980268 | MUPIROCINA | CRISTÁLIA PRODUTOS QUÍMICOS FARMACÊUTICOS LTDA. | Ativo |
| 102980619 | MUPIFOL | CRISTÁLIA PRODUTOS QUÍMICOS FARMACÊUTICOS LTDA. | Ativo |
| 107150145 | DERMOBAN | CAZI QUIMICA FARMACEUTICA INDUSTRIA E COMERCIO LTD | Ativo |
| 109170132 | BACROCIN | MEDQUIMICA INDUSTRIA FARMACEUTICA LTDA. | Ativo |
| 125680157 | MUPIROCINA | PRATI DONADUZZI & CIA LTDA | Ativo |
| 155840342 | BACTRONEO | BRAINFARMA INDÚSTRIA QUÍMICA E FARMACÊUTICA S.A | Ativo |
| 101810514 | MUPIROCINA | MEDLEY INDÚSTRIA FARMACÊUTICA LTDA | Cancelado |
| 102350977 | DERMOPIROX | EMS S/A | Cancelado |
| 102350979 | MUPIROCINA | EMS S/A | Cancelado |
| 102980429 | MUPIFOL | CRISTÁLIA PRODUTOS QUÍMICOS FARMACÊUTICOS LTDA. | Cancelado |
| 104650257 | BACTRONEO | LABORATÓRIO NEO QUÍMICA COMÉRCIO E INDÚSTRIA LTDA | Cancelado |
| 105750057 | BACROCIN | VALEANT FARMACÊUTICA DO BRASIL LTDA | Cancelado |
| 105770181 | BACTOCIN | LABORATIL FARMACEUTICA LTDA | Cancelado |
| 109740138 | MUPIR | BIOLAB SANUS FARMACÊUTICA LTDA | Cancelado |
| 110130228 | SUPIROCIN | GLENMARK FARMACÊUTICA LTDA | Cancelado |
| 119610021 | BACROCIN | BL INDÚSTRIA OTICA LTDA | Cancelado |
| 124510009 | PIROCITOM | TOMMUS QUÍMICA FARMACÊUTICA LTDA | Cancelado |
| 172870389 | BACTRONEO | HYPERA S.A. | Cancelado |

<!-- licenses:end -->

---

<!-- review:begin br-lf-20261225-mupirocin-1 -->

## Resumo dos fatos dos registros no Brasil

Esta tabela é gerada pelo programa a partir dos dados abertos de medicamentos da ANVISA usados neste relatório. Os dados de Mupirocin têm 20 registros: 8 vigente(s) e 12 cancelado(s). Os números da tabela contam apenas os registros vigentes, e o texto da coluna de itens é transcrito da ANVISA, sem tradução.

| Categoria | Item (como consta na ANVISA) | Registros vigentes |
|------|------|------|
| Classe terapêutica | ANTINFECCIOSOS TOPICOS | 7 |
| Classe terapêutica | ANTINFECCIOSOS | 1 |
| Categoria regulatória | Similar | 4 |
| Categoria regulatória | Genérico | 3 |
| Categoria regulatória | Novo | 1 |
| Composição | Monofármaco | 8 |
| Empresa detentora | 44734671000151 - CRISTÁLIA PRODUTOS QUÍMICOS FARMACÊUTICOS LTDA. | 2 |
| Empresa detentora | 33258401000103 - INSTITUTO BIOCHIMICO INDÚSTRIA FARMACÊUTICA LTDA | 1 |
| Empresa detentora | 33247743000110 - GLAXOSMITHKLINE BRASIL LTDA | 1 |
| Empresa detentora | 44010437000181 - CAZI QUIMICA FARMACEUTICA INDUSTRIA E COMERCIO LTDA | 1 |
| Empresa detentora | 17875154000120 - MEDQUIMICA INDUSTRIA FARMACEUTICA LTDA. | 1 |
| Empresa detentora | mais 2 itens | 2 |

Fonte: dados abertos de medicamentos da ANVISA, conforme os dados usados neste relatório; contagem sobre 8 registros vigentes. O programa recalcula esta tabela sempre que os dados de registro mudam. Consultado em 2026-12-25.

<!-- review:end br-lf-20261225-mupirocin-1 -->

## Considerações de Segurança

- **Contraindicações (grafo de conhecimento)**: o grafo de conhecimento do TxGNN (PrimeKG) registra uma relação de contraindicação com **dermatite**. Isso não provém do texto da bula e deve ser verificado.
- **Interações Medicamentosas**: foram identificadas 118 possíveis interações, todas com nível de gravidade não classificado. Entre as listadas estão calcitriol, clotrimazol, morfina, metformina, pantoprazol, omeprazol, sucralfato, vancomicina, lactulose, triancinolona, prednisona e sinvastatina. A relevância clínica precisa ser avaliada.

Consulte a bula para as demais informações de segurança (advertências e contraindicações).

---

## Conclusão e Próximos Passos

**Decisão: Hold**

**Justificativa:**
- A previsão se apoia apenas na pontuação do modelo (L5), sem ensaios clínicos ou literatura. Além disso, a via tópica é incompatível com o tratamento do empiema pleural, e o medicamento tem registros na ANVISA (situação e números atualizados no resumo rápido e na tabela de registros).

<!-- review:begin br-lic-20261201s-mupirocin-1 -->

> **Correção de verificação (2026-12-01)**: Texto original: “e o medicamento é comercializado no Brasil, com 8 registros válidos de 8.” Removidos números ou situação fixos dos registros (revisão de 2026-12-01): mudam com os dados semanais da ANVISA; os números e a situação atualizados estão no resumo rápido e na tabela de registros da seção de comercialização. Fonte: [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv).

<!-- review:end br-lic-20261201s-mupirocin-1 -->

**Para prosseguir, é necessário:**
- Obter a bula da ANVISA para advertências e contraindicações, etapa de segurança que hoje está bloqueada.
- Obter dados de mecanismo de ação no DrugBank.
- Avaliar a viabilidade de uma formulação ou via de administração adequada (por exemplo, intrapleural), com dados de penetração, segurança e posologia.
- Realizar revisão sistemática da literatura e de registros de ensaios para empiema pleural e para ceratoconjuntivite epitelial punctata.
- Esclarecer a relação de contraindicação com dermatite e a relevância clínica das interações medicamentosas.

<!-- review:begin log -->

## Registro de verificação

Abaixo está o registro de verificação desta página: afirmações conferidas com os dados oficiais de registro (dados abertos de medicamentos da ANVISA). As correções se limitam a fatos básicos; as previsões do modelo, os níveis de evidência e as conclusões não foram reescritos. A frase que dizia não haver dados sobre o mecanismo de ação foi substituída por um trecho da bula oficial ou da base de dados citada (com tradução não oficial).

| Data da verificação | Item | Ação | Fonte |
|------|------|------|------|
| 2026-11-19 | Frase “não há dados sobre o mecanismo de ação” substituída por trecho da bula dos EUA | Frase sobre a falta de dados do mecanismo de ação substituída por um trecho com fonte | [DailyMed: Pirnuo (mupirocin) prescribing information, Glenmark Pharmaceuticals Inc., USA](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=89c43f7b-1a88-45bf-a356-07518d4e7870) |
| 2026-11-24 | “Os 8 registros estão válidos (8 de 8)” → “Há registros válidos e cancelados (números atualizados no resumo rápido)” | Corrigido | [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-12-01 | „e o medicamento é comercializado no Brasil, com 8 registros válidos de 8.“ → „e o medicamento tem registros na ANVISA (situação e números atualizados no resumo rápido e“ | Corrigido | [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-12-25 | Resumo dos fatos dos registros da ANVISA no Brasil (contagem sobre 8 registros vigentes) | Seção com fontes acrescentada | [ANVISA — dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-12-25 | Ensaios registrados no Brasil: 1 (selecionados no ClinicalTrials.gov pelo país do centro de pesquisa) | Seção com fontes acrescentada | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Aviso de isenção de responsabilidade

Este conteúdo é apenas para fins de pesquisa e não constitui aconselhamento médico.
É necessária validação clínica antes de qualquer aplicação clínica.

---


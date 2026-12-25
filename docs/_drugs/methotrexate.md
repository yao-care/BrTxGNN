---
layout: default
title: Methotrexate
parent: Apenas Predição do Modelo (L5)
nav_order: 451
evidence_level: L5
indication_count: 7
last_modified_at: 2026-11-25
description: "Methotrexate: nova indicação prevista, Blastoma Pulmonar (Pulmonary Blastoma) (nível de evidência L5). Indicação original: Antineoplásico"
monitor_inn: "Methotrexate"
predicted_indications: ["pulmonary blastoma", "primary pulmonary lymphoma", "well-differentiated fetal adenocarcinoma of the lung", "Hodgkins lymphoma", "rhabdomyosarcoma (disease)", "parameningeal embryonal rhabdomyosarcoma", "botryoid-type embryonal rhabdomyosarcoma of the vagina"]
---

# Methotrexate
{: .fs-9 }

Nível de evidência: **L5** | Indicações previstas: **7** 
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

## Metotrexato: De antineoplásico citotóxico a Blastoma Pulmonar
{: .text-alpha }

## Resumo em Uma Frase

Metotrexato é um antimetabólito antagonista do ácido fólico, registrado na ANVISA como antineoplásico citotóxico.
O modelo TxGNN prevê que pode ser eficaz para **Blastoma Pulmonar (Pulmonary Blastoma)**, porém atualmente **não há ensaios clínicos nem publicações** que apoiem diretamente esta previsão específica; a sustentação é apenas a pontuação do modelo.

---

## Visão Geral Rápida

| Item | Conteúdo |
|------|------|
| Indicação Original | Antineoplásico |
| Nova Indicação Prevista | Blastoma Pulmonar (Pulmonary Blastoma) |
| Pontuação de Previsão TxGNN | 0,9945 |
| Nível de Evidência | L5 |
| Situação no Mercado Brasileiro | Comercializado (registros ativos: 10 de 35) |
| Número de Registros | 35 (ativos: 10) |
| Decisão Recomendada | Hold |

---

## Por que Esta Previsão é Razoável?

Segundo a seção “Mechanism of Action” da bula aprovada pela FDA dos EUA (Prescribing Information) para Methotrexate (tradução não oficial): “O metotrexato inibe a di-hidrofolato redutase. Os di-hidrofolatos devem ser reduzidos a tetra-hidrofolatos por essa enzima antes que possam ser utilizados como carreadores de grupos de um carbono na síntese de nucleotídeos de purina e de timidilato.” Texto original em inglês: "Methotrexate inhibits dihydrofolic acid reductase. Dihydrofolates must be reduced to tetrahydrofolates by this enzyme before they can be utilized as carriers of one-carbon groups in the synthesis of purine nucleotides and thymidylate." ([DailyMed: Jylamvo (methotrexate) prescribing information, SHORLA ONCOLOGY INC.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=96e931f5-51ae-4bdf-a441-bb0dd26d4c0e), versão de 2026-11-05; acessado em 2026-11-19). Segundo informações conhecidas, o metotrexato é um antagonista do folato (inibidor da di-hidrofolato redutase, DHFR) que prejudica a síntese de nucleotídeos em células de divisão rápida. Sua eficácia como antineoplásico citotóxico é estabelecida em diversos tumores.

O blastoma pulmonar é uma neoplasia pulmonar rara e agressiva. A lógica é que um antimetabólito que atua sobre células de proliferação rápida poderia, em princípio, ser aplicável a esse tipo de tumor. Contudo, esse vínculo baseia-se unicamente na pontuação do TxGNN; não foram fornecidos ensaios ou literatura que o sustentem.

### Outras indicações previstas (contexto)

O modelo também previu outras indicações com pontuações semelhantes (0,9921 a 0,9945). Em ordem de força de evidência:

| Indicação prevista | Nível | Observação |
|------|------|------|
| Linfoma de Hodgkin | L3 | Regime VBM (vimblastina, bleomicina, metotrexato) em doença precoce, com literatura antiga; ensaios de Fase 3 são indiretos (linfoma B não Hodgkin e profilaxia de GVHD) |
| Rabdomiossarcoma | L3 | Ensaio de Fase II de metotrexato em altas doses em crianças (PMID 9329466); estudos antigos ou pequenos, não randomizados |
| Linfoma pulmonar primário | L4 | Evidência indireta; sobretudo relatos de caso e estudos em linfoma do SNC |
| Carcinoma pulmonar de pequenas células | L4 | Literatura antiga (1981–1992); ensaios recuperados são em CPNPC ou prevenção de reação à infusão |
| Demais subtipos (adenocarcinoma fetal, LLC/LLP, rabdomiossarcomas raros) | L5 | Somente previsão do modelo |

---

## Evidências de Ensaios Clínicos

Atualmente não há ensaios clínicos relacionados registrados para Blastoma Pulmonar.

---

## Evidências da Literatura

Atualmente não há literatura relacionada para Blastoma Pulmonar.

---

## Informações de Comercialização no Brasil

O metotrexato está atualmente comercializado.

<!-- review:begin br-lic-20261106-methotrexate-2 -->

> **Correção de verificação (2026-11-06)**: Texto original: “Todos os 10 registros encontrados estão **válidos**; o metotrexato está atualmente comercializado (10 registros válidos de 10).” Removido: o número ou a situação dos registros informado não correspondia aos dados de registro (dados abertos de medicamentos da ANVISA, em 2026-11-06). Os números atualizados de registros estão no resumo rápido e nas informações de comercialização. Fonte: [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv).

<!-- review:end br-lic-20261106-methotrexate-2 -->

<!-- review:begin br-lic-20261106-methotrexate-3 -->

> **Correção de verificação (2026-11-06)**: Texto original: “*(Exibidos os 5 primeiros de 10 registros, todos cancelados.)*” Removido: a afirmação de que os registros estariam cancelados, vencidos ou inválidos não correspondia aos dados de registro (dados abertos de medicamentos da ANVISA, em 2026-11-06). Os números atualizados de registros estão no resumo rápido e nas informações de comercialização. Fonte: [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv).

<!-- review:end br-lic-20261106-methotrexate-3 -->

<!-- licenses:begin -->

| Registro | Produto | Empresa detentora | Situação |
|------|------|------|------|
| 100330137 | FAULDMETRO | LIBBS FARMACÊUTICA LTDA | Ativo |
| 100431549 | METOTREXATO | EUROFARMA LABORATORIOS S.A. | Ativo |
| 100431561 | MEXY | EUROFARMA LABORATORIOS S.A. | Ativo |
| 106460237 | METOTREXATO DE SÓDIO | LABORATORIO QUIMICO FARMACEUTICO BERGAMO LTDA | Ativo |
| 116370033 | METREXATO | BLAU FARMACÊUTICA S.A. | Ativo |
| 116370137 | MTX | BLAU FARMACÊUTICA S.A. | Ativo |
| 116370142 | METOTREXATO | BLAU FARMACÊUTICA S.A. | Ativo |
| 116370231 | METOTREXATO DE SÓDIO | BLAU FARMACÊUTICA S.A. | Ativo |
| 122140018 | TECNOMET | ADIUM S.A. | Ativo |
| 155370010 | HYTAS | ACCORD FARMACÊUTICA LTDA | Ativo |
| 100410145 | TREXERON | FRESENIUS KABI BRASIL LTDA | Cancelado |
| 101180159 | REUTREXATO | APSEN FARMACEUTICA S/A | Cancelado |
| 101440018 | TRIXILEM | BIONCOL FARMACÊUTICA LTDA. | Cancelado |
| 101620230 | LEXATO | LABORATÓRIOS PIERRE FABRE DO BRASIL LTDA | Cancelado |
| 102160182 | MIANTREX CS | LABORATÓRIOS PFIZER LTDA | Cancelado |
| 103700197 | TREXAT | LABORATÓRIO TEUTO BRASILEIRO S/A | Cancelado |
| 104970201 | UNI-TREXATO | UNIÃO QUÍMICA FARMACÊUTICA NACIONAL S/A | Cancelado |
| 108840360 | IQUEGO-METOTREXATO | INDÚSTRIA QUÍMICA DO ESTADO DE GOIÁS S/A - IQUEGO | Cancelado |
| 109680084 | METOTREXATO | LABORATÓRIO KINDER LTDA | Cancelado |
| 112130097 | BIOMETROX | BIOSINTÉTICA FARMACÊUTICA LTDA | Cancelado |
| 120190070 | NEOTREXAL | GREENPHARMA QUÍMICA E FARMACÊUTICA LTDA | Cancelado |
| 120690010 | LITREXATE | LABORATÓRIOS LIBRA DO BRASIL LTDA | Cancelado |
| 121100377 | MIANTREX CS | PFIZER BRASIL LTDA | Cancelado |
| 121170101 | EMTHEXATE | ASTA MÉDICA LTDA | Cancelado |
| 121170132 | METOTREXATO | ASTA MÉDICA LTDA | Cancelado |
| 123610034 | UNITREXATE | UCB BIOPHARMA LTDA. | Cancelado |
| 123890063 | MIANTREX CS | PHARMACIA BRASIL LTDA | Cancelado |
| 126030024 | TREXERON | ÍTACA LABORATÓRIOS LTDA | Cancelado |
| 127480014 | MTX-BIG | OPEM REPRESENTAÇÃO IMPORTADORA EXPORTADORA E DISTR | Cancelado |
| 131390002 | FAULDMETRO | DISAQ FARMACÊUTICA LTDA | Cancelado |

A tabela mostra até 30 registros (os ativos primeiro), de 35 registros nos dados. A lista completa está na consulta de medicamentos da ANVISA (https://consultas.anvisa.gov.br/#/medicamentos/).

<!-- licenses:end -->

---

## Citotoxicidade

| Item | Conteúdo |
|------|------|
| Classificação de Citotoxicidade | Citotóxico convencional (antimetabólito, antagonista do ácido fólico) |
| Risco de Mielossupressão | Alto, conforme o perfil de segurança (leucopenia, trombocitopenia e anemia constam entre as condições de contraindicação do grafo de conhecimento) |
| Classificação de Emetogenicidade | Consulte as advertências e precauções na bula |
| Itens de Monitoramento | Hemograma completo com diferencial, função hepática e renal; atenção a sintomas pulmonares |
| Proteção no Manuseio | Necessário seguir os regulamentos de manuseio de citotóxicos |

---

<!-- review:begin br-lf-20261225-methotrexate-1 -->

## Resumo dos fatos dos registros no Brasil

Esta tabela é gerada pelo programa a partir dos dados abertos de medicamentos da ANVISA usados neste relatório. Os dados de Methotrexate têm 35 registros: 10 vigentes e 25 cancelados. Os números da tabela contam apenas os registros vigentes, e o texto da coluna de itens é transcrito da ANVISA, sem tradução.

| Categoria | Item (como consta na ANVISA) | Registros vigentes |
|------|------|------|
| Classe terapêutica | ANTIMETABOLICOS ANTAGONISTAS DO ACIDO FOLICO | 4 |
| Classe terapêutica | ANTINEOPLASICO | 4 |
| Classe terapêutica | ANTINEOPLASICOS CITOTOXICOS | 2 |
| Categoria regulatória | Similar | 5 |
| Categoria regulatória | Genérico | 4 |
| Categoria regulatória | Novo | 1 |
| Composição | Monofármaco | 10 |
| Empresa detentora | 58430828000160 - BLAU FARMACÊUTICA S.A. | 4 |
| Empresa detentora | 61190096000192 - EUROFARMA LABORATORIOS S.A. | 2 |
| Empresa detentora | 61230314000175 - LIBBS FARMACÊUTICA LTDA | 1 |
| Empresa detentora | 61282661000141 - LABORATORIO QUIMICO FARMACEUTICO BERGAMO LTDA | 1 |
| Empresa detentora | 55980684000127 - ADIUM S.A. | 1 |
| Empresa detentora | mais 1 itens | 1 |

Fonte: dados abertos de medicamentos da ANVISA, conforme os dados usados neste relatório; contagem sobre os 10 registros vigentes. O programa recalcula esta tabela sempre que os dados de registro mudam. Consultado em 2026-12-25.

<!-- review:end br-lf-20261225-methotrexate-1 -->

## Considerações de Segurança

- **Condições de risco/contraindicação (grafo de conhecimento TxGNN, não texto de bula)**: insuficiência e doença hepática, doença renal, doença da vesícula biliar, trombocitopenia, leucopenia, anemias (incluindo macrocítica), doença pulmonar intersticial e fibrose pulmonar, úlcera gástrica e péptica, colite ulcerativa e doença inflamatória intestinal, estomatite, doenças do sistema imune, uso/dependência de substâncias e piureter.
- **Interações medicamentosas** (100 interações registradas; principais de gravidade **Maior**):
  - Rabeprazol
  - Amoxicilina
  - Ácido acetilsalicílico
  - Há ainda interações de gravidade moderada, por exemplo com corticosteroides (hidrocortisona, dexametasona, betametasona, triancinolona, budesonida), tetraciclinas, doxiciclina, anfotericina B, claritromicina, bupropiona, mesalazina e balsalazida.
- **Sinal de segurança na literatura**: foram descritos distúrbios linfoproliferativos associados ao metotrexato em pacientes com artrite reumatoide, e toxicidade pulmonar induzida pelo fármaco, aspecto relevante para indicações pulmonares.

Consulte a bula para advertências e contraindicações oficiais.

---

## Conclusão e Próximos Passos

**Decisão: Hold**

**Justificativa:**
- A previsão para Blastoma Pulmonar tem apenas a pontuação do modelo (nível L5), sem ensaios clínicos nem literatura.
- Entre as indicações previstas, Linfoma de Hodgkin e Rabdomiossarcoma têm evidência um pouco mais robusta (L3), mas ainda indireta ou antiga, por isso são classificadas como questões de pesquisa.

<!-- review:begin br-lic-20261106-methotrexate-4 -->

> **Correção de verificação (2026-11-06)**: Texto original: “A previsão para Blastoma Pulmonar tem apenas a pontuação do modelo (nível L5), sem ensaios clínicos nem literatura. Por outro lado, o medicamento está comercializado no Brasil, com 10 registros válidos de 10.” Removido: o número ou a situação dos registros informado não correspondia aos dados de registro (dados abertos de medicamentos da ANVISA, em 2026-11-06). Os números atualizados de registros estão no resumo rápido e nas informações de comercialização. Fonte: [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv).

<!-- review:end br-lic-20261106-methotrexate-4 -->

**Para prosseguir, é necessário:**
- Obter e analisar a bula da ANVISA (advertências e contraindicações), lacuna que impede a triagem de segurança.
- Complementar os dados de mecanismo de ação (DrugBank).
- Realizar revisão de literatura e de relatos de caso específicos de blastoma pulmonar.
- Esclarecer a situação regulatória e a disponibilidade de formulações.
- Avaliar o risco de toxicidade pulmonar do metotrexato em contexto de tumor pulmonar.

<!-- review:begin br-lic-20261031-methotrexate-1 -->

> **Correção de verificação (2026-10-31)**: Texto original: “Esclarecer a situação regulatória (registros cancelados) e a disponibilidade de formulações.” Removido: a afirmação de que os registros estariam cancelados, vencidos ou inválidos não correspondia aos dados de registro (dados abertos de medicamentos da ANVISA, em 2026-10-31). Os números atualizados de registros estão no resumo rápido e nas informações de comercialização. Fonte: [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv).

<!-- review:end br-lic-20261031-methotrexate-1 -->

<!-- review:begin log -->

## Registro de verificação

Abaixo está o registro de verificação desta página: afirmações conferidas com os dados oficiais de registro (dados abertos de medicamentos da ANVISA). As correções se limitam a fatos básicos; as previsões do modelo, os níveis de evidência e as conclusões não foram reescritos. A frase que dizia não haver dados sobre o mecanismo de ação foi substituída por um trecho da bula oficial ou da base de dados citada (com tradução não oficial).

| Data da verificação | Item | Ação | Fonte |
|------|------|------|------|
| 2026-10-31 | Removido: “(registros cancelados)” | Corrigido (revisado em 2026-11-24; versão anterior guardada no registro) | [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-11-06 | Removido: “Todos os 10 registros encontrados estão **válidos**; o (10 registros válidos de 10)” | Corrigido (revisado em 2026-11-24; versão anterior guardada no registro) | [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-11-06 | Removido: “*(Exibidos os 5 primeiros de 10 registros, todos cancelados.)*” | Corrigido (revisado em 2026-11-24; versão anterior guardada no registro) | [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-11-06 | Removido: “Por outro lado, o medicamento está comercializado no Brasil, com 10 registros válidos de 10” | Corrigido (revisado em 2026-11-24; versão anterior guardada no registro) | [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-11-19 | Frase “não há dados sobre o mecanismo de ação” substituída por trecho da bula dos EUA | Frase sobre a falta de dados do mecanismo de ação substituída por um trecho com fonte | [DailyMed: Jylamvo (methotrexate) prescribing information, SHORLA ONCOLOGY INC.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=96e931f5-51ae-4bdf-a441-bb0dd26d4c0e) |
| 2026-12-25 | Resumo dos fatos dos registros da ANVISA no Brasil (contagem sobre 10 registros vigentes) | Seção com fontes acrescentada | [ANVISA — dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |

<!-- review:end log -->

## Aviso de isenção de responsabilidade

Este conteúdo é apenas para fins de pesquisa e não constitui aconselhamento médico.
É necessária validação clínica antes de qualquer aplicação clínica.

---


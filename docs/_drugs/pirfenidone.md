---
layout: default
title: Pirfenidone
parent: Apenas Predição do Modelo (L5)
nav_order: 528
evidence_level: L5
indication_count: 10
last_modified_at: 2026-11-30
description: "Pirfenidone: nova indicação prevista, Mastocitoma extracutâneo (extracutaneous mastocytoma) (nível de evidência L5). Indicação original: Outros produtos para o aparelho respiratório"
monitor_inn: "pirfenidone"
predicted_indications: ["extracutaneous mastocytoma", "dermatofibrosarcoma protuberans", "aggressive systemic mastocytosis", "heart fibrosarcoma", "conventional fibrosarcoma", "autosomal recessive familial Mediterranean fever", "kidney fibrosarcoma", "hepatic infarction", "fibroblastic neoplasm", "low grade fibromyxoid sarcoma"]
---

# Pirfenidone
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

## Pirfenidona: Do tratamento respiratório ao mastocitoma extracutâneo (previsão do modelo)
{: .text-alpha }

## Resumo em Uma Frase

Pirfenidona é um agente antifibrótico e anti-inflamatório, registrado no Brasil na categoria "outros produtos para o aparelho respiratório".
O modelo TxGNN prevê que ela possa ser eficaz para **mastocitoma extracutâneo (extracutaneous mastocytoma)**, mas essa previsão tem **0 ensaios clínicos** e **0 publicações** que a apoiem diretamente.
A pontuação é alta (0,9971), mas trata-se de uma previsão puramente computacional.

## Visão Geral Rápida

| Item | Conteúdo |
|------|------|
| Indicação Original | Outros produtos para o aparelho respiratório |
| Nova Indicação Prevista | Mastocitoma extracutâneo (extracutaneous mastocytoma) |
| Pontuação de Previsão TxGNN | 0,9971 |
| Nível de Evidência | L5 |
| Situação no Mercado Brasileiro | Comercializado (registros ativos: 5 de 6) |
| Número de Registros | 6 (ativos: 5) |
| Decisão Recomendada | Hold |

## Por que Esta Previsão é Razoável?

Segundo a seção “Mechanism of Action” da bula aprovada pela FDA dos EUA (Prescribing Information) para Pirfenidone (tradução não oficial): “O mecanismo de ação da pirfenidona no tratamento da FPI não foi estabelecido.” Texto original em inglês: "The mechanism of action of pirfenidone in the treatment of IPF has not been established." ([DailyMed: Esbriet (pirfenidone) prescribing information, Genentech, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=2e8c3537-36d7-4de5-9b5c-7a624b9a9e6e), versão de 2025-12-05; acessado em 2026-11-19). Segundo informações conhecidas, a pirfenidona modula a sinalização de TGF-β e de TNF-α, com atividade antifibrótica e anti-inflamatória, e é usada na fibrose pulmonar.

A relação com a nova indicação é fraca. Neoplasias de mastócitos são tipicamente impulsionadas por sinalização via KIT, e a pirfenidona não é conhecida por atuar sobre esse alvo. Não há vínculo mecanístico direto sustentado pelos dados disponíveis, e a similaridade com a indicação original não foi avaliada.

A pontuação elevada, portanto, deve ser lida como um sinal computacional que precisa de validação independente, não como indício de eficácia.

### Outras indicações previstas (todas com nível L5, salvo indicação)

| Posição | Indicação prevista | Pontuação | Observação |
|------|------|------|------|
| 2 | Dermatofibrossarcoma protuberans | 0,9941 | Vínculo teórico via fibroblastos e TGF-β; o tratamento padrão é a inibição de PDGFR (ex.: imatinibe) |
| 3 | Mastocitose sistêmica agressiva | 0,9933 | Doença impulsionada por mutações de KIT, alvo não conhecido da pirfenidona |
| 4 | Fibrossarcoma cardíaco | 0,9929 | Provável proximidade na ontologia de sarcomas/fibroblastos |
| 5 | Fibrossarcoma convencional | 0,9926 | Existe sinal de segurança na literatura (sarcoma após uso de pirfenidona) |
| 6 | Febre mediterrânea familiar autossômica recessiva | 0,9925 | Efeito anti-inflamatório pré-clínico (IL-1β, TNF-α, NLRP3) é teoricamente relevante, mas hipotético |
| 7 | Fibrossarcoma renal | 0,9924 | Sem evidências; reflete a similaridade da classe de fibrossarcomas |
| 8 | Infarto hepático | 0,9924 | Evento isquêmico agudo, sem papel terapêutico plausível |
| 9 | Neoplasia fibroblástica | 0,9923 | Única com literatura (nível L4), de direção mista |
| 10 | Sarcoma fibromixoide de baixo grau | 0,9919 | Sem evidências |

## Evidências de Ensaios Clínicos

Atualmente não há ensaios clínicos relacionados registrados para a indicação principal prevista (nem para as demais indicações listadas).

## Evidências da Literatura

Não há literatura relacionada à indicação principal (mastocitoma extracutâneo). A única indicação prevista com publicações é a **neoplasia fibroblástica** (posição 9), cujas referências estão abaixo, como contexto indireto:

| PMID | Ano | Tipo | Periódico | Principais Achados |
|------|-----|------|------|---------|
| [12907346](https://pubmed.ncbi.nlm.nih.gov/12907346/) | 2003 | Estudo clínico piloto | Am J Gastroenterol | Projeto piloto avaliando a pirfenidona (antifibrótico oral não citotóxico) em tumores desmoides na polipose adenomatosa familiar |
| [29702057](https://pubmed.ncbi.nlm.nih.gov/29702057/) | 2018 | Relato de caso | Perm J | Sarcoma pleomórfico indiferenciado após uso de pirfenidona; dados de efeitos de longo prazo são escassos |
| [32572469](https://pubmed.ncbi.nlm.nih.gov/32572469/) | 2020 | Relato de caso | Rheumatology (Oxford) | Dermatofibromas eruptivos múltiplos agravados por micofenolato e pirfenidona em paciente com esclerose sistêmica |
| [27835939](https://pubmed.ncbi.nlm.nih.gov/27835939/) | 2016 | Estudo in vitro | BMC Musculoskelet Disord | Ação antifibrótica da pirfenidona em fibroblastos derivados da doença de Dupuytren |
| [30927912](https://pubmed.ncbi.nlm.nih.gov/30927912/) | 2019 | Estudo in vitro | BMC Musculoskelet Disord | Efeitos sobre vias não-SMAD estimuladas por TGF-β1 em fibroblastos de Dupuytren |
| [35129055](https://pubmed.ncbi.nlm.nih.gov/35129055/) | 2022 | Pré-clínico/revisão | Pharm Dev Technol | Pirfenidona como antifibrótico injetável potencial para a doença de Dupuytren |

<!-- review:begin br-lt-20261225-pirfenidone-1 -->

## Ensaios clínicos registrados no Brasil

Esta tabela lista os ensaios clínicos intervencionais registrados no ClinicalTrials.gov que indicam Pirfenidone como intervenção estudada e que têm pelo menos um centro de pesquisa no Brasil. Ela não é a mesma coisa que a seção “Evidências de Ensaios Clínicos” desta página: aquela seção trata dos ensaios das indicações previstas pelo modelo, sem filtro de país, enquanto esta tabela responde se o medicamento tem ensaios registrados no Brasil. Os títulos dos ensaios e os nomes dos centros são transcritos do registro e não foram traduzidos. O registro de um ensaio não é evidência de que o medicamento funcione para aquela indicação e não altera o nível de evidência nem a recomendação desta página.

| Número de registro | Título do ensaio | Fase | Situação | Participantes | Centro de pesquisa no Brasil | Período |
|------|------|------|------|------|------|------|
| [NCT06928272](https://clinicaltrials.gov/study/NCT06928272) | Long Covid (LC)-REVITALIZE - A Long Covid Repurposed Drug Study | Phase 3 | Recruiting | 348 | Ini-Fiocruz | 2025-09-10 – 2027-12 |

Fonte: ClinicalTrials.gov (filtro AREA[LocationCountry]Brazil AND AREA[StudyType]INTERVENTIONAL); 1 registro encontrado, 1 exibido, em ordem de fase e número de participantes. Consultado em 2026-12-25.

<!-- review:end br-lt-20261225-pirfenidone-1 -->

## Informações de Comercialização no Brasil

<!-- licenses:begin -->

| Registro | Produto | Empresa detentora | Situação |
|------|------|------|------|
| 100470649 | PIRFENIDONA | SANDOZ DO BRASIL INDÚSTRIA FARMACÊUTICA LTDA | Ativo |
| 110390235 | PIRFENIDONA | FUNDAÇÃO PARA O REMÉDIO POPULAR - FURP | Ativo |
| 122140114 | EGURINEL | ADIUM S.A. | Ativo |
| 155370148 | PIRFENIDONA | ACCORD FARMACÊUTICA LTDA | Ativo |
| 155730075 | ESDONA | TEVA FARMACÊUTICA LTDA. | Ativo |
| 101000663 | ESBRIET | PRODUTOS ROCHE QUÍMICOS E FARMACÊUTICOS S.A. | Cancelado |

<!-- licenses:end -->

<!-- review:begin br-lf-20261225-pirfenidone-1 -->

## Resumo dos fatos dos registros no Brasil

Esta tabela é gerada pelo programa a partir dos dados abertos de medicamentos da ANVISA usados neste relatório. Os dados de Pirfenidone têm 6 registros: 5 vigente(s) e 1 cancelado(s). Os números da tabela contam apenas os registros vigentes, e o texto da coluna de itens é transcrito da ANVISA, sem tradução.

| Categoria | Item (como consta na ANVISA) | Registros vigentes |
|------|------|------|
| Classe terapêutica | OUTROS PRODUTOS PARA O APARELHO RESPIRATORIO | 3 |
| Classe terapêutica | OUTROS AGENTES IMUNOSSUPRESSORES | 1 |
| Categoria regulatória | Genérico | 3 |
| Categoria regulatória | Similar | 1 |
| Categoria regulatória | Novo | 1 |
| Composição | Monofármaco | 5 |
| Empresa detentora | 61286647000116 - SANDOZ DO BRASIL INDÚSTRIA FARMACÊUTICA LTDA | 1 |
| Empresa detentora | 43640754000119 - FUNDAÇÃO PARA O REMÉDIO POPULAR - FURP | 1 |
| Empresa detentora | 55980684000127 - ADIUM S.A. | 1 |
| Empresa detentora | 64171697000146 - ACCORD FARMACÊUTICA LTDA | 1 |
| Empresa detentora | 05333542000108 - TEVA FARMACÊUTICA LTDA. | 1 |

Fonte: dados abertos de medicamentos da ANVISA, conforme os dados usados neste relatório; contagem sobre 5 registros vigentes. O programa recalcula esta tabela sempre que os dados de registro mudam. Consultado em 2026-12-25.

<!-- review:end br-lf-20261225-pirfenidone-1 -->

## Considerações de Segurança

- **Interações Medicamentosas**: foram identificadas 109 interações no total; as 20 listadas nos dados compilados são todas de gravidade moderada. As principais incluem: bupropiona, omeprazol, cimetidina, eliglustate, ácido obeticólico, oxandrolona, naltrexona, lansoprazol, miconazol, nitisinona, esomeprazol, fenilbutirato de glicerol, rolapitanto, deferasirox, ticlopidina, lumefantrina, dissulfiram, primaquina, tiabendazol e ivacaftor.
- **Sinal de segurança na literatura**: relatos de caso de sarcoma pleomórfico indiferenciado após uso de pirfenidona e de dermatofibromas agravados pelo fármaco. São evidências anedóticas, mas devem ser examinadas antes de qualquer exploração em indicações oncológicas.

Consulte a bula para as demais informações de segurança (advertências e contraindicações).

## Conclusão e Próximos Passos

**Decisão: Hold**

**Justificativa:**
- A previsão tem pontuação alta, mas é apenas computacional (L5), sem ensaios nem literatura, sem vínculo mecanístico com a doença impulsionada por KIT.

<!-- review:begin br-lic-20261031-pirfenidone-1 -->

> **Correção de verificação (2026-10-31)**: Texto original: “A previsão tem pontuação alta, mas é apenas computacional (L5), sem ensaios nem literatura, sem vínculo mecanístico com a doença impulsionada por KIT, e o fármaco não tem registro vigente no Brasil (apenas registros cancelados).” Removido: a afirmação de que os registros estariam cancelados, vencidos ou inválidos não correspondia aos dados de registro (dados abertos de medicamentos da ANVISA, em 2026-10-31). Os números atualizados de registros estão no resumo rápido e nas informações de comercialização. Fonte: [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv).

<!-- review:end br-lic-20261031-pirfenidone-1 -->

**Para prosseguir, é necessário:**
- Obter os dados de mecanismo de ação (por exemplo, via DrugBank).
- Obter e analisar a bula na ANVISA (advertências e contraindicações), uma lacuna que bloqueia a triagem de segurança.
- Investigar o sinal de segurança relacionado a sarcomas e dermatofibromas.
- Realizar estudos pré-clínicos que testem a hipótese em modelos de neoplasias de mastócitos.
- Confirmar a situação regulatória.
- Considerar, como alternativa de pesquisa, a indicação "neoplasia fibroblástica" (L4), somente após a avaliação de segurança.

<!-- review:begin br-lic-20261106-pirfenidone-2 -->

> **Correção de verificação (2026-11-06)**: Texto original: “Confirmar a situação regulatória, já que o medicamento está comercializado no Brasil, com 3 registros válidos de 3.” Removido: o número ou a situação dos registros informado não correspondia aos dados de registro (dados abertos de medicamentos da ANVISA, em 2026-11-06). Os números atualizados de registros estão no resumo rápido e nas informações de comercialização. Fonte: [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv).

<!-- review:end br-lic-20261106-pirfenidone-2 -->

<!-- review:begin log -->

## Registro de verificação

Abaixo está o registro de verificação desta página: afirmações conferidas com os dados oficiais de registro (dados abertos de medicamentos da ANVISA). As correções se limitam a fatos básicos; as previsões do modelo, os níveis de evidência e as conclusões não foram reescritos. A frase que dizia não haver dados sobre o mecanismo de ação foi substituída por um trecho da bula oficial ou da base de dados citada (com tradução não oficial).

| Data da verificação | Item | Ação | Fonte |
|------|------|------|------|
| 2026-10-31 | Removido: “e o fármaco não tem registro vigente no Brasil (apenas registros cancelados)” | Corrigido (revisado em 2026-11-24; versão anterior guardada no registro) | [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-11-06 | Removido: “já que o medicamento está comercializado no Brasil, com 3 registros válidos de 3” | Corrigido (revisado em 2026-11-24; versão anterior guardada no registro) | [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-11-19 | Frase “não há dados sobre o mecanismo de ação” substituída por trecho da bula dos EUA | Frase sobre a falta de dados do mecanismo de ação substituída por um trecho com fonte | [DailyMed: Esbriet (pirfenidone) prescribing information, Genentech, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=2e8c3537-36d7-4de5-9b5c-7a624b9a9e6e) |
| 2026-12-25 | Resumo dos fatos dos registros da ANVISA no Brasil (contagem sobre 5 registros vigentes) | Seção com fontes acrescentada | [ANVISA — dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-12-25 | Ensaios registrados no Brasil: 1 (selecionados no ClinicalTrials.gov pelo país do centro de pesquisa) | Seção com fontes acrescentada | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Aviso de isenção de responsabilidade

Este conteúdo é apenas para fins de pesquisa e não constitui aconselhamento médico.
É necessária validação clínica antes de qualquer aplicação clínica.

---


---
layout: default
title: Milrinone
parent: Apenas Predição do Modelo (L5)
nav_order: 460
evidence_level: L5
indication_count: 9
last_modified_at: 2026-11-24
description: "Milrinone: nova indicação prevista, Alopecia (Alopecia) (nível de evidência L5). Indicação original: Vasodilatadores"
monitor_inn: "milrinone"
predicted_indications: ["alopecia", "hypotrichosis simplex of the scalp", "congenital hypotrichosis milia", "diffuse alopecia areata", "headache disorder", "migraine disorder", "migraine with brainstem aura", "trigeminal autonomic cephalalgia", "acute pulmonary heart disease"]
---

# Milrinone
{: .fs-9 }

Nível de evidência: **L5** | Indicações previstas: **9** 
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

## Milrinona: De vasodilatador à alopecia (previsão principal do modelo)
{: .text-alpha }

## Resumo em Uma Frase

Milrinona (lactato de milrinona) é um inibidor da fosfodiesterase 3 (PDE3), registrado na ANVISA na categoria de vasodilatadores e usado clinicamente na insuficiência cardíaca.
O modelo TxGNN prevê, como indicação de maior pontuação, que possa ser eficaz para **alopecia (Alopecia)**, mas **sem nenhum ensaio clínico ou publicação** que apoie essa direção.
Entre as demais previsões, a mais sustentada por evidências é **cor pulmonale agudo** (1 ensaio clínico e 20 publicações), muito próxima da indicação original.

## Visão Geral Rápida

| Item | Conteúdo |
|------|------|
| Indicação Original | Vasodilatadores |
| Nova Indicação Prevista | Alopecia (Alopecia) |
| Pontuação de Previsão TxGNN | 0,9991 |
| Nível de Evidência | L5 |
| Situação no Mercado Brasileiro | Comercializado (registros ativos: 3 de 7) |
| Número de Registros | 7 (ativos: 3) |
| Decisão Recomendada | Hold |

> **Observação:** a previsão de maior pontuação (alopecia) não tem nenhuma evidência real. As previsões com respaldo de evidências (insuficiência cardíaca congestiva e cor pulmonale agudo) estão descritas nas seções seguintes, pois ajudam a orientar a decisão.

## Por que Esta Previsão é Razoável?

Segundo a seção “Clinical Pharmacology” da bula aprovada pela FDA dos EUA (Prescribing Information) para Milrinone (tradução não oficial): “A milrinona é um inotrópico positivo e vasodilatador, com pouca atividade cronotrópica, diferente em estrutura e modo de ação tanto dos glicosídeos digitálicos quanto das catecolaminas.” Texto original em inglês: "Milrinone is a positive inotrope and vasodilator, with little chronotropic activity different in structure and mode of action from either the digitalis glycosides or catecholamines." ([DailyMed: Milrinone Lactate In Dextrose (milrinone lactate) prescribing information, Gland Pharma Limited](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=838da14b-c070-4c09-b088-99e7c64d9964), versão de 2021-08-25; acessado em 2026-11-19). Segundo informações conhecidas, a milrinona é um inibidor de PDE3 (também com afinidade registrada por PDE2A, PDE3B e PDE5A), com efeito inotrópico positivo e vasodilatador ("inodilatador"). Isso ocorre pelo aumento do AMPc em cardiomiócitos e na musculatura lisa vascular.

Para a **alopecia**, o vínculo é apenas teórico: o aumento da sinalização por AMPc e uma possível melhora da microcirculação do couro cabeludo, de forma semelhante ao vasodilatador minoxidil. Não há ensaios nem literatura que sustentem essa hipótese. Para as formas genéticas (hipotricose simples do couro cabeludo, hipotricose congênita com milia), a pontuação alta provavelmente reflete a proximidade na rede de conhecimento com outros termos de perda de cabelo, e não uma ligação biológica. Na alopecia areata difusa, que é autoimune, a inibição de PDE tem papel imunomodulador teórico, mas mais relacionado à PDE4 do que à PDE3.

Já para **insuficiência cardíaca congestiva** e **cor pulmonale agudo**, o vínculo é direto: a inibição de PDE3 reduz pós-carga e pulmonar vascular resistência, além de melhorar a função ventricular. O uso inalatório pode dar efeito pulmonar mais seletivo, com menos hipotensão sistêmica. Na cefaleia, a literatura trata da síndrome de vasoconstrição cerebral reversível (SVCR), uma entidade distinta, e o vínculo é indireto.

## Evidências de Ensaios Clínicos

Não há ensaios clínicos registrados para alopecia nem para as demais indicações capilares. Os ensaios abaixo se referem a **insuficiência cardíaca congestiva** (previsão #6) e **cor pulmonale agudo** (previsão #10), e são apresentados como contexto.

| Número do Ensaio | Fase | Status | Participantes | Principais Achados |
|---------|------|------|------|---------|
| [NCT01849094](https://clinicaltrials.gov/study/NCT01849094) | Phase 1/2 | Concluído | 9 | Formulação oral de liberação lenta de milrinona: farmacocinética estável e efeito hemodinâmico em insuficiência cardíaca |
| [NCT01956006](https://clinicaltrials.gov/study/NCT01956006) | Phase 1/2 | Concluído | 26 | Estudo piloto de milrinona oral de liberação lenta em insuficiência cardíaca avançada |
| [NCT07186062](https://clinicaltrials.gov/study/NCT07186062) | Phase 4 | Concluído | 60 | Levosimendana vs dobutamina vs milrinona em insuficiência cardíaca aguda descompensada com disfunção renal |
| [NCT03207165](https://clinicaltrials.gov/study/NCT03207165) | Phase 4 | Concluído | 192 | Milrinona vs dobutamina em pacientes críticos na unidade coronariana |
| [NCT04718350](https://clinicaltrials.gov/study/NCT04718350) | NA | Concluído | 40 | Levosimendana IV vs milrinona inalatória em cirurgia cardíaca com hipertensão pulmonar |
| [NCT02077010](https://clinicaltrials.gov/study/NCT02077010) | Phase 1 | Concluído | 10 | Milrinona nebulizada em insuficiência cardíaca avançada hospitalizada |
| [NCT05450328](https://clinicaltrials.gov/study/NCT05450328) | Phase 2 | Recrutando | 141 | Milrinona inalatória e epoprostenol para prevenir dificuldade de saída da circulação extracorpórea |
| [NCT02408003](https://clinicaltrials.gov/study/NCT02408003) | NA | Concluído | 30 | Levosimendana vs milrinona: deformação cardíaca e hemodinâmica |
| [NCT00338455](https://clinicaltrials.gov/study/NCT00338455) | Phase 2 | Encerrado | 16 | Nesiritida em candidatos a transplante, com milrinona como terapia de base; baixa relevância |
| [NCT02644057](https://clinicaltrials.gov/study/NCT02644057) | Phase 2 | Retirado | 0 | Dobutamina vs milrinona em síndrome cardiorrenal; nenhum participante incluído |

## Evidências da Literatura

Não há literatura para alopecia. As publicações abaixo se referem a cefaleia (SVCR), insuficiência cardíaca congestiva e cor pulmonale agudo.

| PMID | Ano | Tipo | Periódico | Principais Achados |
|------|-----|------|------|---------|
| [25625413](https://pubmed.ncbi.nlm.nih.gov/25625413/) | 2015 | Revisão sistemática/meta-análise | Basic Clin Pharmacol Toxicol | Segurança e eficácia da milrinona na insuficiência cardíaca aguda após infarto agudo do miocárdio |
| [37999764](https://pubmed.ncbi.nlm.nih.gov/37999764/) | 2024 | Revisão sistemática/meta-análise | Eur J Pediatr | Papel da milrinona na insuficiência cardíaca e hipertensão pulmonar em neonatos e crianças |
| [2035427](https://pubmed.ncbi.nlm.nih.gov/2035427/) | 1991 | Estudo multicêntrico de fase III | Am Heart J | Benefícios hemodinâmicos e clínicos da milrinona IV em 189 pacientes com insuficiência cardíaca crônica grave |
| [3591689](https://pubmed.ncbi.nlm.nih.gov/3591689/) | 1987 | Ensaio randomizado | Am J Cardiol | Milrinona IV vs dobutamina em 79 pacientes com insuficiência cardíaca classe III/IV |
| [8903534](https://pubmed.ncbi.nlm.nih.gov/8903534/) | 1996 | Ensaio comparativo | Clin Cardiol | Milrinona vs dobutamina em insuficiência cardíaca após infarto agudo (33 pacientes) |
| [31865433](https://pubmed.ncbi.nlm.nih.gov/31865433/) | 2020 | Estudo comparativo retrospectivo | Heart Vessels | Milrinona vs olprinona em 288 pacientes com insuficiência cardíaca |
| [41296998](https://pubmed.ncbi.nlm.nih.gov/41296998/) | 2025 | Revisão | Cardiol Rev | Evidências atuais e perspectivas da milrinona na insuficiência cardíaca avançada |
| [18647181](https://pubmed.ncbi.nlm.nih.gov/18647181/) | 2009 | Relato de caso | Headache | Milrinona intra-arterial em um caso de SVCR com deterioração neurológica |
| [34784343](https://pubmed.ncbi.nlm.nih.gov/34784343/) | 2021 | Relato de caso | Am J Case Rep | SVCR em contexto de eclâmpsia com resposta à infusão de milrinona |
| [11792300](https://pubmed.ncbi.nlm.nih.gov/11792300/) | 2001 | Estudo clínico | Rev Esp Anestesiol Reanim | Efeito vasodilatador pulmonar de prostaciclina e milrinona inaladas na hipertensão pulmonar |

## Informações de Comercialização no Brasil

Há registros **válidos** e cancelados (números atualizados no resumo rápido); o medicamento está comercializado.

<!-- review:begin br-lic-20261124b-milrinone-1 -->

> **Correção de verificação (2026-11-24)**: Texto original: “Os 3 registros (3 de 3) estão **válidos**” Corrigido conforme os dados abertos de medicamentos da ANVISA: o número ou a situação dos registros informado não correspondia aos dados; o texto não traz mais números fixos, e os números atualizados estão no resumo rápido e na tabela de registros desta página. Fonte: [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv).

<!-- review:end br-lic-20261124b-milrinone-1 -->

<!-- licenses:begin -->

| Registro | Produto | Empresa detentora | Situação |
|------|------|------|------|
| 110110006 | LACTATO DE MILRINONA | NEWCOM FARMACEUTICA LTDA. | Ativo |
| 174650017 | LACTATO DE MILRINONA | FARMA VISION IMPORTAÇÃO E EXPORTAÇÃO DE MEDICAMENT | Ativo |
| 183260321 | PRIMACOR | SANOFI MEDLEY FARMACÊUTICA LTDA. | Ativo |
| 100410234 | LACTATO DE MILRINONA | FRESENIUS KABI BRASIL LTDA | Cancelado |
| 113001015 | PRIMACOR | SANOFI-AVENTIS FARMACÊUTICA LTDA | Cancelado |
| 119240025 | PRIMACOR | SANOFI WINTHROP FARMACEUTICA LTDA | Cancelado |
| 120330223 | PRIMACOR | SANOFI - SYNTHELABO FARMACÊUTICA LTDA | Cancelado |

<!-- licenses:end -->

<!-- review:begin br-lic-20261124b-milrinone-2 -->

> **Correção de verificação (2026-11-24)**: Texto original: “os 3 registros brasileiros (3 de 3) estão válidos e” Corrigido: a premissa sobre o número ou a situação dos registros não correspondia aos dados abertos de medicamentos da ANVISA; o restante do texto não foi alterado, e os números atualizados estão no resumo rápido. Fonte: [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv).

<!-- review:end br-lic-20261124b-milrinone-2 -->

<!-- review:begin br-lf-20261225-milrinone-1 -->

## Resumo dos fatos dos registros no Brasil

Esta tabela é gerada pelo programa a partir dos dados abertos de medicamentos da ANVISA usados neste relatório. Os dados de Milrinone têm 7 registros: 3 vigente(s) e 4 cancelado(s). Os números da tabela contam apenas os registros vigentes, e o texto da coluna de itens é transcrito da ANVISA, sem tradução.

| Categoria | Item (como consta na ANVISA) | Registros vigentes |
|------|------|------|
| Classe terapêutica | VASODILATADORES | 3 |
| Categoria regulatória | Genérico | 2 |
| Categoria regulatória | Novo | 1 |
| Composição | Monofármaco | 3 |
| Empresa detentora | 59088333000167 - NEWCOM FARMACEUTICA LTDA. | 1 |
| Empresa detentora | 09058502000148 - FARMA VISION IMPORTAÇÃO E EXPORTAÇÃO DE MEDICAMENTOS LTDA | 1 |
| Empresa detentora | 10588595001092 - SANOFI MEDLEY FARMACÊUTICA LTDA. | 1 |

Fonte: dados abertos de medicamentos da ANVISA, conforme os dados usados neste relatório; contagem sobre 3 registros vigentes. O programa recalcula esta tabela sempre que os dados de registro mudam. Consultado em 2026-12-25.

<!-- review:end br-lf-20261225-milrinone-1 -->

## Considerações de Segurança

- **Contraindicações (segundo a rede de conhecimento do TxGNN, e não o texto da bula):** doença renal, piureter, distúrbio hipotensivo, infarto do miocárdio, trombose coronária, hemoglobinopatia, parada cardíaca súbita, doença do sistema de condução cardíaco, estenose da válvula pulmonar (incluindo a forma valvar), cardiomiopatia hipertrófica (incluindo a familiar).
- **Interações Medicamentosas (9 registradas):** interações de nível moderado com amifostina, diatrizoato, anagrelida, ozanimode e procarbazina. Há ainda afinidade farmacológica com PDE2A, PDE3A, PDE3B e PDE5A.
- **Observação clínica:** o uso oral prolongado foi associado a aumento de mortalidade, e o uso deve se restringir a contextos de curto prazo ou paliativos, com monitoramento hemodinâmico. Há cautela quanto a hipotensão e arritmia.

Consulte a bula para as advertências e contraindicações oficiais, que não estavam disponíveis nos dados compilados.

## Conclusão e Próximos Passos

**Decisão: Hold** (para a indicação principal, alopecia)

**Justificativa:**
- A previsão de alopecia (0,9991) é apenas do modelo (L5): não há ensaios, literatura nem mecanismo estabelecido, e a pontuação alta parece refletir proximidade na rede com termos de perda de cabelo. Todas as indicações capilares, bem como enxaqueca e cefaleias relacionadas, permanecem em Hold.
- Para fins de contexto, cor pulmonale agudo alcança nível L2 (Proceed with Guardrails), mas é uma indicação muito próxima do uso cardiovascular já conhecido e, portanto, pouco "nova". Além disso, o medicamento está comercializado.

**Para prosseguir, é necessário:**
- Obter da ANVISA a bula com advertências e contraindicações oficiais (lacuna bloqueante para a triagem de segurança).
- Complementar os dados de mecanismo de ação (consulta ao DrugBank).
- Para alopecia: estudos pré-clínicos (por exemplo, modelos de folículo piloso) que testem o efeito da inibição de PDE3, e avaliação de viabilidade de via tópica, já que o uso atual é intravenoso.
- Se o interesse for cardiovascular, priorizar a análise de insuficiência cardíaca aguda e cor pulmonale, com monitoramento hemodinâmico e restrição a uso de curto prazo.

<!-- review:begin br-lic-20261106-milrinone-1 -->

> **Correção de verificação (2026-11-06)**: Texto original: “Para alopecia: estudos pré-clínicos (por exemplo, modelos de folículo piloso) que testem o efeito da inibição de PDE3, e avaliação de viabilidade de via tópica, já que o uso atual é intravenoso. / Definir a situação regulatória: como não há registro válido no Brasil, seria necessário novo registro ou reativação.” Removido: a afirmação de que os registros estariam cancelados, vencidos ou inválidos não correspondia aos dados de registro (dados abertos de medicamentos da ANVISA, em 2026-11-06). Os números atualizados de registros estão no resumo rápido e nas informações de comercialização. Fonte: [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv).

<!-- review:end br-lic-20261106-milrinone-1 -->

<!-- review:begin log -->

## Registro de verificação

Abaixo está o registro de verificação desta página: afirmações conferidas com os dados oficiais de registro (dados abertos de medicamentos da ANVISA). As correções se limitam a fatos básicos; as previsões do modelo, os níveis de evidência e as conclusões não foram reescritos. A frase que dizia não haver dados sobre o mecanismo de ação foi substituída por um trecho da bula oficial ou da base de dados citada (com tradução não oficial).

| Data da verificação | Item | Ação | Fonte |
|------|------|------|------|
| 2026-11-06 | Removido: “Definir a situação regulatória: como não há registro válido no Brasil, seria necessário novo registro ou reativação” | Corrigido (revisado em 2026-11-24; versão anterior guardada no registro) | [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-11-19 | Frase “não há dados sobre o mecanismo de ação” substituída por trecho da bula dos EUA | Frase sobre a falta de dados do mecanismo de ação substituída por um trecho com fonte | [DailyMed: Milrinone Lactate In Dextrose (milrinone lactate) prescribing information, Gland Pharma Limited](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=838da14b-c070-4c09-b088-99e7c64d9964) |
| 2026-11-24 | “Os 3 registros (3 de 3) estão **válidos**” → “Há registros **válidos** e cancelados (números atualizados no resumo rápido)” | Corrigido | [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-11-24 | Removido: “os 3 registros brasileiros (3 de 3) estão válidos e” | Corrigido | [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-12-25 | Resumo dos fatos dos registros da ANVISA no Brasil (contagem sobre 3 registros vigentes) | Seção com fontes acrescentada | [ANVISA — dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |

<!-- review:end log -->

## Aviso de isenção de responsabilidade

Este conteúdo é apenas para fins de pesquisa e não constitui aconselhamento médico.
É necessária validação clínica antes de qualquer aplicação clínica.

---


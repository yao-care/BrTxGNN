---
layout: default
title: Felodipine
parent: Apenas Predição do Modelo (L5)
nav_order: 312
evidence_level: L5
indication_count: 5
last_modified_at: 2026-11-24
description: "Felodipine: nova indicação prevista, Hipertensão pulmonar de mecanismo multifatorial incerto (pulmonary hy… (nível de evidência L5). Indicação original: Anti-hipertensivos – associações medicamentosa"
monitor_inn: "felodipine"
predicted_indications: ["pulmonary hypertension with unclear multifactorial mechanism", "pulmonary hypertension owing to lung disease and/or hypoxia", "malignant hypertensive renal disease", "Braddock syndrome", "chronic pulmonary heart disease"]
---

# Felodipine
{: .fs-9 }

Nível de evidência: **L5** | Indicações previstas: **5** 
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

## Felodipino: Da hipertensão arterial à hipertensão pulmonar de mecanismo multifatorial incerto (previsão do modelo)
{: .text-alpha }

## Resumo em Uma Frase

Felodipino é um bloqueador dos canais de cálcio do tipo di-hidropiridínico, originalmente registrado no Brasil como anti-hipertensivo (associações medicamentosas).
O modelo TxGNN prevê que ele pode ser eficaz para **hipertensão pulmonar de mecanismo multifatorial incerto (pulmonary hypertension with unclear multifactorial mechanism)**, mas atualmente há **0 ensaios clínicos** e **0 publicações** apoiando diretamente esta previsão específica.

> Observação: entre as previsões listadas, a que conta com alguma literatura é o **cor pulmonale crônico** (3 publicações). Ele é discutido ao longo do relatório como alternativa mais bem fundamentada.

## Visão Geral Rápida

| Item | Conteúdo |
|------|------|
| Indicação Original | Anti-hipertensivos – associações medicamentosas |
| Nova Indicação Prevista | Hipertensão pulmonar de mecanismo multifatorial incerto (pulmonary hypertension with unclear multifactorial mechanism) |
| Pontuação de Previsão TxGNN | 0,9991 |
| Nível de Evidência | L5 |
| Situação no Mercado Brasileiro | Comercializado (registros ativos: 1 de 4) |
| Número de Registros | 4 (ativos: 1) |
| Decisão Recomendada | Hold |

## Por que Esta Previsão é Razoável?

Segundo a seção “Mechanism of Action” da bula aprovada pela FDA dos EUA (Prescribing Information) para Felodipine (tradução não oficial): “A felodipina é um membro da classe das di-hidropiridinas de antagonistas dos canais de cálcio (bloqueadores dos canais de cálcio). Ela compete de forma reversível com a nitrendipina e/ou outros bloqueadores dos canais de cálcio pelos sítios de ligação das di-hidropiridinas, bloqueia as correntes de Ca ++ dependentes de voltagem no músculo liso vascular e em células atriais de coelho cultivadas, e bloqueia a contratura induzida por potássio da veia porta de rato.” Texto original em inglês: "Felodipine is a member of the dihydropyridine class of calcium channel antagonists (calcium channel blockers). It reversibly competes with nitrendipine and/or other calcium channel blockers for dihydropyridine binding sites, blocks voltage-dependent Ca ++ currents in vascular smooth muscle and cultured rabbit atrial cells, and blocks potassium-induced contracture of the rat portal vein." ([DailyMed: Felopdipine (felodipine) prescribing information, A-S Medication Solutions](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=129c48eb-29f2-462b-ad8a-b3bf1b193115), versão de 2024-08-07; acessado em 2026-11-19). Segundo informações conhecidas, o felodipino é um bloqueador dos canais de cálcio do tipo L, de seletividade vascular, que relaxa a musculatura lisa dos vasos e provoca vasodilatação. Sua eficácia como anti-hipertensivo é bem estabelecida, e mecanisticamente a vasodilatação poderia ser aplicável à circulação pulmonar.

A relação entre a indicação original e a nova é a redução da resistência vascular. Contudo, a previsão deve ser vista com cautela: os bloqueadores de cálcio só beneficiam um pequeno subgrupo de pacientes com hipertensão arterial pulmonar vasorreativa, e não doenças de mecanismo multifatorial ou incerto. Nesse caso, a pontuação elevada (0,999) é apenas uma previsão computacional.

Outras previsões do modelo seguem o mesmo padrão. Na hipertensão pulmonar por doença pulmonar ou hipoxia, a vasodilatação pode piorar a relação ventilação-perfusão e as trocas gasosas. Na hipertensão renovascular maligna e na doença renal hipertensiva maligna, a previsão é em grande parte uma extensão da indicação anti-hipertensiva já conhecida. Para a síndrome de Braddock, não há racional mecanístico evidente.

## Evidências de Ensaios Clínicos

Atualmente não há ensaios clínicos relacionados registrados.

## Evidências da Literatura

Para a indicação principal (hipertensão pulmonar de mecanismo incerto), atualmente não há literatura relacionada. Abaixo, a literatura disponível para as previsões de menor pontuação, porém com algum suporte:

**Cor pulmonale crônico (pontuação TxGNN 0,9919; nível L4)**

| PMID | Ano | Tipo | Periódico | Principais Achados |
|------|-----|------|------|---------|
| [2838319](https://pubmed.ncbi.nlm.nih.gov/2838319/) | 1988 | Estudo hemodinâmico | Eur Respir J | Em 11 pacientes com DPOC grave, a infusão de felodipino reduziu a resistência vascular pulmonar (18%) e sistêmica (33%) e aumentou o débito cardíaco (33%) e as frações de ejeção ventriculares |
| [2487551](https://pubmed.ncbi.nlm.nih.gov/2487551/) | 1989 | Estudo hemodinâmico agudo | Cardiovasc Drugs Ther | Efeitos agudos do felodipino na hemodinâmica central e no fluxo sanguíneo regional em 10 pacientes com insuficiência cardíaca congestiva grave |
| [3154329](https://pubmed.ncbi.nlm.nih.gov/3154329/) | 1988 | Revisão | Cardiovasc Drugs Ther | Uso e eficácia comparativa dos bloqueadores de cálcio na hipertensão e arritmias supraventriculares |

| PMID | Ano | Tipo | Periódico | Principais Achados |
|------|-----|------|------|---------|
| [7744087](https://pubmed.ncbi.nlm.nih.gov/7744087/) | 1995 | Duplo-cego, randomizado, cruzado (angina estável) | Eur Heart J | Felodipino ER 10 mg e nifedipino SR melhoraram a duração do exercício (66 s e 50 s) em 43 pacientes |
| [1746458](https://pubmed.ncbi.nlm.nih.gov/1746458/) | 1991 | Estudo clínico comparativo | Am J Cardiol | Felodipino 1x/dia comparado a nifedipino 4x/dia em 30 pacientes com angina de Prinzmetal, com monitorização Holter de 24 h |
| [8013514](https://pubmed.ncbi.nlm.nih.gov/8013514/) | 1994 | Estudo clínico | Eur Heart J | Felodipino ER 20 mg/dia em 14 pacientes com angina variante, avaliando a prevenção de isquemia induzida por ergonovina |
| [2909138](https://pubmed.ncbi.nlm.nih.gov/2909138/) | 1989 | Estudo clínico | Am J Cardiol | Efeito do felodipino em crises isquêmicas induzidas por hiperventilação na angina variante (sem resumo disponível) |
| [7728649](https://pubmed.ncbi.nlm.nih.gov/7728649/) | 1995 | Revisão | Can J Cardiol | Os bloqueadores de cálcio são fármacos de primeira escolha na angina de Prinzmetal, devido à ação antivasoespástica |
| [14689111](https://pubmed.ncbi.nlm.nih.gov/14689111/) | 2003 | Revisão | Herz | Terapia diferenciada com antagonistas de cálcio |

Um relato de caso (PMID 15222138, angina de Prinzmetal induzida por nicergolina) não trata do felodipino e foi desconsiderado.

<!-- review:begin br-lt-20261225-felodipine-1 -->

## Ensaios clínicos registrados no Brasil

Esta tabela lista os ensaios clínicos intervencionais registrados no ClinicalTrials.gov que indicam Felodipine como intervenção estudada e que têm pelo menos um centro de pesquisa no Brasil. Ela não é a mesma coisa que a seção “Evidências de Ensaios Clínicos” desta página: aquela seção trata dos ensaios das indicações previstas pelo modelo, sem filtro de país, enquanto esta tabela responde se o medicamento tem ensaios registrados no Brasil. Os títulos dos ensaios e os nomes dos centros são transcritos do registro e não foram traduzidos. O registro de um ensaio não é evidência de que o medicamento funcione para aquela indicação e não altera o nível de evidência nem a recomendação desta página.

| Número de registro | Título do ensaio | Fase | Situação | Participantes | Centro de pesquisa no Brasil | Período |
|------|------|------|------|------|------|------|
| [NCT00905333](https://clinicaltrials.gov/study/NCT00905333) | Evaluation of the Pharmacokinetic Interaction Between Candesartan and Felodipine After Ingestion of a Specific Meal | Phase 1 | Completed | 36 | Research Site | 2008-10 – 2008-11 |

Fonte: ClinicalTrials.gov (filtro AREA[LocationCountry]Brazil AND AREA[StudyType]INTERVENTIONAL); 1 registro encontrado, 1 exibido, em ordem de fase e número de participantes. Consultado em 2026-12-25.

<!-- review:end br-lt-20261225-felodipine-1 -->

## Informações de Comercialização no Brasil

<!-- licenses:begin -->

| Registro | Produto | Empresa detentora | Situação |
|------|------|------|------|
| 116180241 | SELOZOK FIX | ASTRAZENECA DO BRASIL LTDA | Ativo |
| 100470396 | FELODIPINO | SANDOZ DO BRASIL INDÚSTRIA FARMACÊUTICA LTDA | Cancelado |
| 116180074 | SPLENDIL | ASTRAZENECA DO BRASIL LTDA | Cancelado |
| 116180235 | ATACAND COMB | ASTRAZENECA DO BRASIL LTDA | Cancelado |

<!-- licenses:end -->

<!-- review:begin br-lf-20261225-felodipine-1 -->

## Resumo dos fatos dos registros no Brasil

Esta tabela é gerada pelo programa a partir dos dados abertos de medicamentos da ANVISA usados neste relatório. Os dados de Felodipine têm 4 registros: 1 vigente(s) e 3 cancelado(s). Os números da tabela contam apenas os registros vigentes, e o texto da coluna de itens é transcrito da ANVISA, sem tradução.

| Categoria | Item (como consta na ANVISA) | Registros vigentes |
|------|------|------|
| Classe terapêutica | ANTI-HIPERTENSIVOS-ASSOCIACOES MEDICAMENTOSAS | 1 |
| Categoria regulatória | Novo | 1 |
| Composição | Associação | 1 |
| Empresa detentora | 60318797000100 - ASTRAZENECA DO BRASIL LTDA | 1 |

Fonte: dados abertos de medicamentos da ANVISA, conforme os dados usados neste relatório; contagem sobre 1 registro vigente. O programa recalcula esta tabela sempre que os dados de registro mudam. Consultado em 2026-12-25.

<!-- review:end br-lf-20261225-felodipine-1 -->

## Considerações de Segurança

- **Contraindicações segundo o grafo de conhecimento (não extraídas da bula)**: o grafo de conhecimento do TxGNN (PrimeKG) associa o fármaco a relações de contraindicação com, entre outras, doença renal, doença hepática, doença da vesícula biliar, angioedema (inclusive hereditário), neutropenia e agranulocitose, estenose aórtica, estados hipotensivos, cardiomiopatia hipertrófica, infarto do miocárdio, doença arterial coronariana e aterosclerose.
- **Interações medicamentosas**: foram identificadas 246 interações. Entre as listadas, a única de gravidade **maior** é com **dolasetrona**. As de gravidade **moderada** incluem corticosteroides (hidrocortisona, dexametasona, betametasona, budesonida, triancinolona), bupropiona, aprepitanto, morfina, ácido acetilsalicílico, cimetidina, claritromicina, inibidores de SGLT2 (canagliflozina, dapagliflozina, empagliflozina), sulfato de magnésio, dronabinol, nabilona e sais de cálcio.

Para advertências e contraindicações da bula, consulte a bula aprovada, pois esses dados não estavam disponíveis.

## Conclusão e Próximos Passos

**Decisão: Hold**

**Justificativa:**
- A previsão principal (hipertensão pulmonar de mecanismo incerto) tem apenas suporte computacional (L5), sem ensaios ou publicações, e há ressalvas fisiopatológicas (benefício limitado dos bloqueadores de cálcio fora do subgrupo vasorreativo; risco na hipoxia).
- As melhores evidências são para o cor pulmonale crônico (L4, apenas estudos hemodinâmicos agudos), classificado como questão de pesquisa.

<!-- review:begin br-lic-20261106-felodipine-1 -->

> **Correção de verificação (2026-11-06)**: Texto original: “A previsão principal (hipertensão pulmonar de mecanismo incerto) tem apenas suporte computacional (L5), sem ensaios ou publicações, e há ressalvas fisiopatológicas (benefício limitado dos bloqueadores de cálcio fora do subgrupo vasorreativo; risco na hipoxia). Além disso, o único registro brasileiro está cancelado.” Removido: a afirmação de que os registros estariam cancelados, vencidos ou inválidos não correspondia aos dados de registro (dados abertos de medicamentos da ANVISA, em 2026-11-06). Os números atualizados de registros estão no resumo rápido e nas informações de comercialização. Fonte: [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv).

<!-- review:end br-lic-20261106-felodipine-1 -->

**Para prosseguir, é necessário:**
- Dados do mecanismo de ação a partir do DrugBank
- Bula do ANVISA com advertências e contraindicações (lacuna bloqueante para a triagem de segurança)
- Confirmação do desenho dos estudos (randomização, desfechos) na angina de Prinzmetal e definição de vantagem frente aos bloqueadores de cálcio já disponíveis
- Avaliação da viabilidade regulatória e comercial
- Se houver interesse em hipertensão pulmonar, evidências específicas (ensaios) em subgrupos vasorreativos e avaliação da via de administração e formulação

<!-- review:begin br-lic-20261106-felodipine-2 -->

> **Correção de verificação (2026-11-06)**: Texto original: “Avaliação da viabilidade regulatória e comercial, dado que o registro está cancelado” Removido: a afirmação de que os registros estariam cancelados, vencidos ou inválidos não correspondia aos dados de registro (dados abertos de medicamentos da ANVISA, em 2026-11-06). Os números atualizados de registros estão no resumo rápido e nas informações de comercialização. Fonte: [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv).

<!-- review:end br-lic-20261106-felodipine-2 -->

<!-- review:begin log -->

## Registro de verificação

Abaixo está o registro de verificação desta página: afirmações conferidas com os dados oficiais de registro (dados abertos de medicamentos da ANVISA). As correções se limitam a fatos básicos; as previsões do modelo, os níveis de evidência e as conclusões não foram reescritos. A frase que dizia não haver dados sobre o mecanismo de ação foi substituída por um trecho da bula oficial ou da base de dados citada (com tradução não oficial).

| Data da verificação | Item | Ação | Fonte |
|------|------|------|------|
| 2026-11-06 | Removido: “Além disso, o único registro brasileiro está cancelado” | Corrigido (revisado em 2026-11-24; versão anterior guardada no registro) | [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-11-06 | Removido: “dado que o registro está cancelado” | Corrigido (revisado em 2026-11-24; versão anterior guardada no registro) | [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-11-19 | Frase “não há dados sobre o mecanismo de ação” substituída por trecho da bula dos EUA | Frase sobre a falta de dados do mecanismo de ação substituída por um trecho com fonte | [DailyMed: Felopdipine (felodipine) prescribing information, A-S Medication Solutions](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=129c48eb-29f2-462b-ad8a-b3bf1b193115) |
| 2026-12-25 | Resumo dos fatos dos registros da ANVISA no Brasil (contagem sobre 1 registro vigente) | Seção com fontes acrescentada | [ANVISA — dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-12-25 | Ensaios registrados no Brasil: 1 (selecionados no ClinicalTrials.gov pelo país do centro de pesquisa) | Seção com fontes acrescentada | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Aviso de isenção de responsabilidade

Este conteúdo é apenas para fins de pesquisa e não constitui aconselhamento médico.
É necessária validação clínica antes de qualquer aplicação clínica.

---


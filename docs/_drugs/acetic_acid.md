---
layout: default
title: Acetic Acid
parent: Apenas Predição do Modelo (L5)
nav_order: 20
evidence_level: L5
indication_count: 9
last_modified_at: 2026-12-01
description: "Acetic Acid: nova indicação prevista, Transtorno pós-bacteriano (post-bacterial disorder) (nível de evidência L5). No Brasil, registros na ANVISA: 4 (ativos: 4)"
monitor_inn: "acetic acid"
predicted_indications: ["post-bacterial disorder", "postinfectious vasculitis", "post-infectious syndrome", "Chagas cardiomyopathy", "infective urethral stricture", "infection-related hemolytic uremic syndrome", "drug-induced osteoporosis", "pityriasis simplex", "tinea corporis"]
---

# Acetic Acid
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

## Ácido acético: De produtos para hemodiálise a transtorno pós-bacteriano
{: .text-alpha }

## Resumo em Uma Frase

O ácido acético é um componente de concentrados ácidos para hemodiálise, registrados na ANVISA como "produtos para hemodiálise".
O modelo TxGNN prevê que pode ser eficaz para **transtorno pós-bacteriano (post-bacterial disorder)**,
mas atualmente há **0 ensaios clínicos** e **0 publicações** apoiando esta direção específica. Trata-se apenas de uma previsão computacional.

<!-- review:begin br-lic-20261201y-acetic_acid-3 -->

> **Nota de verificação (2026-12-01)**: A indicação original citada neste trecho é a de um produto com vários componentes (FARMARIN CPHD), no qual Acetic Acid é apenas um componente; não é uma indicação aprovada do próprio fármaco (ver o resumo rápido). Fonte: [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv).

<!-- review:end br-lic-20261201y-acetic_acid-3 -->

## Visão Geral Rápida

| Item | Conteúdo |
|------|------|
| Indicação Original | Não consta nos dados locais |
| Nova Indicação Prevista | Transtorno pós-bacteriano (post-bacterial disorder) |
| Pontuação de Previsão TxGNN | 0,9998 |
| Nível de Evidência | L5 |
| Situação no Mercado Brasileiro | Comercializado (registros ativos: 4 de 4) |
| Número de Registros | 4 (ativos: 4) |
| Decisão Recomendada | Hold |

<!-- review:begin br-lic-20261201y-acetic_acid-1 -->

> **Correção de verificação (2026-12-01)**: Texto original: “Indicação Original / Produtos para hemodiálise” O texto anterior era a classe/indicação de um produto com vários componentes (FARMARIN CPHD), no qual Acetic Acid é apenas um dos componentes; os dados locais não têm produto próprio deste fármaco com indicação. Fonte: [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv).

<!-- review:end br-lic-20261201y-acetic_acid-1 -->

## Por que Esta Previsão é Razoável?

Segundo a seção “Clinical Pharmacology” da bula aprovada pela FDA dos EUA (Prescribing Information) para Acetic Acid (tradução não oficial): “O ácido acético é antibacteriano e antifúngico; o propilenoglicol é hidrofílico e proporciona baixa tensão superficial; o cloreto de benzetônio é um agente tensoativo que promove o contato da solução com os tecidos.” Texto original em inglês: "Acetic acid is antibacterial and antifungal; propylene glycol is hydrophilic and provides a low surface tension; benzethonium chloride is a surface active agent that promotes contact of the solution with tissues." ([DailyMed: acetic acid prescribing information, A-S Medication Solutions](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=c1c28375-9b03-4590-9d39-ab28403da93d), versão de 2026-03-18; acessado em 2026-11-19). Segundo informações conhecidas, o ácido acético faz parte de concentrados ácidos para hemodiálise, nos quais atua como acidificante/tampão do dialisato. Isso é muito diferente de qualquer uso anti-infeccioso ou imunomodulador.

O ácido acético possui atividade antibacteriana geral, o que poderia sugerir alguma relação com condições "pós-bacterianas". Porém, com os dados compilados para este relatório, não é possível estabelecer um vínculo mecanístico específico entre o fármaco e as sequelas pós-bacterianas. A similaridade com a indicação original ainda está pendente de análise.

As demais previsões do modelo (todas com pontuação acima de 99%) também não têm respaldo clínico, com uma exceção parcial: a **tinea corporis**, que tem plausibilidade como antifúngico tópico (veja abaixo).

## Evidências de Ensaios Clínicos

Atualmente não há ensaios clínicos relacionados registrados.

## Evidências da Literatura

Para a indicação principal (transtorno pós-bacteriano), atualmente não há literatura relacionada.

### Outras indicações previstas com alguma literatura

**Síndrome pós-infecciosa (post-infectious syndrome)** – pontuação 0,9998, nível L5

| PMID | Ano | Tipo | Periódico | Principais Achados |
|------|-----|------|------|---------|
| [20848144](https://pubmed.ncbi.nlm.nih.gov/20848144/) | 2011 | Revisão sistemática | J Gastroenterol | Revisa modelos animais de síndrome do intestino irritável pós-infecciosa; trata da modelagem da doença, não do tratamento com ácido acético |

**Tinea corporis** – pontuação 0,9925, nível L4 (Pergunta de pesquisa)

| PMID | Ano | Tipo | Periódico | Principais Achados |
|------|-----|------|------|---------|
| [20996178](https://pubmed.ncbi.nlm.nih.gov/20996178/) | 1946 | Relato clínico histórico | JAMA | Tratamento de tinea capitis com iodo especial e ácido acético diluído |
| [20983383](https://pubmed.ncbi.nlm.nih.gov/20983383/) | 1946 | Relato clínico histórico | Arch Dermatol Syphilol | Mesmo tema: tinea capitis com iodo e ácido acético diluído |
| [20256868](https://pubmed.ncbi.nlm.nih.gov/20256868/) | 1947 | Série de casos histórica | Urol Cutaneous Rev | Resultados em série maior de pacientes com tinea capitis |
| [13616002](https://pubmed.ncbi.nlm.nih.gov/13616002/) | 1958 | Relato clínico histórico | Vestn Dermatol Venerol | Epidermofitose do pé tratada com concentrações crescentes de ácido acético |
| [26857689](https://pubmed.ncbi.nlm.nih.gov/26857689/) | 2016 | Estudo in vitro | Mycoses | Avaliação de produtos antifúngicos tópicos em modelo de onicomicose |
| [31049344](https://pubmed.ncbi.nlm.nih.gov/31049344/) | 2019 | Relato clínico | Skin Appendage Disord | Peeling químico como alternativa aos antifúngicos orais em onicomicose |
| [37256034](https://pubmed.ncbi.nlm.nih.gov/37256034/) | 2023 | Série de casos (sinal de segurança) | Arch Plast Surg | Queimaduras causadas por remédios populares coreanos, sinalizando risco do uso tópico não controlado |

Observação: as demais referências levantadas para tinea corporis (estudos com *Lactobacillus*, produtos de fermentação e método analítico do tolnaftato) são indiretas ou não relevantes e não foram listadas.

<!-- review:begin br-lt-20261225-acetic_acid-1 -->

## Ensaios clínicos registrados no Brasil

Esta tabela lista os ensaios clínicos intervencionais registrados no ClinicalTrials.gov que indicam Acetic Acid como intervenção estudada e que têm pelo menos um centro de pesquisa no Brasil. Ela não é a mesma coisa que a seção “Evidências de Ensaios Clínicos” desta página: aquela seção trata dos ensaios das indicações previstas pelo modelo, sem filtro de país, enquanto esta tabela responde se o medicamento tem ensaios registrados no Brasil. Os títulos dos ensaios e os nomes dos centros são transcritos do registro e não foram traduzidos. O registro de um ensaio não é evidência de que o medicamento funcione para aquela indicação e não altera o nível de evidência nem a recomendação desta página.

| Número de registro | Título do ensaio | Fase | Situação | Participantes | Centro de pesquisa no Brasil | Período |
|------|------|------|------|------|------|------|
| [NCT02335372](https://clinicaltrials.gov/study/NCT02335372) | Cervical Cancer Screening Study in Brazil | N/A | Completed | 300 | Barretos Cancer Hospital | 2013-06 – 2021-10-07 |

Fonte: ClinicalTrials.gov (filtro AREA[LocationCountry]Brazil AND AREA[StudyType]INTERVENTIONAL); 1 registro encontrado, 1 exibido, em ordem de fase e número de participantes. Consultado em 2026-12-25.

<!-- review:end br-lt-20261225-acetic_acid-1 -->

## Informações de Comercialização no Brasil

<!-- licenses:begin -->

| Registro | Produto | Situação |
|------|------|------|
| 110850041 | FARMACE CPHD - FRAÇÃO ÁCIDA COM CÁLCIO 2,5 MEQ/L | Ativo |
| 110850045 | FRAÇÃO ÁCIDA CA ++ 3,0 MEQ/L 1:44 | Ativo |
| 116880004 | FARMARIN CPHD | Ativo |
| 116880014 | CPHD - CONCENTRADO ÁCIDO PARA HEMODIÁLISE SEM GLICOSE | Ativo |

<!-- licenses:end -->

<!-- review:begin br-lf-20261225-acetic_acid-1 -->

## Resumo dos fatos dos registros no Brasil

Esta tabela é gerada pelo programa a partir dos dados abertos de medicamentos da ANVISA usados neste relatório. Os dados de Acetic Acid têm 4 registros: 4 vigente(s) e 0 cancelado(s). Os números da tabela contam apenas os registros vigentes, e o texto da coluna de itens é transcrito da ANVISA, sem tradução.

| Categoria | Item (como consta na ANVISA) | Registros vigentes |
|------|------|------|
| Classe terapêutica | PRODUTOS PARA HEMODIALISE | 4 |

Fonte: dados abertos de medicamentos da ANVISA, conforme os dados usados neste relatório; contagem sobre 4 registros vigentes. O programa recalcula esta tabela sempre que os dados de registro mudam. Consultado em 2026-12-25.

<!-- review:end br-lf-20261225-acetic_acid-1 -->

## Considerações de Segurança

- **Contraindicações segundo o grafo de conhecimento (não da bula)**: porfiria hereditária, doença do metabolismo da porfirina, porfiria, infecção por herpes simples e herpes zóster geniculado. Esses dados vêm de relações do grafo de conhecimento e precisam ser confirmados em fontes regulatórias.
- **Sinal de segurança na literatura**: queimaduras por uso tópico não controlado de remédios populares (PMID 37256034), relevante caso se considere uso tópico em tinea corporis.
- **Interações medicamentosas**: nenhuma interação encontrada nos dados consultados.

Consulte a bula para as demais informações de segurança.

## Conclusão e Próximos Passos

**Decisão: Hold**

**Justificativa:**
- A previsão principal (transtorno pós-bacteriano) e as demais previsões de maior pontuação carecem de ensaios clínicos e literatura (nível L5), e não há mecanismo plausível identificado. Além disso, o medicamento tem registros na ANVISA (situação e números atualizados no resumo rápido e na tabela de registros).
- A única linha com algum respaldo é o uso tópico em tinea corporis (L4, "Pergunta de pesquisa"), baseado em relatos históricos e estudos in vitro, mas sem estudos controlados modernos.

<!-- review:begin br-lic-20261201s-acetic_acid-1 -->

> **Correção de verificação (2026-12-01)**: Texto original: “Além disso, o medicamento é comercializado no Brasil, com 4 registros válidos de 4.” Removidos números ou situação fixos dos registros (revisão de 2026-12-01): mudam com os dados semanais da ANVISA; os números e a situação atualizados estão no resumo rápido e na tabela de registros da seção de comercialização. Fonte: [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv).

<!-- review:end br-lic-20261201s-acetic_acid-1 -->

**Para prosseguir, é necessário:**
- Obter a bula na ANVISA (advertências e contraindicações), pois esta lacuna impede a triagem de segurança.
- Obter o mecanismo de ação na DrugBank para analisar o vínculo mecanístico.
- Avaliar a compatibilidade de via de administração (hoje pendente), especialmente a via tópica para tinea corporis, já que o produto original é um concentrado para diálise e não de uso direto no paciente.
- Se for priorizada a tinea corporis: revisar a literatura de forma sistemática e definir concentração, formulação e perfil de segurança cutânea (risco de queimaduras) antes de qualquer estudo clínico.
- Esclarecer a situação regulatória.

<!-- review:begin br-lic-20261106-acetic_acid-1 -->

> **Correção de verificação (2026-11-06)**: Texto original: “Esclarecer a situação regulatória, dado que não há registro válido no Brasil.” Removido: a afirmação de que os registros estariam cancelados, vencidos ou inválidos não correspondia aos dados de registro (dados abertos de medicamentos da ANVISA, em 2026-11-06). Os números atualizados de registros estão no resumo rápido e nas informações de comercialização. Fonte: [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv).

<!-- review:end br-lic-20261106-acetic_acid-1 -->

<!-- review:begin log -->

## Registro de verificação

Abaixo está o registro de verificação desta página: afirmações conferidas com os dados oficiais de registro (dados abertos de medicamentos da ANVISA). As correções se limitam a fatos básicos; as previsões do modelo, os níveis de evidência e as conclusões não foram reescritos. A frase que dizia não haver dados sobre o mecanismo de ação foi substituída por um trecho da bula oficial ou da base de dados citada (com tradução não oficial).

| Data da verificação | Item | Ação | Fonte |
|------|------|------|------|
| 2026-11-06 | Removido: “dado que não há registro válido no Brasil” | Corrigido (revisado em 2026-11-24; versão anterior guardada no registro) | [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-11-19 | Frase “não há dados sobre o mecanismo de ação” substituída por trecho da bula dos EUA | Frase sobre a falta de dados do mecanismo de ação substituída por um trecho com fonte | [DailyMed: acetic acid prescribing information, A-S Medication Solutions](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=c1c28375-9b03-4590-9d39-ab28403da93d) |
| 2026-12-01 | „Além disso, o medicamento é comercializado no Brasil, com 4 registros válidos de 4.“ → „Além disso, o medicamento tem registros na ANVISA (situação e números atualizados no resum“ | Corrigido | [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-12-01 | Indicação Original: «Produtos para hemodiálise» → «Não consta nos dados locais» | Corrigido | [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-12-01 | description: «Produtos para hemodiálise» → «Não consta nos dados locais» | Corrigido | [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-12-01 | note: O ácido acético é um componente de conce | Nota acrescentada | [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-12-25 | Resumo dos fatos dos registros da ANVISA no Brasil (contagem sobre 4 registros vigentes) | Seção com fontes acrescentada | [ANVISA — dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-12-25 | Ensaios registrados no Brasil: 1 (selecionados no ClinicalTrials.gov pelo país do centro de pesquisa) | Seção com fontes acrescentada | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Aviso de isenção de responsabilidade

Este conteúdo é apenas para fins de pesquisa e não constitui aconselhamento médico.
É necessária validação clínica antes de qualquer aplicação clínica.

---


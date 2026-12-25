---
layout: default
title: Citric Acid
parent: Apenas Predição do Modelo (L5)
nav_order: 225
evidence_level: L5
indication_count: 8
last_modified_at: 2026-12-01
monitor_inn: "citric acid"
predicted_indications: ["stomach disease", "pharyngitis", "acute laryngopharyngitis", "postgastrectomy syndrome", "nasal cavity disease", "papillary conjunctivitis", "blepharoconjunctivitis", "rhinitis"]
description: "Citric Acid: nova indicação prevista, doença gástrica (stomach disease) (nível de evidência L5). No Brasil, registros na ANVISA: 11 (ativos: 11)"
---

# Citric Acid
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

## Citric Acid: doença gástrica (stomach disease)
{: .text-alpha }

## Resumo em Uma Frase

O ácido cítrico é um composto usado em formulações de antiácidos, laxantes e outros produtos registrados no Brasil.
O modelo TxGNN prevê que pode ser útil para **doença gástrica (stomach disease)**, mas atualmente há **0 ensaios clínicos** e **nenhuma publicação que teste o ácido cítrico como tratamento** dessa condição. O nível de evidência é **L5**.

## Visão Geral Rápida

| Item | Conteúdo |
|------|------|
| Indicação Original | Não consta nos dados locais |
| Nova Indicação Prevista | doença gástrica (stomach disease) |
| Pontuação de Previsão TxGNN | 0.9974 |
| Nível de Evidência | L5 |
| Situação no Mercado Brasileiro | Comercializado (registros ativos: 11 de 11) |
| Número de Registros | 11 (ativos: 11) |
| Decisão Recomendada | Hold |

<!-- review:begin br-lic-20261201y-citric_acid-1 -->

> **Correção de verificação (2026-12-01)**: Texto original: “Indicação Original / ANTICONVULSIVANTES; ANTIACIDO; LAXANTES IRRITANTES OU ESTIMULANTES; ANTIACIDOS E ANTIULCEROSOS SIMPLES” O texto anterior era a classe/indicação de um produto com vários componentes (SONRISAL), no qual Citric Acid é apenas um dos componentes; os dados locais não têm produto próprio deste fármaco com indicação. Fonte: [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv).

<!-- review:end br-lic-20261201y-citric_acid-1 -->

## Por que Esta Previsão é Razoável?

Segundo a seção “Mechanism of Action” da bula aprovada pela FDA dos EUA (Prescribing Information) para sodium picosulfate, magnesium oxide, and anhydrous citric acid (associação que contém Citric Acid) (tradução não oficial): “O óxido de magnésio e o ácido cítrico reagem para formar citrato de magnésio em solução, que é um agente osmótico que faz com que a água seja retida no trato gastrointestinal.” Texto original em inglês: "Magnesium oxide and citric acid react to create magnesium citrate in solution, which is an osmotic agent that causes water to be retained within the gastrointestinal tract." ([DailyMed: Clenpiq (sodium picosulfate, magnesium oxide, and anhydrous citric acid) prescribing information, Ferring Pharmaceuticals Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=e95fff66-4ec0-4001-a727-33e66a5ec7d5), versão de 2026-04-15; acessado em 2026-11-19). Sabe-se que ele costuma entrar em formulações efervescentes e tamponantes, em que atua como acidulante ou componente tamponante, geralmente associado a bicarbonato.

Essa proximidade com produtos de uso gástrico explica por que o modelo aponta uma ligação com doenças do estômago. Trata-se, porém, de uma associação computacional: a pontuação alta não equivale a demonstração de eficácia, e o papel do ácido cítrico nessas formulações é, em geral, de coadjuvante.

## Evidências de Ensaios Clínicos

Atualmente não há ensaios clínicos relacionados registrados.

## Evidências da Literatura

Nenhum dos estudos recuperados avalia o ácido cítrico como tratamento de doença gástrica. Os mais próximos são listados abaixo.

| PMID | Ano | Tipo | Periódico | Principais Achados |
|------|-----|------|------|---------|
| [31505905](https://pubmed.ncbi.nlm.nih.gov/31505905/) | 2019 | Estudo diagnóstico | Gut and Liver | Discute o uso de uma refeição com ácido cítrico para aumentar a acurácia do teste respiratório com ureia 13C; é auxiliar diagnóstico, não tratamento |
| [30970440](https://pubmed.ncbi.nlm.nih.gov/30970440/) | 2019 | Estudo clínico | Gut and Liver | Avalia o efeito do ácido cítrico na acurácia do teste respiratório após erradicação do H. pylori em região com alta prevalência de gastrite atrófica |
| [15854177](https://pubmed.ncbi.nlm.nih.gov/15854177/) | 2005 | Estudo clínico | Aliment Pharmacol Ther | Compara ácidos orgânicos (cítrico, málico e ascórbico) sobre a atividade da urease intragástrica |
| [2072799](https://pubmed.ncbi.nlm.nih.gov/2072799/) | 1991 | Revisão | Med Clin North Am | Dieta e nutrição na doença ulcerosa; não apoia dietas restritivas na úlcera péptica |
| [9889978](https://pubmed.ncbi.nlm.nih.gov/9889978/) | 1998 | Revisão | Adv Microb Physiol | Fisiologia e metabolismo do Helicobacter pylori; sem avaliação terapêutica do ácido cítrico |
| [35900644](https://pubmed.ncbi.nlm.nih.gov/35900644/) | 2022 | Observacional | Metabolomics | Níveis séricos elevados de ácido cítrico e L-carnitina antes do câncer gástrico em coreanos; achado de biomarcador, não terapêutico |

<!-- review:begin br-lt-20261225-citric_acid-1 -->

## Ensaios clínicos registrados no Brasil

Esta tabela lista os ensaios clínicos intervencionais registrados no ClinicalTrials.gov que indicam Citric Acid como intervenção estudada e que têm pelo menos um centro de pesquisa no Brasil. Ela não é a mesma coisa que a seção “Evidências de Ensaios Clínicos” desta página: aquela seção trata dos ensaios das indicações previstas pelo modelo, sem filtro de país, enquanto esta tabela responde se o medicamento tem ensaios registrados no Brasil. Os títulos dos ensaios e os nomes dos centros são transcritos do registro e não foram traduzidos. O registro de um ensaio não é evidência de que o medicamento funcione para aquela indicação e não altera o nível de evidência nem a recomendação desta página.

| Número de registro | Título do ensaio | Fase | Situação | Participantes | Centro de pesquisa no Brasil | Período |
|------|------|------|------|------|------|------|
| [NCT02386449](https://clinicaltrials.gov/study/NCT02386449) | A Study Comparing Picoprep With Mannitol and Bisacodyl for Colon Cleansing in Preparation for Colonoscopy | Phase 4 | Completed | 184 | Hospital das Clínicas da Faculdade de Medicina da Universidade de São Paulo (there may be other sites in this country) | 2015-02 – 2015-12 |
| [NCT01012349](https://clinicaltrials.gov/study/NCT01012349) | Efficacy and Safety Clinical Trial of the Combination of Acetylsalicylic Acid, Sodium Bicarbonate and Citric Acid, Produced by Geolab Pharmaceutical I… | Phase 2/3 | Unknown | 152 | Lal Clinica Pesquisa E Desenvolvimento Ltda | 2011-02 – 2011-08 |
| [NCT02259543](https://clinicaltrials.gov/study/NCT02259543) | Root Biomodification With Citric Acid and Tetracycline Improves the Outcomes of Root Coverage | N/A | Completed | 36 | School of Dentistry at Bauru- University of São Paulo; Clinics of Periodontics | 2011-08 – 2013-03 |
| [NCT03095378](https://clinicaltrials.gov/study/NCT03095378) | Evaluation of Root Coverage by Connective Graft and Different Root Conditioning Methods | N/A | Completed | 14 | Bauru School of Dentistry | 2014-03-10 – 2017-03-10 |

Fonte: ClinicalTrials.gov (filtro AREA[LocationCountry]Brazil AND AREA[StudyType]INTERVENTIONAL); 4 registros encontrados, 4 exibidos, em ordem de fase e número de participantes. Consultado em 2026-12-25.

<!-- review:end br-lt-20261225-citric_acid-1 -->

## Informações de Comercialização no Brasil

Os registros são de produtos de ingrediente único; a situação de cada um está na tabela abaixo e os números atualizados, no resumo rápido.

<!-- review:begin br-lic-20261201s-citric_acid-1 -->

> **Correção de verificação (2026-12-01)**: Texto original: “Há 11 registros, todos válidos, de produtos de ingrediente único.” Removidos números ou situação fixos dos registros (revisão de 2026-12-01): mudam com os dados semanais da ANVISA; os números e a situação atualizados estão no resumo rápido e na tabela de registros da seção de comercialização. Fonte: [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv).

<!-- review:end br-lic-20261201s-citric_acid-1 -->

<!-- licenses:begin -->

| Registro | Produto | Situação |
|------|------|------|
| 104810124 | DIGIAZIA | Ativo |
| 104971402 | FRUTAXX | Ativo |
| 128760019 | PICOPREP | Ativo |
| 143810164 | FRUSALT | Ativo |
| 143810302 | FRUMAGNA | Ativo |
| 154230185 | STOMALIV | Ativo |
| 156510018 | ZYVALPREX | Ativo |
| 178170039 | ESTOMAZIL | Ativo |
| 192900002 | SAL DE ANDREWS | Ativo |
| 192900003 | SAL DE FRUTA ENO | Ativo |
| 192900011 | SONRISAL | Ativo |

<!-- licenses:end -->

<!-- review:begin br-lic-20261124b-citric_acid-1 -->

> **Correção de verificação (2026-11-24)**: Texto original: “A lista mostra apenas 5 dos 11 registros.” Removido: a frase descrevia quantos registros a tabela antiga mostrava; a tabela de registros desta seção agora é gerada por programa a partir dos dados abertos de medicamentos da ANVISA (os ativos primeiro), e os números atualizados estão no resumo rápido. Fonte: [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv).

<!-- review:end br-lic-20261124b-citric_acid-1 -->

<!-- review:begin br-lf-20261225-citric_acid-1 -->

## Resumo dos fatos dos registros no Brasil

Esta tabela é gerada pelo programa a partir dos dados abertos de medicamentos da ANVISA usados neste relatório. Os dados de Citric Acid têm 11 registros: 11 vigente(s) e 0 cancelado(s). Os números da tabela contam apenas os registros vigentes, e o texto da coluna de itens é transcrito da ANVISA, sem tradução.

| Categoria | Item (como consta na ANVISA) | Registros vigentes |
|------|------|------|
| Classe terapêutica | ANTIACIDO | 7 |
| Classe terapêutica | ANTICONVULSIVANTES | 1 |
| Classe terapêutica | LAXANTES IRRITANTES OU ESTIMULANTES | 1 |
| Classe terapêutica | ANTIACIDOS E ANTIULCEROSOS SIMPLES | 1 |

Fonte: dados abertos de medicamentos da ANVISA, conforme os dados usados neste relatório; contagem sobre 11 registros vigentes. O programa recalcula esta tabela sempre que os dados de registro mudam. Consultado em 2026-12-25.

<!-- review:end br-lf-20261225-citric_acid-1 -->

## Considerações de Segurança

- **Interações medicamentosas** (15 registradas): a mais relevante é com o **hidróxido de alumínio (gravidade maior)**. As demais são de gravidade moderada e envolvem quinolonas: cinoxacino, ciprofloxacino, enoxacino, gatifloxacino, gemifloxacino, levofloxacino, lomefloxacino, moxifloxacino, ácido nalidíxico, norfloxacino, ofloxacino, trovafloxacino, grepafloxacino e esparfloxacino.
- **Condições de atenção**: os dados compilados associam o fármaco a precaução em hipertensão, doença renal (incluindo anúria e insuficiência renal), doença hepática, insuficiência cardíaca congestiva, insuficiência adrenal, úlcera péptica, gota, hipercalcemia, nefrocalcinose, distúrbios do fósforo, trombocitopenia, hemofilia e diarreia crônica. Essas informações não vêm de texto de bula e devem ser confirmadas na bula.

Os avisos e contraindicações da bula aprovada pela ANVISA não estavam disponíveis; consulte a bula.

## Conclusão e Próximos Passos

**Decisão: Hold**

**Justificativa:**
- A previsão do modelo é forte (0,9974), mas nenhum estudo testa o ácido cítrico como tratamento de doença gástrica, e não há ensaios clínicos. O nível de evidência é L5.

**Para prosseguir, é necessário:**
- Dados de mecanismo de ação do ácido cítrico no contexto gástrico
- Estudos que avaliem diretamente o ácido cítrico (e não como auxiliar diagnóstico) em doenças do estômago
- Bula completa com advertências e contraindicações
- Definição mais precisa de qual condição gástrica seria o alvo, já que "doença gástrica" é um termo amplo

<!-- review:begin log -->

## Registro de verificação

Abaixo está o registro de verificação desta página: afirmações conferidas com os dados oficiais de registro (dados abertos de medicamentos da ANVISA). As correções se limitam a fatos básicos; as previsões do modelo, os níveis de evidência e as conclusões não foram reescritos. A frase que dizia não haver dados sobre o mecanismo de ação foi substituída por um trecho da bula oficial ou da base de dados citada (com tradução não oficial).

| Data da verificação | Item | Ação | Fonte |
|------|------|------|------|
| 2026-11-19 | Frase “não há dados sobre o mecanismo de ação” substituída por trecho da bula dos EUA | Frase sobre a falta de dados do mecanismo de ação substituída por um trecho com fonte | [DailyMed: Clenpiq (sodium picosulfate, magnesium oxide, and anhydrous citric acid) prescribing information, Ferring Pharmaceuticals Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=e95fff66-4ec0-4001-a727-33e66a5ec7d5) |
| 2026-11-24 | Removido: “A lista mostra apenas 5 dos 11 registros.” | Corrigido | [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-12-01 | „Há 11 registros, todos válidos, de produtos de ingrediente único.“ → „Os registros são de produtos de ingrediente único; a situação de cada um está na tabela ab“ | Corrigido | [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-12-01 | Indicação Original: «ANTICONVULSIVANTES; ANTIACIDO; LAXANTES » → «Não consta nos dados locais» | Corrigido | [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-12-01 | description: «ANTICONVULSIVANTES» → «Não consta nos dados locais» | Corrigido | [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-12-25 | Resumo dos fatos dos registros da ANVISA no Brasil (contagem sobre 11 registros vigentes) | Seção com fontes acrescentada | [ANVISA — dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-12-25 | Ensaios registrados no Brasil: 4 (selecionados no ClinicalTrials.gov pelo país do centro de pesquisa) | Seção com fontes acrescentada | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Aviso de isenção de responsabilidade

Este conteúdo é apenas para fins de pesquisa e não constitui aconselhamento médico.
É necessária validação clínica antes de qualquer aplicação clínica.

---


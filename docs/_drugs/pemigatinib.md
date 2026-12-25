---
layout: default
title: Pemigatinib
parent: Apenas Predição do Modelo (L5)
nav_order: 515
evidence_level: L5
indication_count: 9
last_modified_at: 2026-11-24
monitor_inn: "pemigatinib"
predicted_indications: ["multiple endocrine neoplasia", "amenorrhea (disease)", "HER2 positive breast carcinoma", "cytomegalovirus infection", "infectious bovine rhinotracheitis", "malignant catarrh", "amyotrophic lateral sclerosis", "amyotrohpic lateral sclerosis type 22", "axial spondylometaphyseal dysplasia"]
description: "Pemigatinib: nova indicação prevista, Neoplasia Endócrina Múltipla (multiple endocrine neoplasia) (nível de evidência L5). Indicação original: OUTROS ANTINEOPLASICOS"
---

# Pemigatinib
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

## Pemigatinib: Neoplasia Endócrina Múltipla (multiple endocrine neoplasia)
{: .text-alpha }

## Resumo em Uma Frase

Pemigatinibe é um inibidor de quinase antineoplásico, registrado no Brasil na categoria "outros antineoplásicos".
O modelo TxGNN prevê que pode ser eficaz para **Neoplasia Endócrina Múltipla (Multiple Endocrine Neoplasia)**, mas atualmente há **0 ensaios clínicos** e **0 publicações** apoiando esta direção específica; trata-se apenas de uma previsão do modelo.

## Visão Geral Rápida

| Item | Conteúdo |
|------|------|
| Indicação Original | OUTROS ANTINEOPLASICOS |
| Nova Indicação Prevista | Neoplasia Endócrina Múltipla (multiple endocrine neoplasia) |
| Pontuação de Previsão TxGNN | 0.9971 |
| Nível de Evidência | L5 |
| Situação no Mercado Brasileiro | Comercializado (registros ativos: 1 de 1) |
| Número de Registros | 1 (ativos: 1) |
| Decisão Recomendada | Hold |

## Por que Esta Previsão é Razoável?

Segundo a seção “Mechanism of Action” da bula aprovada pela FDA dos EUA (Prescribing Information) para Pemigatinib (tradução não oficial): “O pemigatinibe é um inibidor de quinase de molécula pequena que tem como alvo FGFR1, 2 e 3, com valores de IC 50 inferiores a 2 nM. O pemigatinibe também inibiu o FGFR4 in vitro em uma concentração aproximadamente 100 vezes maior do que aquelas que inibem FGFR1, 2 e 3.” Texto original em inglês: "Pemigatinib is a small molecule kinase inhibitor that targets FGFR1, 2 and 3 with IC 50 values of less than 2 nM. Pemigatinib also inhibited FGFR4 in vitro at a concentration approximately 100 times higher than those that inhibit FGFR1, 2, and 3." ([DailyMed: Pemazyre (pemigatinib) prescribing information, Incyte Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=9e1f2222-1d89-4e63-989c-ccebe2ab1eb4), versão de 2026-06-09; acessado em 2026-11-19). Segundo informações conhecidas, o pemigatinibe é um inibidor seletivo dos receptores do fator de crescimento de fibroblastos (FGFR1-3), utilizado como antineoplásico.

A sinalização FGF/FGFR já foi associada a alguns tumores endócrinos. No entanto, não há ligação direta estabelecida com os principais genes causadores da neoplasia endócrina múltipla (MEN1, RET, CDKN1B). A relação com a indicação original é, portanto, apenas de natureza geral (ambas são doenças tumorais), e a previsão permanece sem comprovação.

**Outras previsões do modelo (todas L5, sem ensaios clínicos):**

- **Câncer de mama HER2 positivo (0.9949)**: biologicamente plausível, pois a sinalização de FGFR é uma via descrita de resistência a terapias anti-HER2 e endócrinas, o que poderia justificar pesquisas em combinação. Há uma publicação, mas é uma revisão geral de inibidores de quinase aprovados, sem evidência específica para a indicação.
- **Esclerose lateral amiotrófica e variantes (0.9941 a 0.9925)**: a direção do efeito é incerta, pois a sinalização de FGF costuma ser neurotrófica e sua inibição poderia ser desfavorável. A exposição no sistema nervoso central não está estabelecida. As variantes são redundantes entre si.
- **Displasia espondilometafisária axial (0.9925)**: vínculo mecanístico fraco, pois a doença está associada a variantes do gene CFAP410, e não do FGFR; além disso, há preocupações de segurança em esqueleto em crescimento.
- **Amenorreia, infecção por citomegalovírus, rinotraqueíte infecciosa bovina e catarro maligno**: os escores vêm do modelo TxGNN (aprendizado profundo) e provavelmente refletem semelhanças que o modelo aprendeu entre doenças relacionadas, não evidência biológica, ou sinais de eventos adversos, sem racional terapêutico plausível.

## Evidências de Ensaios Clínicos

Atualmente não há ensaios clínicos relacionados registrados.

## Evidências da Literatura

Para a indicação principal (neoplasia endócrina múltipla), atualmente não há literatura relacionada. A única publicação identificada, para a indicação alternativa de câncer de mama HER2 positivo, é:

| PMID | Ano | Tipo | Periódico | Principais Achados |
|------|-----|------|------|---------|
| [33513356](https://pubmed.ncbi.nlm.nih.gov/33513356/) | 2021 | Revisão | Pharmacological Research | Atualização de 2021 sobre propriedades dos inibidores de proteína quinase de moléculas pequenas aprovados pela FDA; revisão geral, sem evidência clínica específica para a indicação |

<!-- review:begin br-lt-20261225-pemigatinib-1 -->

## Ensaios clínicos registrados no Brasil

Esta tabela lista os ensaios clínicos intervencionais registrados no ClinicalTrials.gov que indicam Pemigatinib como intervenção estudada e que têm pelo menos um centro de pesquisa no Brasil. Ela não é a mesma coisa que a seção “Evidências de Ensaios Clínicos” desta página: aquela seção trata dos ensaios das indicações previstas pelo modelo, sem filtro de país, enquanto esta tabela responde se o medicamento tem ensaios registrados no Brasil. Os títulos dos ensaios e os nomes dos centros são transcritos do registro e não foram traduzidos. O registro de um ensaio não é evidência de que o medicamento funcione para aquela indicação e não altera o nível de evidência nem a recomendação desta página.

| Número de registro | Título do ensaio | Fase | Situação | Participantes | Centro de pesquisa no Brasil | Período |
|------|------|------|------|------|------|------|
| [NCT03498521](https://clinicaltrials.gov/study/NCT03498521) | A Phase II Randomized Study Comparing the Efficacy and Safety of Targeted Therapy or Cancer Immunotherapy Versus Platinum-Based Chemotherapy in Patien… | Phase 2 | Completed | 529 | Hospital Sao Rafael - HSR · Hospital Nossa Senhora da Conceicao · Hospital de Cancer de Barretos e mais 2 | 2018-07-10 – 2024-11-07 |

Fonte: ClinicalTrials.gov (filtro AREA[LocationCountry]Brazil AND AREA[StudyType]INTERVENTIONAL); 1 registro encontrado, 1 exibido, em ordem de fase e número de participantes. Consultado em 2026-12-25.

<!-- review:end br-lt-20261225-pemigatinib-1 -->

## Informações de Comercialização no Brasil

<!-- licenses:begin -->

| Registro | Produto | Empresa detentora | Situação |
|------|------|------|------|
| 125760040 | PEMAZYRE | UNITED MEDICAL LTDA | Ativo |

<!-- licenses:end -->

## Citotoxicidade

| Item | Conteúdo |
|------|------|
| Classificação de Citotoxicidade | Terapia alvo (inibidor de quinase FGFR1-3) |
| Risco de Mielossupressão | Consulte as advertências e precauções na bula |
| Classificação de Emetogenicidade | Consulte as advertências e precauções na bula |
| Itens de Monitoramento | Consulte a bula; sabe-se que a inibição de FGFR pode causar hiperfosfatemia, portanto o monitoramento de fosfato sérico é pertinente |
| Proteção no Manuseio | Consulte as advertências e precauções na bula |

<!-- review:begin br-lf-20261225-pemigatinib-1 -->

## Resumo dos fatos dos registros no Brasil

Esta tabela é gerada pelo programa a partir dos dados abertos de medicamentos da ANVISA usados neste relatório. Os dados de Pemigatinib têm 1 registro: 1 vigente(s) e 0 cancelado(s). Os números da tabela contam apenas os registros vigentes, e o texto da coluna de itens é transcrito da ANVISA, sem tradução.

| Categoria | Item (como consta na ANVISA) | Registros vigentes |
|------|------|------|
| Classe terapêutica | OUTROS ANTINEOPLASICOS | 1 |
| Categoria regulatória | Novo | 1 |
| Composição | Monofármaco | 1 |
| Empresa detentora | 68949239000146 - UNITED MEDICAL LTDA | 1 |

Fonte: dados abertos de medicamentos da ANVISA, conforme os dados usados neste relatório; contagem sobre 1 registro vigente. O programa recalcula esta tabela sempre que os dados de registro mudam. Consultado em 2026-12-25.

<!-- review:end br-lf-20261225-pemigatinib-1 -->

## Considerações de Segurança

- **Interações Medicamentosas**: foram identificadas 50 interações no total; entre as listadas, destacam-se as de gravidade **maior** com:
  - Aprepitanto
  - Dexametasona
  - Claritromicina
  - Cobicistate
  - Lumacaftor
  - Cloranfenicol
  - Eritromicina
  - Cetoconazol
  - Fluconazol

  Também há interações de gravidade **moderada** com cimetidina, metreleptina, clotrimazol, fenilbutirato de glicerol, troglitazona, deferasirox, ivacaftor, zafirlucaste, griseofulvina, elagolix e osilodrostat. Em geral, o padrão sugere interação com inibidores/indutores do metabolismo (especialmente CYP3A4), o que exige revisão cuidadosa da medicação concomitante.

Para advertências e contraindicações, consulte a bula.

## Conclusão e Próximos Passos

**Decisão: Hold**

**Justificativa:**
A previsão para neoplasia endócrina múltipla baseia-se apenas no modelo (nível L5), sem ensaios clínicos nem literatura de apoio e sem vínculo mecanístico direto estabelecido.

<!-- review:begin br-lic-20261106-pemigatinib-1 -->

> **Correção de verificação (2026-11-06)**: Texto original: “A previsão para neoplasia endócrina múltipla baseia-se apenas no modelo (nível L5), sem ensaios clínicos nem literatura de apoio e sem vínculo mecanístico direto estabelecido. Além disso, o único registro no Brasil está cancelado.” Removido: a afirmação de que os registros estariam cancelados, vencidos ou inválidos não correspondia aos dados de registro (dados abertos de medicamentos da ANVISA, em 2026-11-06). Os números atualizados de registros estão no resumo rápido e nas informações de comercialização. Fonte: [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv).

<!-- review:end br-lic-20261106-pemigatinib-1 -->

**Para prosseguir, é necessário:**
- Obter dados do mecanismo de ação (MOA) em fonte confiável, como o DrugBank
- Baixar e analisar a bula na ANVISA para obter advertências e contraindicações (lacuna que bloqueia a triagem de segurança)
- Realizar busca sistemática de literatura e ensaios clínicos sobre inibição de FGFR em neoplasia endócrina múltipla
- Avaliar estudos pré-clínicos que relacionem a via FGFR aos genes MEN1, RET e CDKN1B
- Verificar a situação regulatória atual do produto no Brasil (situação e números atualizados no resumo rápido e na tabela de registros)

<!-- review:begin br-lic-20261201s-pemigatinib-1 -->

> **Correção de verificação (2026-12-01)**: Texto original: “Verificar a situação regulatória atual do produto no Brasil, dado o cancelamento do registro” Removidos números ou situação fixos dos registros (revisão de 2026-12-01): mudam com os dados semanais da ANVISA; os números e a situação atualizados estão no resumo rápido e na tabela de registros da seção de comercialização. Fonte: [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv).

<!-- review:end br-lic-20261201s-pemigatinib-1 -->

<!-- review:begin log -->

## Registro de verificação

Abaixo está o registro de verificação desta página: afirmações conferidas com os dados oficiais de registro (dados abertos de medicamentos da ANVISA). As correções se limitam a fatos básicos; as previsões do modelo, os níveis de evidência e as conclusões não foram reescritos. A frase que dizia não haver dados sobre o mecanismo de ação foi substituída por um trecho da bula oficial ou da base de dados citada (com tradução não oficial).

| Data da verificação | Item | Ação | Fonte |
|------|------|------|------|
| 2026-11-06 | Removido: “Além disso, o único registro no Brasil está cancelado” | Corrigido (revisado em 2026-11-24; versão anterior guardada no registro) | [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-11-19 | Frase “não há dados sobre o mecanismo de ação” substituída por trecho da bula dos EUA | Frase sobre a falta de dados do mecanismo de ação substituída por um trecho com fonte | [DailyMed: Pemazyre (pemigatinib) prescribing information, Incyte Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=9e1f2222-1d89-4e63-989c-ccebe2ab1eb4) |
| 2026-12-01 | „Verificar a situação regulatória atual do produto no Brasil, dado o cancelamento do regist“ → „Verificar a situação regulatória atual do produto no Brasil (situação e números atualizado“ | Corrigido | [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-12-25 | Resumo dos fatos dos registros da ANVISA no Brasil (contagem sobre 1 registro vigente) | Seção com fontes acrescentada | [ANVISA — dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-12-25 | Ensaios registrados no Brasil: 1 (selecionados no ClinicalTrials.gov pelo país do centro de pesquisa) | Seção com fontes acrescentada | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Aviso de isenção de responsabilidade

Este conteúdo é apenas para fins de pesquisa e não constitui aconselhamento médico.
É necessária validação clínica antes de qualquer aplicação clínica.

---


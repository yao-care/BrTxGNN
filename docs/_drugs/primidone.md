---
layout: default
title: Primidone
parent: Apenas Predição do Modelo (L5)
nav_order: 550
evidence_level: L5
indication_count: 3
last_modified_at: 2026-11-24
description: "Primidone: nova indicação prevista, Neoplasia do nervo trigêmeo (trigeminal nerve neoplasm) (nível de evidência L5). Indicação original: Anticonvulsivantes"
monitor_inn: "primidone"
predicted_indications: ["trigeminal nerve neoplasm", "trigeminal neuralgia", "beta-ketothiolase deficiency"]
---

# Primidone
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

## Primidona: De anticonvulsivante a neoplasia do nervo trigêmeo (previsão do modelo, sem suporte biológico)
{: .text-alpha }

## Resumo em Uma Frase

Primidona é um anticonvulsivante, registrado na ANVISA com a indicação "anticonvulsivantes".
O modelo TxGNN (deep learning) prevê, em primeira posição, **neoplasia do nervo trigêmeo (trigeminal nerve neoplasm)**, mas **não há nenhum ensaio clínico nem publicação** que sustente essa direção, e a previsão provavelmente reflete semelhanças que o modelo aprendeu entre doenças relacionadas, não evidência biológica.
Entre as dez previsões, as mais plausíveis do ponto de vista biológico são as epilepsias reflexas (por exemplo, **convulsões audiogênicas**, com estudos em animais, e **convulsões induzidas por micção**, com literatura indireta).

## Visão Geral Rápida

| Item | Conteúdo |
|------|------|
| Indicação Original | Anticonvulsivantes |
| Nova Indicação Prevista | Neoplasia do nervo trigêmeo (trigeminal nerve neoplasm) |
| Pontuação de Previsão TxGNN | 0,9999 |
| Nível de Evidência | L5 |
| Situação no Mercado Brasileiro | Comercializado (registros ativos: 2 de 3) |
| Número de Registros | 3 (ativos: 2) |
| Decisão Recomendada | Hold |

## Por que Esta Previsão é Razoável?

Segundo a seção “Mechanism of Action” da bula aprovada pela FDA dos EUA (Prescribing Information) para Primidone (tradução não oficial): “MYSOLINE eleva os limiares convulsivos induzidos por eletrochoque ou quimiochoque ou altera os padrões convulsivos em animais de experimentação. O(s) mecanismo(s) da ação antiepiléptica da primidona não é(são) conhecido(s). A primidona por si só possui atividade anticonvulsivante, assim como seus dois metabólitos, o fenobarbital e a feniletilmalonamida (PEMA).” Texto original em inglês: "MYSOLINE raises electro- or chemoshock seizure thresholds or alters seizure patterns in experimental animals. The mechanism(s) of primidone’s antiepileptic action is not known. Primidone per se has anticonvulsant activity as do its two metabolites, phenobarbital and phenylethylmalonamide (PEMA)." ([DailyMed: Mysoline (primidone) prescribing information, Bausch Health US, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=af593171-dabb-4ea3-b44c-89ed457b2c46), versão de 2026-09-10; acessado em 2026-11-19). Segundo informações conhecidas, a primidona é metabolizada em fenobarbital e feniletilmalonamida (PEMA), e atua sobre a excitabilidade neuronal (modulação de canais de sódio e potencialização do GABA-A via fenobarbital). Sua eficácia como anticonvulsivante está estabelecida.

Para **neoplasia do nervo trigêmeo**, não há vínculo mecanístico crível: a primidona não tem atividade antineoplásica conhecida. A pontuação muito alta (0,9999) vem do modelo TxGNN (deep learning) e pode refletir semelhanças que o modelo aprendeu entre doenças relacionadas, como distúrbios do nervo trigêmeo, e não evidência biológica. Esta previsão não deve ser considerada razoável.

A neuralgia do trigêmeo tem racional de classe (carbamazepina e oxcarbazepina são de primeira linha), porém sem dados específicos da primidona. A deficiência de beta-cetotiolase (erro inato do metabolismo) não tem vínculo plausível com o fármaco, e a pontuação do modelo TxGNN (deep learning) provavelmente reflete semelhanças aprendidas entre doenças relacionadas, não evidência biológica.

## Evidências de Ensaios Clínicos

Atualmente não há ensaios clínicos relacionados registrados, nem para a primeira previsão nem para as demais.

## Evidências da Literatura

Para a indicação principal (neoplasia do nervo trigêmeo), atualmente não há literatura relacionada. Abaixo, as publicações mais relevantes das previsões seguintes (todas indiretas, nenhuma demonstra eficácia da primidona na doença prevista):

| PMID | Ano | Tipo | Periódico | Principais Achados |
|------|-----|------|------|---------|
| [41432787](https://pubmed.ncbi.nlm.nih.gov/41432787/) | 2025 | Revisão | Journal of Neurology | Efeitos adversos psiquiátricos e comportamentais dos anticonvulsivantes em adultos com epilepsia (convulsões por micção) |
| [35861924](https://pubmed.ncbi.nlm.nih.gov/35861924/) | 2022 | Revisão | CNS Drugs | Relação entre anticonvulsivantes e distúrbios do movimento (convulsões por micção) |
| [28729328](https://pubmed.ncbi.nlm.nih.gov/28729328/) | 2017 | Revisão sistemática / meta-análise em rede | BMJ Open | Segurança comparativa de anticonvulsivantes para o neurodesenvolvimento de crianças expostas na gestação e amamentação (convulsões por micção) |
| [10094253](https://pubmed.ncbi.nlm.nih.gov/10094253/) | 1999 | Estudo randomizado (retirada de fármacos) | Brain | Estudo do MRC sobre retirada de anticonvulsivantes, incluindo fenobarbital/primidona, e risco de recorrência (convulsões por micção) |
| [8891399](https://pubmed.ncbi.nlm.nih.gov/8891399/) | 1995 | Revisão | Clinical Neuroscience | Primidona (500–1.000 mg/dia) entre os fármacos mais úteis para mioclonia (convulsões da leitura) |
| [116632](https://pubmed.ncbi.nlm.nih.gov/116632/) | 1979 | Relato de caso | Archives of Neurology | Convulsões mioclônicas induzidas pelo ato de desenhar (epilepsia reflexa) |
| [8548670](https://pubmed.ncbi.nlm.nih.gov/8548670/) | 1995 | Relato de caso | Zhonghua Yi Xue Za Zhi | Epilepsia de sobressalto manifestada como queda atônica em menino de 3,5 anos |
| [184518](https://pubmed.ncbi.nlm.nih.gov/184518/) | 1976 | Estudo em animais | Neurologie et Psychiatrie | Efeito de fenobarbital, fenitoína e primidona sobre enzimas cerebrais em camundongos com epilepsia audiogênica |
| [14249886](https://pubmed.ncbi.nlm.nih.gov/14249886/) | 1964 | Estudo em animais | Biull Eksp Biol Med | Convulsões audiogênicas após administração prévia de primidona em animais |
| [4525036](https://pubmed.ncbi.nlm.nih.gov/4525036/) | 1974 | Relato de caso veterinário | J Am Vet Med Assoc | Efeitos da terapia prolongada com primidona em um cão (convulsões alimentares) |

## Informações de Comercialização no Brasil

<!-- licenses:begin -->

| Registro | Produto | Empresa detentora | Situação |
|------|------|------|------|
| 101180131 | PRIMID | APSEN FARMACEUTICA S/A | Ativo |
| 101180659 | PRIMID | APSEN FARMACEUTICA S/A | Ativo |
| 121100033 | EPIDONA | PFIZER BRASIL LTDA | Cancelado |

<!-- licenses:end -->

## Citotoxicidade

Não se aplica: a primidona não é antineoplásica. (Seção omitida conforme as regras.)

<!-- review:begin br-lf-20261225-primidone-1 -->

## Resumo dos fatos dos registros no Brasil

Esta tabela é gerada pelo programa a partir dos dados abertos de medicamentos da ANVISA usados neste relatório. Os dados de Primidone têm 3 registros: 2 vigente(s) e 1 cancelado(s). Os números da tabela contam apenas os registros vigentes, e o texto da coluna de itens é transcrito da ANVISA, sem tradução.

| Categoria | Item (como consta na ANVISA) | Registros vigentes |
|------|------|------|
| Classe terapêutica | ANTICONVULSIVANTES | 2 |
| Categoria regulatória | Novo | 2 |
| Composição | Monofármaco | 2 |
| Empresa detentora | 62462015000129 - APSEN FARMACEUTICA S/A | 2 |

Fonte: dados abertos de medicamentos da ANVISA, conforme os dados usados neste relatório; contagem sobre 2 registros vigentes. O programa recalcula esta tabela sempre que os dados de registro mudam. Consultado em 2026-12-25.

<!-- review:end br-lf-20261225-primidone-1 -->

## Considerações de Segurança

- **Contraindicações (associações do grafo de conhecimento, não texto de bula)**: transtorno de ansiedade, transtornos neuróticos e distímicos, porfirias (incluindo porfiria hereditária), doença renal, doença hepática, doença da vesícula biliar, abuso/dependência de substâncias, apneia do sono (obstrutiva e síndromes de hipoventilação central), e alterações hematológicas (trombocitopenia, neutropenia, agranulocitose, leucopenia, pancitopenia, anemia, incluindo anemia macrocítica e neutropenias congênitas).
- **Interações Medicamentosas**: 273 interações registradas. Entre as listadas, destacam-se as de gravidade **maior** com **morfina** e **eliglustate**. A maioria das demais é de gravidade moderada (por exemplo, doxiciclina, hidrocortisona, dexametasona, betametasona, triancinolona, colecalciferol, calcifediol, calcitriol, pioglitazona, bupropiona, aprepitanto, metronidazol, canagliflozina, saxagliptina, difenoxina, difenoxilato, dronabinol). Cimetidina é de gravidade leve.

Para advertências principais e demais informações de segurança, consulte a bula.

## Conclusão e Próximos Passos

**Decisão: Hold**

**Justificativa:**
- A previsão principal (neoplasia do nervo trigêmeo) é L5, sem ensaios, sem literatura e sem vínculo mecanístico plausível; a pontuação alta vem do modelo TxGNN (deep learning) e pode refletir semelhanças aprendidas entre doenças relacionadas, não evidência biológica. No Brasil, a primidona tem registros na ANVISA (situação e números atualizados no resumo rápido e na tabela de registros).
- As previsões do espectro de epilepsias reflexas (por exemplo, audiogênicas e por micção) são biologicamente mais coerentes, mas têm evidência apenas indireta (L4) e são pouco relevantes, pois a primidona já é anticonvulsivante.

<!-- review:begin br-lic-20261201s-primidone-1 -->

> **Correção de verificação (2026-12-01)**: Texto original: “No Brasil, a primidona está comercializada, com 2 registros válidos de 3.” Removidos números ou situação fixos dos registros (revisão de 2026-12-01): mudam com os dados semanais da ANVISA; os números e a situação atualizados estão no resumo rápido e na tabela de registros da seção de comercialização. Fonte: [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv).

<!-- review:end br-lic-20261201s-primidone-1 -->

**Para prosseguir, é necessário:**
- Obter a bula da ANVISA (advertências e contraindicações), pois a lacuna atual impede a triagem de segurança.
- Obter dados de mecanismo de ação (por exemplo, via DrugBank).
- Esclarecer a situação regulatória e a viabilidade de comercialização no Brasil.
- Se houver interesse, priorizar uma revisão de literatura direcionada a epilepsias reflexas e à neuralgia do trigêmeo, em vez de neoplasia do trigêmeo.
- Avaliar o perfil de segurança diante das contraindicações do grafo (porfiria, doenças hepáticas e renais, discrasias sanguíneas) e das interações de gravidade maior (morfina, eliglustate).

<!-- review:begin br-lic-20261031-primidone-1 -->

> **Correção de verificação (2026-10-31)**: Texto original: “Esclarecer a situação regulatória (registros cancelados) e a viabilidade de comercialização no Brasil.” Removido: a afirmação de que os registros estariam cancelados, vencidos ou inválidos não correspondia aos dados de registro (dados abertos de medicamentos da ANVISA, em 2026-10-31). Os números atualizados de registros estão no resumo rápido e nas informações de comercialização. Fonte: [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv).

<!-- review:end br-lic-20261031-primidone-1 -->

<!-- review:begin log -->

## Registro de verificação

Abaixo está o registro de verificação desta página: afirmações conferidas com os dados oficiais de registro (dados abertos de medicamentos da ANVISA). As correções se limitam a fatos básicos; as previsões do modelo, os níveis de evidência e as conclusões não foram reescritos. A frase que dizia não haver dados sobre o mecanismo de ação foi substituída por um trecho da bula oficial ou da base de dados citada (com tradução não oficial).

| Data da verificação | Item | Ação | Fonte |
|------|------|------|------|
| 2026-10-31 | Removido: “(registros cancelados)” | Corrigido (revisado em 2026-11-24; versão anterior guardada no registro) | [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-11-19 | Frase “não há dados sobre o mecanismo de ação” substituída por trecho da bula dos EUA | Frase sobre a falta de dados do mecanismo de ação substituída por um trecho com fonte | [DailyMed: Mysoline (primidone) prescribing information, Bausch Health US, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=af593171-dabb-4ea3-b44c-89ed457b2c46) |
| 2026-12-01 | „No Brasil, a primidona está comercializada, com 2 registros válidos de 3.“ → „No Brasil, a primidona tem registros na ANVISA (situação e números atualizados no resumo r“ | Corrigido | [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-12-25 | Resumo dos fatos dos registros da ANVISA no Brasil (contagem sobre 2 registros vigentes) | Seção com fontes acrescentada | [ANVISA — dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |

<!-- review:end log -->

## Aviso de isenção de responsabilidade

Este conteúdo é apenas para fins de pesquisa e não constitui aconselhamento médico.
É necessária validação clínica antes de qualquer aplicação clínica.

---


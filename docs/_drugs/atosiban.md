---
layout: default
title: Atosiban
parent: Apenas Predição do Modelo (L5)
nav_order: 89
evidence_level: L5
indication_count: 10
last_modified_at: 2026-11-20
description: "Atosiban: nova indicação prevista, Glaucoma hereditário primário (primary hereditary glaucoma) (nível de evidência L5). Indicação original: Outros produtos para uso em ginecologia e obstetrícia"
monitor_inn: "atosiban"
predicted_indications: ["primary hereditary glaucoma", "open-angle glaucoma", "congenital hypotrichosis milia", "alopecia", "hypotrichosis simplex of the scalp", "vascular disease", "diffuse alopecia areata", "arterial thoracic outlet syndrome", "venous thoracic outlet syndrome", "visceral calciphylaxis"]
---

# Atosiban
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

## Atosibana: Da obstetrícia/ginecologia ao glaucoma hereditário primário
{: .text-alpha }

## Resumo em Uma Frase

Atosibana (atosiban) é um antagonista dos receptores de ocitocina e vasopressina, registrado no Brasil na categoria "outros produtos para uso em ginecologia e obstetrícia" (na prática, usado como tocolítico para retardar o parto prematuro).
O modelo TxGNN prevê que pode ser eficaz para **glaucoma hereditário primário (primary hereditary glaucoma)**, mas **não há ensaios clínicos nem publicações** que sustentem esta direção. Trata-se apenas de uma previsão computacional.

---

## Visão Geral Rápida

| Item | Conteúdo |
|------|------|
| Indicação Original | Outros produtos para uso em ginecologia e obstetrícia |
| Nova Indicação Prevista | Glaucoma hereditário primário (primary hereditary glaucoma) |
| Pontuação de Previsão TxGNN | 0,9992 |
| Nível de Evidência | L5 |
| Situação no Mercado Brasileiro | Comercializado (registros ativos: 4 de 4) |
| Número de Registros | 4 (ativos: 4) |
| Decisão Recomendada | Hold |

---

## Por que Esta Previsão é Razoável?

Segundo o ChEMBL (EMBL-EBI), o mecanismo de ação registrado para Atosiban é (tradução não oficial): “Antagonista do receptor de ocitocina”. Texto original em inglês: "Oxytocin receptor antagonist" ([ChEMBL CHEMBL382301 (atosiban): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL382301), CC BY-SA 3.0; acessado em 2026-11-19). Segundo as informações farmacológicas disponíveis, o atosibana é um peptídeo que atua sobre os receptores de ocitocina (OXTR) e de vasopressina (V1A, V1B e V2). Na prática clínica, é usado como tocolítico em mulheres grávidas entre 24 e 33 semanas com sinais de trabalho de parto prematuro (aprovado pela EMA e por outras agências nacionais, mas não pelo FDA).

**Não há vínculo mecanístico sustentado pelos dados** entre essa atividade e o glaucoma hereditário primário. A pontuação alta (0,9992) é apenas uma saída do modelo. Uma hipótese especulativa seria a sinalização de ocitocina/vasopressina no tecido ocular (dinâmica do humor aquoso e pressão intraocular), mas ela não tem respaldo nos dados disponíveis. A similaridade entre a indicação original e a nova indicação não foi avaliada.

**Outras indicações previstas** (todas com nível L5 e recomendação Hold, exceto onde indicado):

| Posição | Doença prevista | Pontuação TxGNN | Observação |
|---------|------|------|------|
| 2 | Glaucoma de ângulo aberto | 0,9992 | Apenas previsão |
| 3 | Hipotricose congênita com milia | 0,9989 | Sem justificativa mecanística |
| 4 | Alopecia | 0,9989 | Sem vínculo estabelecido |
| 5 | Hipotricose simples do couro cabeludo | 0,9989 | Sem vínculo evidenciado |
| 6 | Doença vascular | 0,9987 | L4, literatura indireta e pré-clínica |
| 7 | Alopecia areata difusa | 0,9986 | Apenas previsão |
| 8 | Síndrome do desfiladeiro torácico arterial | 0,9986 | Sem evidência |
| 9 | Síndrome do desfiladeiro torácico venoso | 0,9986 | Sem evidência |
| 10 | Calcifilaxia visceral | 0,9984 | Sem evidência |

A única indicação com alguma literatura é "doença vascular". Os estudos recuperados são em grande parte pré-clínicos e tratam da ocitocina (o agonista que o atosibana antagoniza) na cardioproteção em modelos de coração de rato. A direção do efeito para o atosibana, como antagonista, é incerta e pode ser oposta à observada nesses estudos.

---

## Informações de Comercialização no Brasil

<!-- licenses:begin -->

| Registro | Produto | Empresa detentora | Situação |
|------|------|------|------|
| 128760010 | TRACTOCILE | LABORATÓRIOS FERRING LTDA | Ativo |
| 128760022 | ACETATO DE ATOSIBANA | LABORATÓRIOS FERRING LTDA | Ativo |
| 155370051 | ACETATO DE ATOSIBANA | ACCORD FARMACÊUTICA LTDA | Ativo |
| 155370058 | ATTOSY | ACCORD FARMACÊUTICA LTDA | Ativo |

<!-- licenses:end -->

<!-- review:begin br-lic-20261201s-atosiban-1 -->

> **Correção de verificação (2026-12-01)**: Texto original: “Os 4 registros estão **válidos** (4 de 4); o medicamento é comercializado no Brasil.” Removidos números ou situação fixos dos registros (revisão de 2026-12-01): mudam com os dados semanais da ANVISA; os números e a situação atualizados estão no resumo rápido e na tabela de registros da seção de comercialização. Fonte: [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv).

<!-- review:end br-lic-20261201s-atosiban-1 -->

---

<!-- review:begin br-lf-20261225-atosiban-1 -->

## Resumo dos fatos dos registros no Brasil

Esta tabela é gerada pelo programa a partir dos dados abertos de medicamentos da ANVISA usados neste relatório. Os dados de Atosiban têm 4 registros: 4 vigente(s) e 0 cancelado(s). Os números da tabela contam apenas os registros vigentes, e o texto da coluna de itens é transcrito da ANVISA, sem tradução.

| Categoria | Item (como consta na ANVISA) | Registros vigentes |
|------|------|------|
| Classe terapêutica | OUTROS PRODUTOS PARA USO EM GINECOLOGIA E OBSTETRICIA | 4 |
| Categoria regulatória | Genérico | 2 |
| Categoria regulatória | Novo | 1 |
| Categoria regulatória | Similar | 1 |
| Composição | Monofármaco | 4 |
| Empresa detentora | 74232034000148 - LABORATÓRIOS FERRING LTDA | 2 |
| Empresa detentora | 64171697000146 - ACCORD FARMACÊUTICA LTDA | 2 |

Fonte: dados abertos de medicamentos da ANVISA, conforme os dados usados neste relatório; contagem sobre 4 registros vigentes. O programa recalcula esta tabela sempre que os dados de registro mudam. Consultado em 2026-12-25.

<!-- review:end br-lf-20261225-atosiban-1 -->

## Considerações de Segurança

- **Interações medicamentosas / alvos farmacológicos**: a consulta foi concluída e identificou 4 alvos de atividade farmacológica (não são interações com outros medicamentos): receptores V1A (AVPR1A), V1B (AVPR1B), V2 (AVPR2) e de ocitocina (OXTR).
- **Sinal de segurança na literatura**: um estudo de coorte (PMID 30646165) associou a exposição a tocolíticos à hemorragia intraventricular e à morte em recém-nascidos prematuros. É um sinal de segurança, não uma evidência de benefício.

Para advertências e contraindicações, consulte a bula.

---

## Conclusão e Próximos Passos

**Decisão: Hold**

**Justificativa:**
- Não há ensaios clínicos nem literatura para glaucoma hereditário primário. A previsão tem nível L5 e não há vínculo mecanístico demonstrado.
- Além disso, o produto tem registros na ANVISA (situação e números atualizados no resumo rápido e na tabela de registros).

<!-- review:begin br-lic-20261201s-atosiban-2 -->

> **Correção de verificação (2026-12-01)**: Texto original: “o produto tem registros válidos no Brasil (4 de 4) e é comercializado” Removidos números ou situação fixos dos registros (revisão de 2026-12-01): mudam com os dados semanais da ANVISA; os números e a situação atualizados estão no resumo rápido e na tabela de registros da seção de comercialização. Fonte: [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv).

<!-- review:end br-lic-20261201s-atosiban-2 -->

**Para prosseguir, é necessário:**
- Obter e analisar a bula na ANVISA (advertências e contraindicações), etapa que bloqueia a triagem de segurança.
- Complementar os dados de mecanismo de ação (por exemplo, via DrugBank).
- Investigar, em estudos pré-clínicos, se a sinalização de ocitocina/vasopressina participa da pressão intraocular ou da neuropatia glaucomatosa.
- Avaliar a compatibilidade da via de administração: o atosibana é um peptídeo de uso intravenoso, e a indicação ocular exigiria uma via local ou outro desenvolvimento farmacotécnico.
- Esclarecer a situação regulatória (motivo dos cancelamentos e viabilidade de novo registro).

<!-- review:begin log -->

## Registro de verificação

Abaixo está o registro de verificação desta página: afirmações conferidas com os dados oficiais de registro (dados abertos de medicamentos da ANVISA). As correções se limitam a fatos básicos; as previsões do modelo, os níveis de evidência e as conclusões não foram reescritos. A frase que dizia não haver dados sobre o mecanismo de ação foi substituída por um trecho da bula oficial ou da base de dados citada (com tradução não oficial).

| Data da verificação | Item | Ação | Fonte |
|------|------|------|------|
| 2026-11-19 | Frase “não há dados sobre o mecanismo de ação” substituída por trecho da base de dados ChEMBL | Frase sobre a falta de dados do mecanismo de ação substituída por um trecho com fonte (revisado em 2026-11-20; versão anterior guardada no registro) | [ChEMBL CHEMBL382301 (atosiban): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL382301) |
| 2026-12-01 | „Os 4 registros estão **válidos** (4 de 4); o medicamento é comercializado no Brasil.“ → removido | Corrigido | [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-12-01 | „o produto tem registros válidos no Brasil (4 de 4) e é comercializado“ → „o produto tem registros na ANVISA (situação e números atualizados no resumo rápido e na ta“ | Corrigido | [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-12-25 | Resumo dos fatos dos registros da ANVISA no Brasil (contagem sobre 4 registros vigentes) | Seção com fontes acrescentada | [ANVISA — dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |

<!-- review:end log -->

## Aviso de isenção de responsabilidade

Este conteúdo é apenas para fins de pesquisa e não constitui aconselhamento médico.
É necessária validação clínica antes de qualquer aplicação clínica.

---


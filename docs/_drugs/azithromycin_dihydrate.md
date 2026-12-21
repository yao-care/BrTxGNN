---
layout: default
title: Azithromycin Dihydrate
parent: Apenas Predição do Modelo (L5)
nav_order: 100
evidence_level: L5
indication_count: 10
drugbank_id: DB00207
monitor_inn: "Azithromycin"
predicted_indications: ["hyperamylasemia", "polyclonal hyperviscosity syndrome", "congenital analbuminemia", "punctate epithelial keratoconjunctivitis", "blood group incompatibility", "premalignant hematological system disease", "monoclonal gammopathy", "hematological disease associated with an acquired peripheral neuropathy", "septicemic plague", "congenital hematological disorder"]
last_modified_at: 2026-12-22
description: "Azithromycin Dihydrate: nova indicação prevista, Hyperamylasemia (nível de evidência L5). Indicação original: ANTIBIOTICOS SISTEMICOS SIMPLES"
---

# Azithromycin Dihydrate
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

## Azithromycin Dihydrate: Hyperamylasemia
{: .text-alpha }

## Resumo em Uma Frase

Azithromycin Dihydrate é a forma di-hidratada da azitromicina, um antibiótico macrolídeo de amplo espectro amplamente utilizado no tratamento de infecções bacterianas do trato respiratório, pele e tecidos moles.
O modelo TxGNN **não gerou previsões de reposicionamento** para este composto nesta execução do pipeline, possivelmente por ausência de DrugBank ID e falha na correspondência dos registros regulatórios.
Sem candidatos de reposicionamento disponíveis, esta avaliação não pode ser concluída com os dados atuais.

## Visão Geral Rápida

| Item | Conteúdo |
|------|------|
| Indicação Original | ANTIBIOTICOS SISTEMICOS SIMPLES |
| Nova Indicação Prevista | Hyperamylasemia |
| Pontuação de Previsão TxGNN | 0.9981 |
| Nível de Evidência | L5 (sem previsão do modelo) |
| Situação no Mercado Brasileiro | Comercializado (registros ativos: pelo menos 18) |
| Número de Registros | pelo menos 20 |
| Decisão Recomendada | Hold |

## Por que Esta Previsão Não Pôde Ser Gerada?

A azitromicina é um antibiótico da classe dos macrolídeos que atua inibindo a síntese proteica bacteriana ao se ligar reversivamente à subunidade ribossômica 50S, bloqueando a translocação peptídica. Possui amplo espectro de ação contra patógenos gram-positivos, gram-negativos atípicos e alguns anaeróbios, com meia-vida tecidual longa que permite esquemas de dose única ou curta duração.

A consulta ao banco de dados regulatório brasileiro foi realizada com o nome exato **"AZITHROMYCIN DIHYDRATE"** e retornou **0 registros**, o que não reflete a realidade do mercado. Medicamentos com azitromicina são amplamente comercializados no Brasil, porém tipicamente registrados sob as grafias **"AZITROMICINA"** (português) ou **"AZITROMICINA DI-HIDRATADA"** — variações que não foram contempladas nesta consulta. Esta é uma limitação de normalização de nomes, não ausência real do produto no mercado.

O segundo problema crítico é a ausência de **DrugBank ID**, que é o identificador central para execução do modelo TxGNN. O DrugBank ID correto para azitromicina é **DB00207**.

## Informações de Comercialização no Brasil

<!-- licenses:begin -->

| Registro | Produto | Situação |
|------|------|------|
| 100470446 | AZITROMICINA | Ativo |
| 102010063 | AZITROMICINA MONOIDRATADA | Ativo |
| 103700490 | AZITROMICINA | Ativo |
| 105350160 | AZITROMICINA | Ativo |
| 105710122 | TROMIZIR | Ativo |
| 105730147 | ZIRK | Ativo |
| 105730148 | AZITROMICINA | Ativo |
| 105730720 | ZIRK | Ativo |
| 105830932 | AZITROMICINA | Ativo |
| 109170097 | AZITROMICINA | Ativo |
| 115600169 | AZITROMICINA | Ativo |
| 118190040 | AZITROLAB | Ativo |
| 125680185 | AZITROMICINA | Ativo |
| 125680369 | ELIM | Ativo |
| 125680378 | ELIM | Ativo |
| 135690717 | AZI | Ativo |
| 155620036 | AZITROMICINA MONOIDRATADA | Ativo |
| 155840530 | AZITROMICINA DI-HIDRATADA | Ativo |
| 167730544 | AZITROGRAN | Cancelado |
| 167730545 | AZITROGRAN | Cancelado |

Os dados contêm apenas parte dos registros; a lista pode estar incompleta.

<!-- licenses:end -->

## Conclusão e Próximos Passos

**Decisão: Hold**

**Justificativa:**
Não há previsões de reposicionamento disponíveis para este composto nesta execução. As duas lacunas de dados identificadas — DrugBank ID ausente e falha na correspondência do nome no banco regulatório — bloqueiam todas as etapas subsequentes da análise.

**Para prosseguir, é necessário:**
- Vincular o DrugBank ID correto: **DB00207** (azitromicina)
- Re-executar a consulta ANVISA com o nome normalizado **"AZITROMICINA"** (em português, sem especificação do sal)
- Após identificação dos registros ANVISA, extrair dados de MOA e advertências da bula para preencher as lacunas de segurança
- Re-executar o modelo TxGNN com o DrugBank ID correto para gerar candidatos de reposicionamento e seus scores
- Repetir coleta de evidências (ensaios clínicos, literatura) após definição da nova indicação prevista
## Aviso de isenção de responsabilidade

Este conteúdo é apenas para fins de pesquisa e não constitui aconselhamento médico.
É necessária validação clínica antes de qualquer aplicação clínica.

---


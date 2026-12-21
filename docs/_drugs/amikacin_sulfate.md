---
layout: default
title: Amikacin Sulfate
parent: Apenas Predição do Modelo (L5)
nav_order: 51
evidence_level: L5
indication_count: 10
drugbank_id: DB00479
monitor_inn: "Amikacin"
predicted_indications: ["paratyphoid fever", "diffuse scleroderma", "punctate epithelial keratoconjunctivitis", "typhoid fever", "epiglottitis", "salmonellosis", "congenital analbuminemia", "hyperamylasemia", "polyclonal hyperviscosity syndrome", "meningococcemia"]
last_modified_at: 2026-12-22
description: "Amikacin Sulfate: nova indicação prevista, Paratyphoid fever (nível de evidência L5). Indicação original: AMINOGLICOSIDEOS"
---

# Amikacin Sulfate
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

## Amikacin Sulfate: Paratyphoid fever
{: .text-alpha }

## Resumo em Uma Frase

Amikacin Sulfate é um antibiótico aminoglicosídeo de uso clínico estabelecido globalmente no tratamento de infecções bacterianas graves por organismos gram-negativos.
O modelo TxGNN **não gerou nenhuma previsão de reposicionamento** para este fármaco com os dados disponíveis neste Evidence Pack, uma vez que informações essenciais como mecanismo de ação, indicações originais e registro regulatório local estão ausentes.
Atualmente, **não há ensaios clínicos nem publicações** vinculadas a uma nova indicação prevista pelo modelo.

---

## Visão Geral Rápida

| Item | Conteúdo |
|------|------|
| Indicação Original | AMINOGLICOSIDEOS |
| Nova Indicação Prevista | Paratyphoid fever |
| Pontuação de Previsão TxGNN | 0.9982 |
| Nível de Evidência | N/A |
| Situação no Mercado Brasileiro | Comercializado (registros ativos: 3 de 4) |
| Número de Registros | 4 (ativos: 3) |
| Decisão Recomendada | Hold |

---

## Por que Não Há Previsão Disponível?

**Problema 1 — Ausência de registro regulatório local:** A consulta à base regulatória brasileira retornou zero resultados para o termo "AMIKACIN SULFATE". É provável que o fármaco esteja registrado na ANVISA sob nomenclatura em português — **amikacina** ou **amicacina** — e que a divergência ortográfica tenha impedido o encontro do registro. Isso é um problema de normalização de nome, e não necessariamente indica ausência real do produto no mercado.

**Problema 2 — Mecanismo de ação não integrado:** Embora a consulta ao DrugBank tenha retornado 1 resultado com status de sucesso, os dados recuperados (DrugBank ID, MOA, categorias farmacológicas) não foram integrados ao Evidence Pack.

**Problema 3 — Indicações originais ausentes:** Sem indicações aprovadas mapeadas localmente, o modelo não dispõe de âncora para calcular relevância em relação a novas doenças candidatas, tornando a previsão de reposicionamento inviável neste ciclo.

> **Nota de contexto:** Amikacin Sulfate é um antibiótico aminoglicosídeo amplamente utilizado em âmbito hospitalar para o tratamento de infecções graves por bacilos gram-negativos resistentes, incluindo *Pseudomonas aeruginosa*, *Klebsiella pneumoniae* e *Acinetobacter baumannii*. A ausência de dados no Evidence Pack reflete uma falha na coleta e normalização dos dados de entrada — não a ausência do fármaco na prática clínica.

---

## Informações de Comercialização no Brasil

<!-- licenses:begin -->

| Registro | Produto | Situação |
|------|------|------|
| 103700297 | SULFATO DE AMICACINA | Ativo |
| 110110002 | SULFATO DE AMICACINA | Ativo |
| 113430141 | SULFATO DE AMICACINA | Ativo |
| 100410217 | SULFATO DE AMICACINA | Cancelado |

<!-- licenses:end -->

## Conclusão e Próximos Passos

**Decisão: Hold**

**Justificativa:**
O Evidence Pack apresenta lacunas bloqueantes (mecanismo de ação ausente, zero registros regulatórios recuperados, dados de segurança indisponíveis) que impediram a geração de qualquer previsão TxGNN. Sem candidatos de reposicionamento gerados pelo modelo, a análise de evidências não pode ser iniciada.

**Para prosseguir, é necessário:**
- Repetir a consulta regulatória com nomenclaturas alternativas em português: **amikacina**, **amicacina**, **sulfato de amicacina**
- Recuperar e integrar os dados completos do DrugBank (DrugBank ID, MOA, categorias farmacológicas, toxicidade) — a consulta já retornou 1 resultado que precisa ser parseado
- Baixar e analisar a bula ANVISA para obter indicações aprovadas e advertências de segurança (requisito bloqueante DG001)
- Re-executar a pipeline TxGNN com o Evidence Pack corrigido para gerar previsões de reposicionamento
- Verificar se o fármaco pode ser candidato a reposicionamento em contextos de resistência antimicrobiana — área em expansão com potencial de modelagem via TxGNN
## Aviso de isenção de responsabilidade

Este conteúdo é apenas para fins de pesquisa e não constitui aconselhamento médico.
É necessária validação clínica antes de qualquer aplicação clínica.

---


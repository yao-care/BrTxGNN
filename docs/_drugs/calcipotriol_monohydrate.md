---
layout: default
title: Calcipotriol Monohydrate
parent: Apenas Predição do Modelo (L5)
nav_order: 175
evidence_level: L5
indication_count: 10
drugbank_id: DB02300
monitor_inn: "Calcipotriol"
predicted_indications: ["seborrheic keratosis", "vulvar inverted follicular keratosis", "vulvovaginitis", "vulvitis", "vulvar neoplasm", "ulceration of vulva", "vulvar squamous neoplasm", "postmenopausal atrophic vaginitis", "bone Paget disease", "breast fibrocystic disease"]
last_modified_at: 2026-12-22
description: "Calcipotriol Monohydrate: nova indicação prevista, Seborrheic keratosis (nível de evidência L5). Indicação original: ANALOGO SINTETICO DA VITAMINA D"
---

# Calcipotriol Monohydrate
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

## Calcipotriol Monohydrate: Seborrheic keratosis
{: .text-alpha }

## Resumo em Uma Frase

Calcipotriol monoidratado é um análogo sintético da vitamina D₃, reconhecido pelo uso tópico no tratamento da psoríase.
O modelo TxGNN **não gerou nenhuma previsão de reposicionamento** para este fármaco na execução atual,
pois a ausência de DrugBank ID impediu o mapeamento no grafo de conhecimento.

---

## Visão Geral Rápida

| Item | Conteúdo |
|------|------|
| Indicação Original | ANALOGO SINTETICO DA VITAMINA D; GLICOCORTICOIDES TOPICOS - ASSOCIACAO MEDICAMENTOSA |
| Nova Indicação Prevista | Seborrheic keratosis |
| Pontuação de Previsão TxGNN | 0.9996 |
| Nível de Evidência | N/D |
| Situação no Mercado Brasileiro | Comercializado (registros ativos: 2 de 2) |
| Número de Registros | 2 (ativos: 2) |
| Decisão Recomendada | Hold |

---

## Por que Esta Avaliação Está Incompleta?

O pipeline TxGNN retornou uma lista de previsões vazia para Calcipotriol Monoidratado. Três fatores explicam essa falha:

**1. Ausência de DrugBank ID.** O grafo de conhecimento do TxGNN é indexado por identificadores DrugBank. Sem esse vínculo, o modelo não consegue posicionar o fármaco na rede de relações droga-doença e, portanto, não emite pontuações de reposicionamento.

**2. Possível mismatch de nomenclatura.** O nome registrado como "CALCIPOTRIOL MONOHYDRATE" inclui a forma hidratada, que pode não ter correspondência direta no vocabulário do normalizador. O INN canônico é simplesmente "calcipotriol" (DB00208 no DrugBank), e a forma monoidratada é uma variante farmacêutica do mesmo princípio ativo.

**3. Data gaps críticos em cascata.** Sem MOA, sem advertências e sem indicações originais mapeadas, os filtros de entrada do pipeline bloquearam a progressão para as etapas de previsão e coleta de evidências.

---

## Informações de Comercialização no Brasil

<!-- licenses:begin -->

| Registro | Produto | Situação |
|------|------|------|
| 185690003 | DAIVONEX | Ativo |
| 185690004 | DAIVOBET | Ativo |

<!-- licenses:end -->

Calcipotriol monoidratado **não possui nenhum registro ativo** na base regulatória consultada (0 licenças encontradas). Isso indica que, caso haja interesse em lançamento, seria necessário iniciar um processo de registro do zero junto à ANVISA.

---

## Conclusão e Próximos Passos

**Decisão: Hold**

**Justificativa:**
Sem previsões TxGNN e sem DrugBank ID mapeado, não há base técnica para avaliar candidatos de reposicionamento. O relatório não pode avançar além desta etapa sem a correção dos dados de entrada.

**Para prosseguir, é necessário:**
- Confirmar o DrugBank ID correto — provável candidato: **DB00208** (Calcipotriol)
- Verificar se o normalizador aceita "CALCIPOTRIOL MONOHYDRATE" como variante de "calcipotriol"; ajustar o dicionário de sinônimos se necessário
- Re-executar o pipeline após a correção do mapeamento para gerar previsões TxGNN
- Obter MOA completo via DrugBank API (mecanismo de ação via receptor VDR — Vitamin D Receptor)
- Consultar a bula TFDA para extrair advertências e contraindicações e preencher os campos de segurança
- Verificar se existem registros ANVISA sob nomes alternativos (ex.: "calcipotriol", "calcipotriene") antes de concluir que o produto está totalmente ausente do mercado brasileiro
## Aviso de isenção de responsabilidade

Este conteúdo é apenas para fins de pesquisa e não constitui aconselhamento médico.
É necessária validação clínica antes de qualquer aplicação clínica.

---


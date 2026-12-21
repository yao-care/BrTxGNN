---
layout: default
title: Cefazolin Sodium
parent: Apenas Predição do Modelo (L5)
nav_order: 204
evidence_level: L5
indication_count: 8
drugbank_id: DB01327
monitor_inn: "Cefazolin"
predicted_indications: ["infectious otitis media", "bronchitis", "middle ear disease", "chronic otitis media", "suppurative otitis media", "otosalpingitis", "non-suppurative otitis media", "allergic otitis media"]
last_modified_at: 2026-12-22
description: "Cefazolin Sodium: nova indicação prevista, Infectious otitis media (nível de evidência L5). Indicação original: CEFALOSPORINAS"
---

# Cefazolin Sodium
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

## Cefazolin Sodium: Infectious otitis media
{: .text-alpha }

## Resumo

Cefazolin sódica é um antibiótico cefalosporínico de primeira geração, classicamente utilizado na profilaxia cirúrgica e no tratamento de infecções bacterianas por germes Gram-positivos e alguns Gram-negativos. O modelo TxGNN **não gerou nenhuma previsão de reposicionamento** para este fármaco com os dados disponíveis neste Evidence Pack. Não há indicações previstas, ensaios clínicos vinculados nem literatura associada para avaliação — o que inviabiliza a análise de reposicionamento neste ciclo.

---

## Visão Geral Rápida

| Item | Conteúdo |
|------|----------|
| Indicação Original | CEFALOSPORINAS; ANTIBIOTICOS SISTEMICOS SIMPLES |
| Nova Indicação Prevista | Infectious otitis media |
| Pontuação de Previsão TxGNN | 0.9944 |
| Nível de Evidência | L5 — sem previsão de modelo ou estudos vinculados |
| Situação no Mercado Brasileiro | Comercializado (registros ativos: 8 de 9) |
| Número de Registros | 9 (ativos: 8) |
| Decisão Recomendada | Hold |

---

## Por que Não Há Previsão?

Cefazolin sódica é uma cefalosporina de primeira geração cujo mecanismo de ação envolve a inibição da síntese da parede celular bacteriana por ligação às proteínas de ligação à penicilina (PBPs). Apesar de ser um fármaco amplamente conhecido e utilizado em todo o mundo, o Evidence Pack retornou **zero registros regulatórios** e **zero indicações previstas pelo TxGNN**.

As causas mais prováveis para a ausência de previsões são:

1. **Falha no mapeamento DrugBank**: A consulta ao DrugBank retornou 1 resultado, mas o campo `drugbank_id` permaneceu nulo.
2. **Divergência de nomenclatura na busca regulatória**: A busca utilizou "CEFAZOLIN SODIUM" (inglês), mas a ANVISA registra o fármaco como **"cefazolina sódica"** (português). Essa discrepância provavelmente causou o retorno de 0 resultados.
3. **Dados de segurança ausentes**: Sem advertências e contraindicações da bula oficial, a etapa de triagem de segurança (S1) está bloqueada, conforme sinalizado pelo gap DG001 classificado como *Blocking*.

---

## Informações de Comercialização no Brasil

<!-- licenses:begin -->

| Registro | Produto | Situação |
|------|------|------|
| 100630177 | CEZOLIN | Ativo |
| 100630247 | CEFAZOLINA SÓDICA | Ativo |
| 104971340 | CEFAZOLINA SÓDICA | Ativo |
| 110110011 | CEFAZOLINA SÓDICA | Ativo |
| 116370093 | FAZOLON | Ativo |
| 155620003 | KEFAZOL | Ativo |
| 155620055 | CEFAZOLINA SÓDICA | Ativo |
| 174200014 | CEFAZOLINA SÓDICA | Ativo |
| 100410198 | CEFAZOLINA SÓDICA | Cancelado |

<!-- licenses:end -->

## Considerações de Segurança

Consulte a bula para informações de segurança.

---

## Conclusão e Próximos Passos

**Decisão: Hold**

**Justificativa:**
O Evidence Pack não contém dados suficientes para avaliar o potencial de reposicionamento da cefazolin sódica. A ausência de `drugbank_id`, de registros regulatórios válidos e de previsões TxGNN impede qualquer análise de reposicionamento neste ciclo.

**Para prosseguir, é necessário:**
- Repetir a busca regulatória com nomenclatura em português: **"cefazolina sódica"** ou pelo código ATC **J01DB04**
- Resolver o mapeamento DrugBank (verificar se o ID correto é **DB01327**) e reexecutar o pipeline TxGNN com o ID confirmado
- Baixar a bula ANVISA/TFDA para extrair advertências, contraindicações e MOA oficial (gap DG001 — bloqueante)
- Após correção de nomenclatura e mapeamento, gerar novo Evidence Pack e reavaliar
## Aviso de isenção de responsabilidade

Este conteúdo é apenas para fins de pesquisa e não constitui aconselhamento médico.
É necessária validação clínica antes de qualquer aplicação clínica.

---


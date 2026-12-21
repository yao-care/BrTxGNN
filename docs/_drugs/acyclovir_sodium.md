---
layout: default
title: Acyclovir Sodium
parent: Apenas Predição do Modelo (L5)
nav_order: 27
evidence_level: L5
indication_count: 10
drugbank_id: DB00787
monitor_inn: "Acyclovir"
predicted_indications: ["punctate epithelial keratoconjunctivitis", "common wart", "post-infectious neuralgia", "hepatitis C induced liver cirrhosis", "eosinophilic pustular folliculitis", "sequela of COVID-19", "vulvovaginal candidiasis", "papular urticaria", "disease of orbital region", "epidemic keratoconjunctivitis"]
last_modified_at: 2026-12-22
description: "Acyclovir Sodium: nova indicação prevista, Punctate epithelial keratoconjunctivitis (nível de evidência L5). Indicação original: ANTIVIROTICOS (INIBE REPLICACAO VIROTICA)"
---

# Acyclovir Sodium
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

## Acyclovir Sodium: Punctate epithelial keratoconjunctivitis
{: .text-alpha }

## Resumo em Uma Frase

Acyclovir Sodium é a forma sódica do aciclovir, antiviral da classe dos análogos de nucleosídeos, amplamente reconhecido pelo tratamento de infecções por herpesvírus (herpes simples, varicela e herpes-zóster).
Sem indicação prevista, **não há ensaios clínicos nem publicações** vinculados a candidatos de reposicionamento nesta análise.

<!-- review:begin br-lic-20261106-acyclovir_sodium-1 -->

> **Correção de verificação (2026-11-06)**: Texto original: “Acyclovir Sodium é a forma sódica do aciclovir, antiviral da classe dos análogos de nucleosídeos, amplamente reconhecido pelo tratamento de infecções por herpesvírus (herpes simples, varicela e herpes-zóster). / No ciclo atual de análise, o modelo TxGNN **não gerou previsões de reposicionamento** para este fármaco — condição diretamente associada à ausência de registro no sistema regulatório brasileiro.” Removido: a afirmação de que os registros estariam cancelados, vencidos ou inválidos não correspondia aos dados de registro (dados abertos de medicamentos da ANVISA, em 2026-11-06). Fonte: [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv).

<!-- review:end br-lic-20261106-acyclovir_sodium-1 -->

---

## Visão Geral Rápida

| Item | Conteúdo |
|------|------|
| Indicação Original | ANTIVIROTICOS (INIBE REPLICACAO VIROTICA); ANTIVIROTICOS; ANTIVIRAIS |
| Nova Indicação Prevista | Punctate epithelial keratoconjunctivitis |
| Pontuação de Previsão TxGNN | 0.9967 |
| Nível de Evidência | Não avaliável |
| Situação no Mercado Brasileiro | Comercializado (registros ativos: pelo menos 18) |
| Número de Registros | pelo menos 20 |
| Decisão Recomendada | Hold |

---

## Evidências de Ensaios Clínicos

Atualmente não há ensaios clínicos relacionados registrados.

---

## Evidências da Literatura

Atualmente não há literatura relacionada.

---

## Informações de Comercialização no Brasil

<!-- licenses:begin -->

| Registro | Produto | Situação |
|------|------|------|
| 100470317 | HERPESIL | Ativo |
| 100470329 | ACICLOVIR | Ativo |
| 100630265 | ACICLOVIR | Ativo |
| 105730063 | HPMIX | Ativo |
| 105730556 | ACICLOVIR | Ativo |
| 105830964 | ACICLOVIR | Ativo |
| 115600082 | ACIVIRAX | Ativo |
| 115600204 | ACICLOVIR | Ativo |
| 116370164 | ACICLOVIR SÓDICO | Ativo |
| 116370214 | ZORVY | Ativo |
| 123520057 | ACICLOVIR | Ativo |
| 125680111 | ACICLOVIR | Ativo |
| 141070018 | HERVIRAX | Ativo |
| 143810181 | ACICLOVIR | Ativo |
| 154230300 | ACICLOVIR | Ativo |
| 155840323 | HECLIVIR | Ativo |
| 155840478 | ACICLOVIR | Ativo |
| 167730634 | ACICLOVIR | Ativo |
| 100410192 | ZYNVIR | Cancelado |
| 154230053 | ACICLOVIR | Cancelado |

Os dados contêm apenas parte dos registros; a lista pode estar incompleta.

<!-- licenses:end -->

## Considerações de Segurança

Consulte a bula para informações de segurança.

---

## Conclusão e Próximos Passos

**Decisão: Hold**

**Justificativa:**
O pipeline TxGNN não retornou nenhuma previsão de reposicionamento para Acyclovir Sodium neste ciclo de análise.

<!-- review:begin br-lic-20261106-acyclovir_sodium-2 -->

> **Correção de verificação (2026-11-06)**: Texto original: “O pipeline TxGNN não retornou nenhuma previsão de reposicionamento para Acyclovir Sodium neste ciclo de análise. A ausência de registro regulatório no Brasil, combinada às lacunas de dados em mecanismo de ação e segurança, impede qualquer avaliação de viabilidade neste momento.” Removido: a afirmação de que os registros estariam cancelados, vencidos ou inválidos não correspondia aos dados de registro (dados abertos de medicamentos da ANVISA, em 2026-11-06). Fonte: [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv).

<!-- review:end br-lic-20261106-acyclovir_sodium-2 -->

**Para prosseguir, é necessário:**
- Confirmar o status junto à ANVISA — o fármaco pode estar cadastrado sob o INN simplificado **"Aciclovir"**, sem o sufixo sódico
- Integrar os dados de mecanismo de ação ao Evidence Pack (a consulta ao DrugBank retornou 1 resultado, mas os campos não foram preenchidos)
- Coletar advertências, contraindicações e interações medicamentosas a partir da bula oficial
- Reprocessar o pipeline com os dados regulatórios corrigidos para habilitar as previsões TxGNN

<!-- review:begin br-lic-20261106-acyclovir_sodium-3 -->

> **Correção de verificação (2026-11-06)**: Texto original: “Confirmar o status junto à ANVISA — o fármaco pode estar cadastrado sob o INN simplificado **"Aciclovir"**, sem o sufixo sódico, o que explicaria o retorno de 0 registros na consulta atual” Removido: o número ou a situação dos registros informado não correspondia aos dados de registro (dados abertos de medicamentos da ANVISA, em 2026-11-06). Fonte: [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv).

<!-- review:end br-lic-20261106-acyclovir_sodium-3 -->

<!-- review:begin br-lic-20261106-acyclovir_sodium-4 -->

> **Correção de verificação (2026-11-06)**: Texto original: “Coletar advertências, contraindicações e interações medicamentosas a partir da bula oficial (ANVISA/TFDA)” Removido: texto residual do modelo taiwanês (TFDA), que não se aplica a esta página. Fonte: [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv).

<!-- review:end br-lic-20261106-acyclovir_sodium-4 -->

<!-- review:begin log -->

## Registro de verificação

Abaixo está o registro de verificação desta página: afirmações conferidas com os dados oficiais de registro (dados abertos de medicamentos da ANVISA). As correções se limitam a fatos básicos; as previsões do modelo, os níveis de evidência e as conclusões não foram reescritos.

| Data da verificação | Item | Ação | Fonte |
|------|------|------|------|
| 2026-11-06 | Removido: “No ciclo atual de análise, o modelo TxGNN **não gerou previsões de reposicionamento** para este fármaco — condição diretamente associada à a” | Corrigido | [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-11-06 | Removido: “A ausência de registro regulatório no Brasil, combinada às lacunas de dados em mecanismo de ação e segurança, impede qualquer avaliação de v” | Corrigido | [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-11-06 | Removido: “o que explicaria o retorno de 0 registros na consulta atual” | Corrigido | [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-11-06 | Removido: “(ANVISA/TFDA)” | Corrigido | [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |

<!-- review:end log -->

## Aviso de isenção de responsabilidade

Este conteúdo é apenas para fins de pesquisa e não constitui aconselhamento médico.
É necessária validação clínica antes de qualquer aplicação clínica.

---


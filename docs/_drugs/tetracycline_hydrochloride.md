---
layout: default
title: Tetracycline Hydrochloride
parent: Apenas Predição do Modelo (L5)
nav_order: 921
evidence_level: L5
indication_count: 4
drugbank_id: DB00759
monitor_inn: "Tetracycline"
predicted_indications: ["punctate epithelial keratoconjunctivitis", "chronic ethmoidal sinusitis", "chronic rhinosinusitis", "paranasal sinus neoplasm (disease)"]
last_modified_at: 2026-12-22
description: "Tetracycline Hydrochloride: nova indicação prevista, Punctate epithelial keratoconjunctivitis (nível de evidência L5). Indicação original: CLASSE DAS TETRACICLINAS"
---

# Tetracycline Hydrochloride
{: .fs-9 }

Nível de evidência: **L5** | Indicações previstas: **4** 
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

## Tetracycline Hydrochloride: Punctate epithelial keratoconjunctivitis
{: .text-alpha }

## Resumo em Uma Frase

Cloridrato de Tetraciclina (Tetracycline Hydrochloride) é um antibiótico de amplo espectro da classe das tetraciclinas, historicamente utilizado no tratamento de diversas infecções bacterianas.
O modelo TxGNN **não gerou nenhuma previsão de reposicionamento** para este fármaco no presente ciclo de análise,
e **não há registros de comercialização no Brasil** recuperados neste Evidence Pack, impossibilitando uma avaliação completa.

---

## Visão Geral Rápida

| Item | Conteúdo |
|------|------|
| Indicação Original | CLASSE DAS TETRACICLINAS; ANTINFECCIOSOS TOPICOS PARA USO OFTALMICO; ANTIBIOTICOS SISTEMICOS SIMPLES; ANTIMICOTICO; PRODS GINECOLOGICOS ANTINFECC TOPICOS ASSOC MEDICAMENTOSAS |
| Nova Indicação Prevista | Punctate epithelial keratoconjunctivitis |
| Pontuação de Previsão TxGNN | 0.9958 |
| Nível de Evidência | Abaixo de L5 (sem previsões do modelo) |
| Situação no Mercado Brasileiro | Comercializado (registros ativos: 10 de 11) |
| Número de Registros | 11 (ativos: 10) |
| Decisão Recomendada | **Hold** |

---

## Por que Não É Possível Avaliar o Reposicionamento

O pipeline de coleta de dados apresentou as seguintes lacunas críticas que impedem a análise:

**Ausência de previsões TxGNN:** A etapa mais fundamental do relatório — a previsão de nova indicação — não produziu resultados. Isso pode indicar que o fármaco não foi mapeado corretamente ao vocabulário do DrugBank no conhecimento do modelo, ou que sua entrada no pipeline de predição foi interrompida antes da geração de candidatos.

A consulta ao DrugBank retornou 1 resultado (status: *success*), mas as informações não foram integradas ao Evidence Pack.

<!-- review:begin br-lic-20261106-tetracycline_hydrochloride-1 -->

> **Correção de verificação (2026-11-06)**: Texto original: “**Dados regulatórios brasileiros ausentes:** A consulta à ANVISA retornou 0 registros para "TETRACYCLINE HYDROCHLORIDE". Isso não significa necessariamente que o fármaco seja inexistente no Brasil — pode haver divergência no nome de busca (e.g., "Tetraciclina", "Tetracycline base") ou registros sob nomes de combinações. A consulta ao DrugBank retornou 1 resultado (status: *success*), mas as informações não foram integradas ao Evidence Pack.” Removido: a indicação de produtos de princípio ativo único ou em associação não correspondia aos dados de registro (dados abertos de medicamentos da ANVISA, em 2026-11-06). Fonte: [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv).

<!-- review:end br-lic-20261106-tetracycline_hydrochloride-1 -->

**Mecanismo de ação e segurança não disponíveis:** Sem o DrugBank ID vinculado e sem o PDF da bula processado, os campos de MOA, advertências e contraindicações permanecem em branco.

---

## Informações de Comercialização no Brasil

<!-- licenses:begin -->

| Registro | Produto | Situação |
|------|------|------|
| 103700010 | TETRACLIN | Ativo |
| 103700567 | CLORIDRATO DE TETRACICLINA | Ativo |
| 103920054 | FUNGITRIN | Ativo |
| 109170009 | TETRAMED | Ativo |
| 109170071 | CLORIDRATO DE TETRACICLINA | Ativo |
| 115600027 | CINATREX | Ativo |
| 115600269 | OFITE PLUS | Ativo |
| 116370017 | NOVASUTIN | Ativo |
| 125680171 | CLORIDRATO DE TETRACICLINA | Ativo |
| 158190016 | TERICIN AT | Ativo |
| 177940048 | OFITE PLUS | Cancelado |

<!-- licenses:end -->

## Conclusão e Próximos Passos

**Decisão: Hold**

**Justificativa:**
O Evidence Pack está incompleto em seus campos mais críticos — não há previsão de indicação, não há dados regulatórios nacionais e não há informações de segurança processadas. Prosseguir com qualquer avaliação neste estado representaria um risco de análise baseada em dados nulos.

**Para prosseguir, é necessário:**
- **[Alta prioridade]** Recuperar e integrar o registro DrugBank identificado (1 resultado encontrado) para obter DrugBank ID, MOA e categorias farmacológicas
- **[Alta prioridade]** Re-executar o pipeline TxGNN com o DrugBank ID correto para gerar previsões de reposicionamento
- **[Alta prioridade]** Ampliar a busca na ANVISA com variações do nome: "Tetraciclina", "Tetracycline", "Tetracycline HCl", incluindo combinações (ex.: pomadas, colírios)
- **[Média prioridade]** Processar a bula oficial (ANVISA ou DrugBank) para preencher advertências, contraindicações e interações medicamentosas
- Verificar se o fármaco deve ser pesquisado como componente de combinação (ex.: com bismuto, metronidazol) que poderia alterar o escopo da análise

<!-- review:begin log -->

## Registro de verificação

Abaixo está o registro de verificação desta página: afirmações conferidas com os dados oficiais de registro (dados abertos de medicamentos da ANVISA). As correções se limitam a fatos básicos; as previsões do modelo, os níveis de evidência e as conclusões não foram reescritos.

| Data da verificação | Item | Ação | Fonte |
|------|------|------|------|
| 2026-11-06 | Removido: “**Dados regulatórios brasileiros ausentes:** A consulta à ANVISA retornou 0 registros para "TETRACYCLINE HYDROCHLORIDE". Isso não significa ” | Corrigido | [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |

<!-- review:end log -->

## Aviso de isenção de responsabilidade

Este conteúdo é apenas para fins de pesquisa e não constitui aconselhamento médico.
É necessária validação clínica antes de qualquer aplicação clínica.

---


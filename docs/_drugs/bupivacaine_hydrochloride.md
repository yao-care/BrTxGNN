---
layout: default
title: Bupivacaine Hydrochloride
parent: Apenas Predição do Modelo (L5)
nav_order: 162
evidence_level: L5
indication_count: 4
drugbank_id: DB00297
monitor_inn: "Bupivacaine"
predicted_indications: ["acrodermatitis chronica atrophicans", "neonatal dermatomyositis", "secondary interstitial lung disease specific to childhood associated with a connective tissue disease", "amyopathic dermatomyositis"]
last_modified_at: 2026-12-22
description: "Bupivacaine Hydrochloride: nova indicação prevista, Acrodermatitis chronica atrophicans (nível de evidência L5). Indicação original: ANESTESICOS LOCAIS"
---

# Bupivacaine Hydrochloride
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

## Bupivacaine Hydrochloride: Acrodermatitis chronica atrophicans
{: .text-alpha }

## Resumo

Bupivacaine Hydrochloride é um anestésico local da classe das amidas, amplamente utilizado em procedimentos de anestesia regional, bloqueios nervosos periféricos e analgesia obstétrica.
O modelo TxGNN **não gerou nenhuma previsão de reposicionamento** para este fármaco nesta execução do pipeline.
Combinado à ausência de registro no mercado brasileiro e à falta de dados de segurança, a avaliação completa está **bloqueada** neste momento.

---

## Visão Geral Rápida

| Item | Conteúdo |
|------|------|
| Indicação Original | ANESTESICOS LOCAIS |
| Nova Indicação Prevista | Acrodermatitis chronica atrophicans |
| Pontuação de Previsão TxGNN | 0.9923 |
| Nível de Evidência | — (sem previsão gerada) |
| Situação no Mercado Brasileiro | Comercializado (registros ativos: 13 de 13) |
| Número de Registros ANVISA | 13 (ativos: 13) |
| Decisão Recomendada | Hold |

---

## Por que Não Há Previsão Disponível?

O Evidence Pack recebido apresenta o campo `predicted_indications` vazio. As causas mais prováveis são:

1. **`drugbank_id` ausente**: O campo está como `null`, o que pode ter impedido a resolução do nó correspondente no grafo de conhecimento TxGNN. Bupivacaine Hydrochloride possui entrada confirmada no DrugBank (a consulta retornou 1 resultado), mas o ID não foi propagado para o JSON.
2. **Falha no mapeamento de nó**: Mesmo com o DrugBank resolvido, pode ter ocorrido divergência entre o nome padronizado e o vocabulário interno do grafo TxGNN.
3. **Interrupção de pipeline**: O `query_log` mostra que a etapa DrugBank foi concluída com sucesso, mas não há registro de execução da etapa de predição KG/DL.

> **Nota contextual**: Apesar da lacuna, Bupivacaine é um fármaco de interesse crescente em pesquisas de reposicionamento, especialmente em oncologia (efeitos antiproliferativos descritos em modelos in vitro) e em condições de dor crônica. Estes caminhos podem ser relevantes numa nova execução do pipeline com os dados corrigidos.

---

## Lacunas de Dados que Bloqueiam a Avaliação

| ID | Item Faltante | Severidade | Impacto |
|----|---------------|------------|---------|
| DG001 | Advertências e contraindicações da bula (ANVISA/FDA) | Bloqueante | Impede a avaliação de segurança |
| DG002 | Mecanismo de Ação (MOA) | Alto | Impede a análise de relação mecanística com novas indicações |

---

## Informações de Comercialização no Brasil

<!-- licenses:begin -->

| Registro | Produto | Situação |
|------|------|------|
| 102980053 | NEOCAINA | Ativo |
| 102980077 | NEOCAINA PESADA | Ativo |
| 102980350 | NEOCAÍNA COM VASOCONSTRITOR | Ativo |
| 102980616 | NOVABUPI PESADA | Ativo |
| 103870053 | CLORIDRATO DE BUPIVACAÍNA | Ativo |
| 103870055 | CLORIDRATO DE BUPIVACAÍNA HIPERBÁRICA | Ativo |
| 103870087 | HYPOBUP H | Ativo |
| 103870088 | HYPOBUP | Ativo |
| 104970185 | BUPSTESIC | Ativo |
| 104970207 | BUPSTESIC COM VASO | Ativo |
| 104971448 | BUPICAN | Ativo |
| 113430108 | TRADINOL | Ativo |
| 113430168 | CLORIDRATO DE BUPIVACAÍNA + GLICOSE | Ativo |

<!-- licenses:end -->

Nenhum registro ANVISA foi localizado para Bupivacaine Hydrochloride na consulta realizada em 26/03/2026 (0 registros).

> Bupivacaine é amplamente comercializado em outros mercados (EUA, Europa, Japão). A ausência de registro no Brasil pode refletir uma limitação da consulta (ex.: busca por nome exato versus nome genérico simplificado) e deve ser verificada diretamente no portal ANVISA.

---

## Conclusão e Próximos Passos

**Decisão: Hold**

**Justificativa:**
Sem previsões TxGNN e sem registro brasileiro, não há base suficiente para avançar na avaliação de reposicionamento. As lacunas são remediáveis com ações pontuais de correção de dados.

**Para prosseguir, é necessário:**
- Preencher o campo `drugbank_id` (ex.: DB00297) e re-executar o pipeline TxGNN
- Verificar se `BUPIVACAINE` (sem "HYDROCHLORIDE") retorna registros ANVISA
- Obter dados de segurança (advertências, contraindicações) consultando a bula no portal FDA/ANVISA
## Aviso de isenção de responsabilidade

Este conteúdo é apenas para fins de pesquisa e não constitui aconselhamento médico.
É necessária validação clínica antes de qualquer aplicação clínica.

---


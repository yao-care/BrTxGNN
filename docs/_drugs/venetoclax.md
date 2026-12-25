---
layout: default
title: Venetoclax
parent: Apenas Predição do Modelo (L5)
nav_order: 668
evidence_level: L5
indication_count: 6
last_modified_at: 2026-11-24
monitor_inn: "Venetoclax"
predicted_indications: ["Hodgkins lymphoma", "chronic myelogenous leukemia, BCR-ABL1 positive", "Ewing sarcoma", "follicular lymphoma", "metastatic neoplasm", "malignant spiradenoma"]
description: "Venetoclax: nova indicação prevista, Hodgkins lymphoma (nível de evidência L5). No Brasil, registros na ANVISA: 1 (ativos: 1)"
---

# Venetoclax
{: .fs-9 }

Nível de evidência: **L5** | Indicações previstas: **6** 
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

## Venetoclax: Hodgkins lymphoma
{: .text-alpha }

## Resumo em Uma Frase

Venetoclax é um inibidor da proteína BCL-2, originalmente associado ao tratamento da leucemia linfoblástica/linfocítica aguda e da síndrome de Richter.
Para essa indicação específica, porém, **não há ensaios clínicos nem publicações** nos dados compilados: a previsão se apoia apenas no modelo.

## Visão Geral Rápida

| Item | Conteúdo |
|------|------|
| Indicação Original | Não consta nos dados locais |
| Nova Indicação Prevista | Hodgkins lymphoma |
| Pontuação de Previsão TxGNN | 0.9951 |
| Nível de Evidência | L5 |
| Situação no Mercado Brasileiro | Comercializado (registros ativos: 1 de 1) |
| Número de Registros | 1 (ativos: 1) |
| Decisão Recomendada | Hold |

## Por que Esta Previsão é Razoável?

Venetoclax é um inibidor seletivo de BCL-2, proteína que impede a morte programada (apoptose) das células tumorais. Ao bloquear essa proteína, o fármaco restaura a capacidade das células malignas de entrar em apoptose. Os dados compilados não trazem uma descrição formal do mecanismo de ação, mas as publicações incluídas descrevem venetoclax como um antagonista oral potente e seletivo de BCL-2.

A leucemia linfocítica crônica (LLC/LLPC) depende da superexpressão de BCL-2 para sobreviver, e a LLC é uma doença em que venetoclax já é terapia estabelecida. A variante com IGHV mutado é apenas um subtipo molecular da LLC, o que torna o vínculo mecanístico forte.

Ressalva importante: não foram fornecidos estudos específicos para esse subtipo. Seriam necessários dados de subgrupos de ensaios já existentes em LLC (como MURANO e CLL14) para sustentar a indicação com evidência real.

## Evidências de Ensaios Clínicos

Atualmente não há ensaios clínicos relacionados registrados para esta indicação.

## Evidências da Literatura

Não há literatura que avalie venetoclax nesta indicação específica. A publicação mais próxima, listada abaixo, refere-se a um subtipo vizinho da LLC e traz apenas contexto biológico.

| PMID | Ano | Tipo | Periódico | Principais Achados |
|------|-----|------|------|---------|
| [35158929](https://pubmed.ncbi.nlm.nih.gov/35158929/) | 2022 | Revisão (análise biológica) | Cancers | Análise da estrutura e função do receptor de células B (BCR) tumoral na LLC, distinguindo os subtipos com IGHV não mutado (pior prognóstico) e mutado (melhor prognóstico). Não é evidência clínica de eficácia de venetoclax. |

## Informações de Comercialização no Brasil

<!-- licenses:begin -->

| Registro | Produto | Empresa detentora | Situação |
|------|------|------|------|
| 198600014 | VENCLEXTA | ABBVIE FARMACÊUTICA LTDA. | Ativo |

<!-- licenses:end -->

<!-- review:begin br-lf-20261225-venetoclax-1 -->

## Resumo dos fatos dos registros no Brasil

Esta tabela é gerada pelo programa a partir dos dados abertos de medicamentos da ANVISA usados neste relatório. Os dados de Venetoclax têm 1 registros: 1 vigentes e 0 cancelados. Os números da tabela contam apenas os registros vigentes, e o texto da coluna de itens é transcrito da ANVISA, sem tradução.

| Categoria | Item (como consta na ANVISA) | Registros vigentes |
|------|------|------|
| Classe terapêutica | OUTROS AGENTES ANTINEOPLÁSICOS | 1 |
| Categoria regulatória | Novo | 1 |
| Composição | Monofármaco | 1 |
| Empresa detentora | 15800545000150 - ABBVIE FARMACÊUTICA LTDA. | 1 |

Fonte: dados abertos de medicamentos da ANVISA, conforme os dados usados neste relatório; contagem sobre os 1 registros vigentes. O programa recalcula esta tabela sempre que os dados de registro mudam. Consultado em 2026-12-25.

<!-- review:end br-lf-20261225-venetoclax-1 -->

## Considerações de Segurança

- **Interações Medicamentosas**: foram identificadas 100 interações no total; as 20 primeiras consultadas incluem:
  - **Graves (Major)**: aprepitanto, dexametasona, claritromicina, eliglustat, rolapitanto, fidaxomicina, cobicistate, deferiprona e samário (153Sm) lexidronam.
  - **Moderadas**: alvimopano, loperamida, cimetidina, naldemedina, metreleptina, miconazol, rifaximina, clotrimazol, troglitazona e deferasirox.
  - **Leve (Minor)**: naloxegol.
- Outras publicações compiladas indicam risco de síndrome de lise tumoral e mielossupressão, além da necessidade de ajuste de dose com inibidores fortes de CYP3A (por exemplo, posaconazol).

Para advertências e contraindicações formais, consulte a bula.

## Conclusão e Próximos Passos

**Decisão: Hold**

**Justificativa:**
- A previsão tem pontuação alta e base mecanística sólida (dependência de BCL-2 na LLC), mas não há ensaios nem literatura específicos para o subtipo com IGHV mutado (nível L5). Além disso, os dados de segurança da bula estão ausentes.

<!-- review:begin br-lic-20261124c-venetoclax-1 -->

> **Correção de verificação (2026-11-24)**: Texto original: “Além disso, o fármaco não consta como comercializado no Brasil, e os dados de segurança da bula estão ausentes.” Corrigido conforme os dados abertos de medicamentos da ANVISA: o medicamento tem registros no Brasil (válidos e cancelados), listados na tabela da seção de informações de comercialização; os números atualizados estão no resumo rápido. Só foi retirada a premissa errada; o restante do texto não foi alterado. Fonte: [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv).

<!-- review:end br-lic-20261124c-venetoclax-1 -->

**Para prosseguir, é necessário:**
- Extrair dados de subgrupos por status de IGHV de ensaios existentes em LLC (MURANO, CLL14 e outros).
- Obter a bula da ANVISA (advertências e contraindicações) e confirmar a situação regulatória atual do venetoclax no Brasil.
- Obter dados detalhados do mecanismo de ação (MOA).
- Definir plano de monitoramento de segurança (síndrome de lise tumoral, mielossupressão, interações com inibidores de CYP3A).

<!-- review:begin log -->

## Registro de verificação

Abaixo está o registro de verificação desta página: afirmações conferidas com os dados oficiais de registro (dados abertos de medicamentos da ANVISA). As correções se limitam a fatos básicos; as previsões do modelo, os níveis de evidência e as conclusões não foram reescritos.

| Data da verificação | Item | Ação | Fonte |
|------|------|------|------|
| 2026-11-24 | “Além disso, o fármaco não consta como comercializado no Brasil, e os dados de segurança da bula estão ausentes.” → “Além disso, os dados de segurança da bula estão ausentes.” | Corrigido | [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-12-25 | Resumo dos fatos dos registros da ANVISA no Brasil (contagem sobre 1 registros vigentes) | Seção com fontes acrescentada | [ANVISA — dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |

<!-- review:end log -->

## Aviso de isenção de responsabilidade

Este conteúdo é apenas para fins de pesquisa e não constitui aconselhamento médico.
É necessária validação clínica antes de qualquer aplicação clínica.

---


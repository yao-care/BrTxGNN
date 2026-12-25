---
layout: default
title: Methylprednisolone Acetate
parent: Apenas Predição do Modelo (L5)
nav_order: 617
evidence_level: L5
indication_count: 8
drugbank_id: DB00959
monitor_inn: "Methylprednisolone"
predicted_indications: ["alopecia mucinosa", "telogen effluvium", "Quinquaud's folliculitis decalvans", "alopecia antibody deficiency", "hereditary hypotrichosis with recurrent skin vesicles", "alopecia-intellectual disability-hypergonadotropic hypogonadism syndrome", "atrichia with papular lesions", "alopecia universalis onychodystrophy vitiligo"]
last_modified_at: 2026-12-22
description: "Methylprednisolone Acetate: nova indicação prevista, Alopecia mucinosa (nível de evidência L5). Indicação original: GLICOCORTICOIDES SISTEMICOS"
---

# Methylprednisolone Acetate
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

## Methylprednisolone Acetate: Alopecia mucinosa
{: .text-alpha }

## Resumo em Uma Frase

A metilprednisolona acetato é um glicocorticoide de uso sistêmico, comercializado no Brasil.
O modelo TxGNN prevê que pode ser eficaz para **alopecia mucinosa (alopecia mucinosa)**, mas até o momento há **0 ensaios clínicos** e **0 publicações** apoiando esta direção. Trata-se, portanto, de uma previsão exclusivamente computacional.

## Visão Geral Rápida

| Item | Conteúdo |
|------|------|
| Indicação Original | GLICOCORTICOIDES SISTEMICOS |
| Nova Indicação Prevista | Alopecia mucinosa |
| Pontuação de Previsão TxGNN | 0.9999 |
| Nível de Evidência | L5 |
| Situação no Mercado Brasileiro | Comercializado (registros ativos: 2 de 2) |
| Número de Registros | 2 (ativos: 2) |
| Decisão Recomendada | Hold |

## Por que Esta Previsão é Razoável?

Segundo a seção “Mechanism of Action” da bula aprovada pela FDA dos EUA (Prescribing Information) para Methylprednisolone Acetate (tradução não oficial): “Os glicocorticoides de ocorrência natural (hidrocortisona e cortisona), que também têm propriedades de retenção de sal, são usados como terapia de reposição em estados de deficiência adrenocortical. Seus análogos sintéticos são usados principalmente por seus potentes efeitos anti-inflamatórios em distúrbios de muitos sistemas orgânicos.” Texto original em inglês: "Naturally occurring glucocorticoids (hydrocortisone and cortisone), which also have salt-retaining properties, are used as replacement therapy in adrenocortical deficiency states. Their synthetic analogs are primarily used for their potent anti-inflammatory effects in disorders of many organ systems." ([DailyMed: methylprednisolone prescribing information, American Health Packaging](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=97256c7e-5694-4148-926f-594b9d5c34f4), versão de 2026-07-01; acessado em 2026-12-21). Como glicocorticoide, a metilprednisolona tem ação anti-inflamatória e imunossupressora, que poderia atuar sobre o infiltrado inflamatório ao redor dos folículos pilosos.

Na dermatologia, corticosteroides intralesionais são usados de forma empírica em doenças inflamatórias foliculares, o que torna a hipótese plausível do ponto de vista biológico. Ainda assim, essa ligação não pode ser verificada com os dados disponíveis: não há ensaios clínicos nem literatura sobre esta doença.

A pontuação do TxGNN é muito alta (0,9999), mas ela expressa apenas a posição do modelo, não demonstra benefício clínico. A previsão deve ser tratada como hipótese a ser testada.

## Evidências de Ensaios Clínicos

Atualmente não há ensaios clínicos relacionados registrados.

## Evidências da Literatura

Atualmente não há literatura relacionada.

## Informações de Comercialização no Brasil

<!-- licenses:begin -->

| Registro | Produto | Situação |
|------|------|------|
| 104971212 | PREDI-MEDROL | Ativo |
| 121100428 | DEPO-MEDROL | Ativo |

<!-- licenses:end -->

<!-- review:begin br-lf-20261225-methylprednisolone_acetate-1 -->

## Resumo dos fatos dos registros no Brasil

Esta tabela é gerada pelo programa a partir dos dados abertos de medicamentos da ANVISA usados neste relatório. Os dados de Methylprednisolone Acetate têm 2 registros: 2 vigentes e 0 cancelados. Os números da tabela contam apenas os registros vigentes, e o texto da coluna de itens é transcrito da ANVISA, sem tradução.

| Categoria | Item (como consta na ANVISA) | Registros vigentes |
|------|------|------|
| Classe terapêutica | GLICOCORTICOIDES SISTEMICOS | 2 |

Fonte: dados abertos de medicamentos da ANVISA, conforme os dados usados neste relatório; contagem sobre os 2 registros vigentes. O programa recalcula esta tabela sempre que os dados de registro mudam. Consultado em 2026-12-25.

<!-- review:end br-lf-20261225-methylprednisolone_acetate-1 -->

## Considerações de Segurança

Consulte a bula para informações de segurança.

## Conclusão e Próximos Passos

**Decisão: Hold**

**Justificativa:**
A previsão para alopecia mucinosa baseia-se apenas no modelo (nível L5), sem ensaios clínicos nem publicações sobre a doença, e os dados de mecanismo e de segurança estão incompletos.

**Para prosseguir, é necessário:**
- Obter e analisar a bula aprovada pela ANVISA (advertências e contraindicações), etapa que bloqueia a triagem de segurança
- Complementar os dados do mecanismo de ação (por exemplo, via DrugBank)
- Realizar busca sistemática de literatura e de registros de ensaios sobre corticosteroides em alopecia mucinosa
- Avaliar a compatibilidade de vias de administração (por exemplo, intralesional) com as apresentações registradas
- Se houver sinal na literatura, planejar estudo exploratório com monitoramento de segurança dermatológica e sistêmica

<!-- review:begin log -->

## Registro de verificação

Abaixo está o registro de verificação desta página: afirmações conferidas com os dados oficiais de registro (dados abertos de medicamentos da ANVISA). As correções se limitam a fatos básicos; as previsões do modelo, os níveis de evidência e as conclusões não foram reescritos. A frase que dizia não haver dados sobre o mecanismo de ação foi substituída por um trecho da bula oficial ou da base de dados citada (com tradução não oficial).

| Data da verificação | Item | Ação | Fonte |
|------|------|------|------|
| 2026-12-21 | Frase “não há dados sobre o mecanismo de ação” substituída por trecho da bula dos EUA | Frase sobre a falta de dados do mecanismo de ação substituída por um trecho com fonte | [DailyMed: methylprednisolone prescribing information, American Health Packaging](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=97256c7e-5694-4148-926f-594b9d5c34f4) |
| 2026-12-25 | Resumo dos fatos dos registros da ANVISA no Brasil (contagem sobre 2 registros vigentes) | Seção com fontes acrescentada | [ANVISA — dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |

<!-- review:end log -->

## Aviso de isenção de responsabilidade

Este conteúdo é apenas para fins de pesquisa e não constitui aconselhamento médico.
É necessária validação clínica antes de qualquer aplicação clínica.

---


---
layout: default
title: Docusate
parent: Apenas Predição do Modelo (L5)
nav_order: 274
evidence_level: L5
indication_count: 2
last_modified_at: 2026-11-24
description: "Docusate: nova indicação prevista, Síndrome de Plummer-Vinson (Plummer-Vinson syndrome) (nível de evidência L5). Indicação original: Laxantes irritantes ou estimulantes"
monitor_inn: "docusate"
predicted_indications: ["Plummer-Vinson syndrome", "vitamin B12- and folate-independent constitutional megaloblastic anemia"]
---

# Docusate
{: .fs-9 }

Nível de evidência: **L5** | Indicações previstas: **2** 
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

## Docusato: Do laxante estimulante à síndrome de Plummer-Vinson
{: .text-alpha }

## Resumo em Uma Frase

Docusato (docusate) é um surfactante aniônico, registrado no Brasil na categoria de laxantes irritantes ou estimulantes.
O modelo TxGNN prevê que pode ser eficaz para a **Síndrome de Plummer-Vinson (Plummer-Vinson syndrome)**,
mas atualmente há **0 ensaios clínicos** e **0 publicações** apoiando esta direção; trata-se apenas de uma previsão computacional.

## Visão Geral Rápida

| Item | Conteúdo |
|------|------|
| Indicação Original | Laxantes irritantes ou estimulantes |
| Nova Indicação Prevista | Síndrome de Plummer-Vinson (Plummer-Vinson syndrome) |
| Pontuação de Previsão TxGNN | 0,9918 |
| Nível de Evidência | L5 |
| Situação no Mercado Brasileiro | Comercializado (registros ativos: 1 de 1) |
| Número de Registros | 1 (ativos: 1) |
| Decisão Recomendada | Hold |

## Por que Esta Previsão é Razoável?

Segundo o ChEMBL (EMBL-EBI), o mecanismo de ação registrado para Docusate é (tradução não oficial): “Laxante surfactante”. Texto original em inglês: "Surfactant laxative" ([ChEMBL CHEMBL1477036 (docusate): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1477036), CC BY-SA 3.0; acessado em 2026-11-19). Segundo informações conhecidas, o docusato é um surfactante aniônico usado como emoliente fecal, pouco absorvido e de ação local na luz intestinal. Sua eficácia como laxante é a única indicação registrada no Brasil.

A síndrome de Plummer-Vinson é caracterizada por anemia ferropriva, disfagia e membranas esofágicas. Não foi identificado vínculo mecanístico crível com o docusato: um surfactante poderia, em teoria, alterar a permeabilidade da mucosa, mas isso não trataria a deficiência de ferro nem as membranas esofágicas, e poderia até prejudicar a absorção de nutrientes.

A pontuação alta do TxGNN (0,9918) reflete uma previsão do modelo TxGNN (aprendizado profundo), sem respaldo clínico ou da literatura. Deve ser interpretada com cautela, possivelmente como artefato da topologia da rede.

Uma segunda previsão do modelo, **anemia megaloblástica constitucional independente de vitamina B12 e folato** (pontuação de 0,9915), também não tem ensaios, literatura nem vínculo mecanístico plausível: o docusato não tem efeito conhecido sobre a eritropoese nem sobre o metabolismo de nucleotídeos.

## Informações de Comercialização no Brasil

<!-- licenses:begin -->

| Registro | Produto | Situação |
|------|------|------|
| 178170103 | HUMECTOL D | Ativo |

<!-- licenses:end -->

<!-- review:begin br-lf-20261225-docusate-1 -->

## Resumo dos fatos dos registros no Brasil

Esta tabela é gerada pelo programa a partir dos dados abertos de medicamentos da ANVISA usados neste relatório. Os dados de Docusate têm 1 registros: 1 vigentes e 0 cancelados. Os números da tabela contam apenas os registros vigentes, e o texto da coluna de itens é transcrito da ANVISA, sem tradução.

| Categoria | Item (como consta na ANVISA) | Registros vigentes |
|------|------|------|
| Classe terapêutica | LAXANTES IRRITANTES OU ESTIMULANTES | 1 |

Fonte: dados abertos de medicamentos da ANVISA, conforme os dados usados neste relatório; contagem sobre os 1 registros vigentes. O programa recalcula esta tabela sempre que os dados de registro mudam. Consultado em 2026-12-25.

<!-- review:end br-lf-20261225-docusate-1 -->

## Considerações de Segurança

- **Contraindicações (inferidas do grafo de conhecimento, não da bula):** doença ulcerosa péptica, deficiência de potássio, anemia falciforme, persistência hereditária de hemoglobina fetal, hiperoxalúria primária, hemocromatose hereditária, hemossiderose, doenças do metabolismo do ferro, doença de Wilson, retocolite ulcerativa, doença inflamatória intestinal, anemia hemolítica, apendicite, gastrite atrófica crônica, neuropatia óptica hereditária de Leber e gastroenterite. Observe que várias dessas condições (distúrbios do metabolismo do ferro e anemias) são pertinentes às indicações previstas.
- **Interações Medicamentosas** (4 identificadas):
  - Lactulose: moderada
  - Óleo mineral: moderada
  - Fenolftaleína: moderada
  - Linaclotida: leve

Para advertências e contraindicações oficiais, consulte a bula.

## Conclusão e Próximos Passos

**Decisão: Hold**

**Justificativa:**
A previsão se apoia apenas no modelo (L5), sem ensaios clínicos nem literatura, sem vínculo mecanístico plausível. Além disso, o grafo de conhecimento aponta contraindicações relacionadas ao metabolismo do ferro e a anemias, o que enfraquece ainda mais a hipótese.

<!-- review:begin br-lic-20261106-docusate-1 -->

> **Correção de verificação (2026-11-06)**: Texto original: “A previsão se apoia apenas no modelo (L5), sem ensaios clínicos nem literatura, sem vínculo mecanístico plausível, e o único registro no Brasil está cancelado.” Removido: a afirmação de que os registros estariam cancelados, vencidos ou inválidos não correspondia aos dados de registro (dados abertos de medicamentos da ANVISA, em 2026-11-06). Os números atualizados de registros estão no resumo rápido e nas informações de comercialização. Fonte: [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv).

<!-- review:end br-lic-20261106-docusate-1 -->

**Para prosseguir, é necessário:**
- Obter e analisar a bula na ANVISA (advertências e contraindicações oficiais), etapa bloqueante para a triagem de segurança
- Complementar os dados de mecanismo de ação (por exemplo, via DrugBank)
- Levantar evidências pré-clínicas ou clínicas que sustentem um vínculo biológico com a nova indicação
- Avaliar a viabilidade regulatória e comercial

<!-- review:begin br-lic-20261106-docusate-2 -->

> **Correção de verificação (2026-11-06)**: Texto original: “Avaliar a viabilidade regulatória e comercial, dado que não há registro vigente no Brasil” Removido: a afirmação de que os registros estariam cancelados, vencidos ou inválidos não correspondia aos dados de registro (dados abertos de medicamentos da ANVISA, em 2026-11-06). Os números atualizados de registros estão no resumo rápido e nas informações de comercialização. Fonte: [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv).

<!-- review:end br-lic-20261106-docusate-2 -->

<!-- review:begin log -->

## Registro de verificação

Abaixo está o registro de verificação desta página: afirmações conferidas com os dados oficiais de registro (dados abertos de medicamentos da ANVISA). As correções se limitam a fatos básicos; as previsões do modelo, os níveis de evidência e as conclusões não foram reescritos. A frase que dizia não haver dados sobre o mecanismo de ação foi substituída por um trecho da bula oficial ou da base de dados citada (com tradução não oficial).

| Data da verificação | Item | Ação | Fonte |
|------|------|------|------|
| 2026-11-06 | Removido: “e o único registro no Brasil está cancelado” | Corrigido (revisado em 2026-11-24; versão anterior guardada no registro) | [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-11-06 | Removido: “dado que não há registro vigente no Brasil” | Corrigido (revisado em 2026-11-24; versão anterior guardada no registro) | [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-11-12 | Tabela: registro 178170103 (HUMECTOL D) está ativo, não cancelado | Substituído pela tabela de registros gerada por programa (antes: Corrigido) | [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-11-19 | Frase “não há dados sobre o mecanismo de ação” substituída por trecho da base de dados ChEMBL | Frase sobre a falta de dados do mecanismo de ação substituída por um trecho com fonte (revisado em 2026-11-20; versão anterior guardada no registro) | [ChEMBL CHEMBL1477036 (docusate): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1477036) |
| 2026-12-25 | Resumo dos fatos dos registros da ANVISA no Brasil (contagem sobre 1 registros vigentes) | Seção com fontes acrescentada | [ANVISA — dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |

<!-- review:end log -->

## Aviso de isenção de responsabilidade

Este conteúdo é apenas para fins de pesquisa e não constitui aconselhamento médico.
É necessária validação clínica antes de qualquer aplicação clínica.

---


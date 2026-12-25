---
layout: default
title: Fluorometholone
parent: Apenas Predição do Modelo (L5)
nav_order: 323
evidence_level: L5
indication_count: 9
last_modified_at: 2026-11-24
description: "Fluorometholone: nova indicação prevista, Vasculite pós-infecciosa (postinfectious vasculitis) (nível de evidência L5). Indicação original: Glicocorticoides tópico oftalmológico simples"
monitor_inn: "fluorometholone"
predicted_indications: ["postinfectious vasculitis", "post-bacterial disorder", "otitis externa", "infective urethral stricture", "post-infectious syndrome", "punctate epithelial keratoconjunctivitis", "infection-related hemolytic uremic syndrome", "Chagas cardiomyopathy", "glaucomatocyclitic crisis"]
---

# Fluorometholone
{: .fs-9 }

Nível de evidência: **L5** | Indicações previstas: **9** 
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

## Fluorometolona: De glicocorticoide oftálmico tópico para vasculite pós-infecciosa
{: .text-alpha }

## Resumo em Uma Frase

A fluorometolona é um glicocorticoide tópico oftálmico simples, originalmente usado para tratar inflamações oculares.
O modelo TxGNN prevê que pode ser eficaz para **vasculite pós-infecciosa (postinfectious vasculitis)**,
mas atualmente há **0 ensaios clínicos** e **0 publicações** apoiando esta direção específica. Trata-se apenas de uma previsão do modelo.

---

## Visão Geral Rápida

| Item | Conteúdo |
|------|------|
| Indicação Original | Glicocorticoides tópico oftalmológico simples |
| Nova Indicação Prevista | Vasculite pós-infecciosa (postinfectious vasculitis) |
| Pontuação de Previsão TxGNN | 0,9991 |
| Nível de Evidência | L5 |
| Situação no Mercado Brasileiro | Comercializado (registros ativos: 1 de 7) |
| Número de Registros | 7 (ativos: 1) |
| Decisão Recomendada | Hold |

---

## Por que Esta Previsão é Razoável?

Segundo a seção “Clinical Pharmacology” da bula aprovada pela FDA dos EUA (Prescribing Information) para Fluorometholone (tradução não oficial): “Os corticosteroides inibem a resposta inflamatória a diversos agentes desencadeantes e provavelmente retardam ou tornam mais lenta a cicatrização. Eles inibem o edema, a deposição de fibrina, a dilatação capilar, a migração de leucócitos, a proliferação capilar, a proliferação de fibroblastos, a deposição de colágeno e a formação de cicatriz associados à inflamação. […] Em estudos clínicos com indivíduos comprovadamente responsivos a esteroides, a fluorometolona demonstrou um tempo médio significativamente maior para produzir elevação da pressão intraocular do que o fosfato de dexametasona; entretanto, em uma pequena porcentagem de indivíduos, ocorreu elevação significativa da pressão intraocular em até uma semana.” Texto original em inglês: "Corticosteroids inhibit the inflammatory response to a variety of inciting agents and probably delay or slow healing. They inhibit the edema, fibrin deposition, capillary dilation, leukocyte migration, capillary proliferation, fibroblast proliferation, deposition of collagen, and scar formation associated with inflammation. […] In clinical studies of documented steroid-responders, fluorometholone demonstrated a significantly longer average time to produce a rise in intraocular pressure than dexamethasone phosphate; however, in a small percentage of individuals, a significant rise in intraocular pressure occurred within one week." ([DailyMed: Fluorometholone Ophthalmic Suspension (fluorometholone) prescribing information, Amneal Pharmaceuticals LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=e7988a3b-e432-4d42-a8d2-63ca017e6a01), versão de 2026-08-12; acessado em 2026-11-19). Segundo informações conhecidas, a fluorometolona é um corticosteroide sintético que atua sobre o receptor de glicocorticoides (NR3C1), com atividade anti-inflamatória e imunossupressora. Seu uso clínico estabelecido é o tratamento de conjuntivite inflamatória.

Corticosteroides são plausíveis em vasculites imunomediadas em geral. Porém, a fluorometolona é de uso tópico oftálmico, com exposição sistêmica mínima, o que torna **fraco** o vínculo com uma vasculite sistêmica. A pontuação alta do modelo (0,9991) não é acompanhada de nenhum ensaio ou publicação.

### Outras previsões do modelo

Outras indicações previstas também têm pontuação semelhante (de 0,9982 a 0,9990). Duas merecem destaque pela plausibilidade anatômica e farmacológica:

| Indicação prevista | Pontuação TxGNN | Nível | Comentário |
|------|------|------|------|
| Ceratoconjuntivite epitelial punctata | 0,9989 | L4 | Maior afinidade com o uso aprovado (inflamação da superfície ocular). Duas publicações indiretas, nenhuma avaliando a fluorometolona. Cautela em infecções, pois corticosteroides podem agravá-las. |
| Glaucomatociclite (crise glaucomatociclítica) | 0,9982 | L5 | Uveíte anterior recorrente; a fluorometolona tem menor tendência a elevar a pressão intraocular, vantagem teórica. Sem evidências diretas. |
| Iridociclite induzida pelo cristalino | 0,9982 | L5 | Uveíte anterior; a fluorometolona é um agente mais fraco para inflamação intraocular, e o manejo definitivo costuma ser cirúrgico. |

As demais previsões (pós-bacteriano, otite externa, estenose uretral infecciosa, síndrome pós-infecciosa, síndrome hemolítico-urêmica associada a infecção e cardiomiopatia chagásica) carecem de evidências e de vínculo mecanístico convincente. Na cardiomiopatia chagásica, a imunossupressão pode inclusive ser prejudicial.

<!-- review:begin br-lic-20261106-fluorometholone-1 -->

> **Correção de verificação (2026-11-06)**: Texto original: “Não há registro válido atualmente, o que limita a viabilidade prática.” Removido: a afirmação de que os registros estariam cancelados, vencidos ou inválidos não correspondia aos dados de registro (dados abertos de medicamentos da ANVISA, em 2026-11-06). Os números atualizados de registros estão no resumo rápido e nas informações de comercialização. Fonte: [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv).

<!-- review:end br-lic-20261106-fluorometholone-1 -->

---

## Informações de Comercialização no Brasil

<!-- licenses:begin -->

| Registro | Produto | Empresa detentora | Situação |
|------|------|------|------|
| 102980483 | FLUTINOL | CRISTÁLIA PRODUTOS QUÍMICOS FARMACÊUTICOS LTDA. | Ativo |
| 100230269 | FLORATE | ALCON LABORATÓRIOS DO BRASIL LTDA. | Cancelado |
| 100681096 | FLORATE | NOVARTIS BIOCIENCIAS S.A | Cancelado |
| 101470013 | FLUMEX | ALLERGAN PRODUTOS FARMACÊUTICOS LTDA | Cancelado |
| 101470167 | FLUMEX-N | ALLERGAN PRODUTOS FARMACÊUTICOS LTDA | Cancelado |
| 115600136 | OFTRATE | CIFARMA CIENTÍFICA FARMACÊUTICA LTDA | Cancelado |
| 117250028 | FLUTINOL | LATINOFARMA INDUSTRIAS FARMACEUTICAS LTDA | Cancelado |

<!-- licenses:end -->

---

<!-- review:begin br-lf-20261225-fluorometholone-1 -->

## Resumo dos fatos dos registros no Brasil

Esta tabela é gerada pelo programa a partir dos dados abertos de medicamentos da ANVISA usados neste relatório. Os dados de Fluorometholone têm 7 registros: 1 vigentes e 6 cancelados. Os números da tabela contam apenas os registros vigentes, e o texto da coluna de itens é transcrito da ANVISA, sem tradução.

| Categoria | Item (como consta na ANVISA) | Registros vigentes |
|------|------|------|
| Classe terapêutica | GLICOCORTICOIDES TOPICO OFTALMOLOGICO SIMPLES | 1 |
| Categoria regulatória | Similar | 1 |
| Composição | Monofármaco | 1 |
| Empresa detentora | 44734671000151 - CRISTÁLIA PRODUTOS QUÍMICOS FARMACÊUTICOS LTDA. | 1 |

Fonte: dados abertos de medicamentos da ANVISA, conforme os dados usados neste relatório; contagem sobre os 1 registros vigentes. O programa recalcula esta tabela sempre que os dados de registro mudam. Consultado em 2026-12-25.

<!-- review:end br-lf-20261225-fluorometholone-1 -->

## Considerações de Segurança

- **Contraindicações segundo o grafo de conhecimento (não extraídas de bula)**: ceratite por herpes simplex, glaucoma de ângulo aberto, hipertensão ocular, infecções oculares (incluindo fúngicas, virais, tuberculose ocular e conjuntivite infecciosa), diabetes mellitus e cetoacidose diabética, porfiria, deficiência de G6PD, doença de depósito de glicogênio, cistinúria, galactosemia e pigmentação corneana.
- **Interações medicamentosas**: foram identificadas 11 interações medicamentosas sem classificação de gravidade, com doxiciclina, salbutamol, ciclosporina, paracetamol, digoxina, brimonidina, cefalexina, ácido alendrônico, aciclovir, diazepam e fenofibrato. Além disso, o fármaco atua sobre o receptor de glicocorticoides (NR3C1).

Consulte a bula para advertências e contraindicações formais.

---

## Conclusão e Próximos Passos

**Decisão: Hold**

**Justificativa:**
Para a indicação principal (vasculite pós-infecciosa), há apenas previsão do modelo (L5), sem ensaios nem literatura, com vínculo mecanístico fraco devido à exposição sistêmica mínima da forma oftálmica.

<!-- review:begin br-lic-20261106-fluorometholone-2 -->

> **Correção de verificação (2026-11-06)**: Texto original: “Para a indicação principal (vasculite pós-infecciosa), há apenas previsão do modelo (L5), sem ensaios nem literatura, com vínculo mecanístico fraco devido à exposição sistêmica mínima da forma oftálmica. Além disso, o único registro no Brasil está cancelado.” Removido: a afirmação de que os registros estariam cancelados, vencidos ou inválidos não correspondia aos dados de registro (dados abertos de medicamentos da ANVISA, em 2026-11-06). Os números atualizados de registros estão no resumo rápido e nas informações de comercialização. Fonte: [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv).

<!-- review:end br-lic-20261106-fluorometholone-2 -->

**Para prosseguir, é necessário:**
- Obter e analisar a bula na ANVISA (advertências e contraindicações) para a triagem de segurança.
- Complementar os dados de mecanismo de ação (por exemplo, via DrugBank).
- Se houver interesse em direção mais plausível, priorizar indicações oculares (ceratoconjuntivite epitelial punctata, uveítes anteriores) e buscar estudos que avaliem diretamente a fluorometolona.
- Avaliar compatibilidade de via de administração e viabilidade comercial, dado o status cancelado.

<!-- review:begin log -->

## Registro de verificação

Abaixo está o registro de verificação desta página: afirmações conferidas com os dados oficiais de registro (dados abertos de medicamentos da ANVISA). As correções se limitam a fatos básicos; as previsões do modelo, os níveis de evidência e as conclusões não foram reescritos. A frase que dizia não haver dados sobre o mecanismo de ação foi substituída por um trecho da bula oficial ou da base de dados citada (com tradução não oficial).

| Data da verificação | Item | Ação | Fonte |
|------|------|------|------|
| 2026-11-06 | Removido: “Não há registro válido atualmente, o que limita a viabilidade prática” | Corrigido (revisado em 2026-11-24; versão anterior guardada no registro) | [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-11-06 | Removido: “Além disso, o único registro no Brasil está cancelado” | Corrigido (revisado em 2026-11-24; versão anterior guardada no registro) | [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-11-19 | Frase “não há dados sobre o mecanismo de ação” substituída por trecho da bula dos EUA | Frase sobre a falta de dados do mecanismo de ação substituída por um trecho com fonte | [DailyMed: Fluorometholone Ophthalmic Suspension (fluorometholone) prescribing information, Amneal Pharmaceuticals LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=e7988a3b-e432-4d42-a8d2-63ca017e6a01) |
| 2026-12-25 | Resumo dos fatos dos registros da ANVISA no Brasil (contagem sobre 1 registros vigentes) | Seção com fontes acrescentada | [ANVISA — dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |

<!-- review:end log -->

## Aviso de isenção de responsabilidade

Este conteúdo é apenas para fins de pesquisa e não constitui aconselhamento médico.
É necessária validação clínica antes de qualquer aplicação clínica.

---


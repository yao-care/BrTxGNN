---
layout: default
title: Vecurônio Bromide
parent: Apenas Predição do Modelo (L5)
nav_order: 980
evidence_level: L5
indication_count: 2
drugbank_id: DB01339
monitor_inn: "Vecuronium"
predicted_indications: ["insomnia (disease)", "irritable bowel syndrome"]
last_modified_at: 2026-12-23
description: "Vecurônio Bromide: nova indicação prevista, insônia (insomnia (disease)) (nível de evidência L5). Indicação original: BLOQUEADOR NEUROMUSCULAR"
---

# Vecurônio Bromide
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

## Vecurônio Bromide: insônia (insomnia (disease))
{: .text-alpha }

## Resumo em Uma Frase

O vecurônio brometo é um bloqueador neuromuscular usado em ambiente monitorado. O modelo TxGNN prevê que poderia ser eficaz para **insônia (insomnia)**, mas a previsão não conta com estudos que avaliem essa doença: há apenas **1 ensaio clínico** de relevância baixa (estudo farmacocinético pediátrico geral) e **nenhuma publicação** na direção indicada.

## Visão Geral Rápida

| Item | Conteúdo |
|------|------|
| Indicação Original | BLOQUEADOR NEUROMUSCULAR |
| Nova Indicação Prevista | insônia (insomnia (disease)) |
| Pontuação de Previsão TxGNN | 0.9934 |
| Nível de Evidência | L5 |
| Situação no Mercado Brasileiro | Comercializado (registros ativos: 1 de 1) |
| Número de Registros | 1 (ativos: 1) |
| Decisão Recomendada | Hold |

## Por que Esta Previsão é Razoável?

Segundo a seção “Clinical Pharmacology” da bula aprovada pela FDA dos EUA (Prescribing Information) para Vecurônio Bromide (tradução não oficial): “O vecurônio é um agente bloqueador neuromuscular não despolarizante que possui todas as ações farmacológicas características dessa classe de medicamentos (curariforme). Ele atua competindo pelos receptores colinérgicos na placa motora terminal.” Texto original em inglês: "Vecuronium is a nondepolarizing neuromuscular blocking agent possessing all of the characteristic pharmacological actions of this class of drugs (curariform). It acts by competing for cholinergic receptors at the motor end-plate." ([DailyMed: vecuronium bromide prescribing information, Phlow Corp.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b012b1b1-9e59-4525-8f4d-dae98344d15f), versão de 2026-10-23; acessado em 2026-12-21). Segundo informações conhecidas, o vecurônio é um bloqueador neuromuscular não despolarizante: antagoniza competitivamente os receptores nicotínicos de acetilcolina na junção neuromuscular.

Esse mecanismo não tem relação plausível com a fisiopatologia da insônia (vias GABAérgicas, orexinérgicas ou circadianas). O fármaco não possui atividade sedativa, hipnótica ou moduladora do sistema nervoso central e não atravessa de forma relevante a barreira hematoencefálica. A pontuação alta do modelo (0,9934) é apenas uma previsão computacional, sem respaldo farmacológico identificado.

Há ainda uma preocupação de segurança: paralisia sem sedação ou anestesia causa consciência e sofrimento intenso ao paciente, o que torna o uso em um quadro de distúrbio do sono inadequado.

## Evidências de Ensaios Clínicos

| Número do Ensaio | Fase | Status | Participantes | Principais Achados |
|---------|------|------|------|---------|
| [NCT01431326](https://clinicaltrials.gov/study/NCT01431326) | N/A | Concluído | 3520 | Estudo geral de farmacocinética de fármacos pouco estudados em crianças, dados coletados durante o cuidado padrão. Não testa o vecurônio para insônia nem traz evidência de eficácia (relevância baixa). |

## Informações de Comercialização no Brasil

<!-- licenses:begin -->

| Registro | Produto | Situação |
|------|------|------|
| 102980305 | VECURON | Ativo |

<!-- licenses:end -->

<!-- review:begin br-lf-20261225-vecurônio_bromide-1 -->

## Resumo dos fatos dos registros no Brasil

Esta tabela é gerada pelo programa a partir dos dados abertos de medicamentos da ANVISA usados neste relatório. Os dados de Vecurônio Bromide têm 1 registros: 1 vigentes e 0 cancelados. Os números da tabela contam apenas os registros vigentes, e o texto da coluna de itens é transcrito da ANVISA, sem tradução.

| Categoria | Item (como consta na ANVISA) | Registros vigentes |
|------|------|------|
| Classe terapêutica | BLOQUEADOR NEUROMUSCULAR | 1 |

Fonte: dados abertos de medicamentos da ANVISA, conforme os dados usados neste relatório; contagem sobre os 1 registros vigentes. O programa recalcula esta tabela sempre que os dados de registro mudam. Consultado em 2026-12-25.

<!-- review:end br-lf-20261225-vecurônio_bromide-1 -->

## Considerações de Segurança

Consulte a bula para informações de segurança. Não foram compiladas advertências, contraindicações nem interações medicamentosas para este fármaco nos dados deste relatório.

## Conclusão e Próximos Passos

**Decisão: Hold**

**Justificativa:**
- Não há estudo que avalie o vecurônio na insônia, o mecanismo é incompatível com a doença e o uso envolveria risco grave (paralisia com consciência). A previsão permanece apenas no nível de modelo (L5).

**Para prosseguir, é necessário:**
- Dados de mecanismo de ação e bula completa (advertências e contraindicações) para avaliação de segurança
- Justificativa farmacológica plausível que ligue o bloqueio neuromuscular à insônia
- Qualquer estudo pré-clínico ou clínico que avalie diretamente a insônia antes de reconsiderar a decisão

<!-- review:begin log -->

## Registro de verificação

Abaixo está o registro de verificação desta página: afirmações conferidas com os dados oficiais de registro (dados abertos de medicamentos da ANVISA). As correções se limitam a fatos básicos; as previsões do modelo, os níveis de evidência e as conclusões não foram reescritos. A frase que dizia não haver dados sobre o mecanismo de ação foi substituída por um trecho da bula oficial ou da base de dados citada (com tradução não oficial).

| Data da verificação | Item | Ação | Fonte |
|------|------|------|------|
| 2026-12-21 | Frase “não há dados sobre o mecanismo de ação” substituída por trecho da bula dos EUA | Frase sobre a falta de dados do mecanismo de ação substituída por um trecho com fonte | [DailyMed: vecuronium bromide prescribing information, Phlow Corp.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b012b1b1-9e59-4525-8f4d-dae98344d15f) |
| 2026-12-25 | Resumo dos fatos dos registros da ANVISA no Brasil (contagem sobre 1 registros vigentes) | Seção com fontes acrescentada | [ANVISA — dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |

<!-- review:end log -->

## Aviso de isenção de responsabilidade

Este conteúdo é apenas para fins de pesquisa e não constitui aconselhamento médico.
É necessária validação clínica antes de qualquer aplicação clínica.

---


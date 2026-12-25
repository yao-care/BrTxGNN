---
layout: default
title: Caplacizumab
parent: Apenas Predição do Modelo (L5)
nav_order: 187
evidence_level: L5
indication_count: 9
last_modified_at: 2026-11-24
description: "Caplacizumab: nova indicação prevista, Transtorno primário de liberação plaquetária (primary release disorde… (nível de evidência L5). Indicação original: Antitrombótico"
monitor_inn: "caplacizumab"
predicted_indications: ["primary release disorder of platelets", "pseudo-von Willebrand disease", "Glanzmann thrombasthenia", "Scott syndrome", "bleeding diathesis due to a collagen receptor defect", "hemorrhagic disorder due to a constitutional thrombocytopenia", "fetal and neonatal alloimmune thrombocytopenia", "hemophilia", "platelet-type bleeding disorder"]
---

# Caplacizumab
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

## Caplacizumabe: De antitrombótico a transtorno primário de liberação plaquetária
{: .text-alpha }

## Resumo em Uma Frase

Caplacizumabe é um nanocorpo anti-fator de von Willebrand (vWF), registrado no Brasil com a indicação genérica de antitrombótico.
O modelo TxGNN prevê que pode ser eficaz para **transtorno primário de liberação plaquetária (primary release disorder of platelets)**, mas há **0 ensaios clínicos** e **0 publicações** apoiando esta direção. A previsão é puramente computacional e, mecanisticamente, o fármaco tenderia a piorar esse quadro hemorrágico.

## Visão Geral Rápida

| Item | Conteúdo |
|------|------|
| Indicação Original | Antitrombótico |
| Nova Indicação Prevista | Transtorno primário de liberação plaquetária (primary release disorder of platelets) |
| Pontuação de Previsão TxGNN | 1,0000 |
| Nível de Evidência | L5 |
| Situação no Mercado Brasileiro | Comercializado (registros ativos: 1 de 1) |
| Número de Registros | 1 (ativos: 1) |
| Decisão Recomendada | Hold |

## Por que Esta Previsão é Razoável?

Segundo a seção “Mechanism of Action” da bula aprovada pela FDA dos EUA (Prescribing Information) para Caplacizumab (tradução não oficial): “O caplacizumabe-yhdp tem como alvo o domínio A1 do vWF e inibe a interação entre o vWF e as plaquetas, reduzindo assim tanto a adesão plaquetária mediada pelo vWF quanto o consumo de plaquetas.” Texto original em inglês: "Caplacizumab-yhdp targets the A1-domain of vWF, and inhibits the interaction between vWF and platelets, thereby reducing both vWF-mediated platelet adhesion and platelet consumption." ([DailyMed: Cablivi (caplacizumab) prescribing information, Genzyme Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=2348f06e-8004-4040-832e-e9e86a39f905), versão de 2026-04-24; acessado em 2026-11-19). Segundo o conhecimento disponível, caplacizumabe é um nanocorpo dirigido ao domínio A1 do vWF. Ele bloqueia a ligação do vWF à glicoproteína Ib (GPIb) plaquetária e, assim, impede a adesão das plaquetas e a formação de microtrombos. Esse é o motivo de sua classificação como antitrombótico.

A relação com a nova indicação é fraca. Nos transtornos primários de liberação plaquetária, o problema é a secreção deficiente dos grânulos das plaquetas, um processo que não depende da interação vWF-GPIb. Bloquear a adesão plaquetária num distúrbio hemorrágico deveria, em princípio, agravar o quadro e não tratá-lo.

A pontuação muito alta do TxGNN reflete, provavelmente, associações genéricas entre doenças plaquetárias e não um vínculo mecanístico real. Sem estudos clínicos ou literatura, a previsão não é acionável neste momento.

## Evidências de Ensaios Clínicos

Atualmente não há ensaios clínicos relacionados registrados.

## Evidências da Literatura

Atualmente não há literatura relacionada.

## Informações de Comercialização no Brasil

<!-- licenses:begin -->

| Registro | Produto | Empresa detentora | Situação |
|------|------|------|------|
| 183260480 | CABLIVI | SANOFI MEDLEY FARMACÊUTICA LTDA. | Ativo |

<!-- licenses:end -->

<!-- review:begin br-lf-20261225-caplacizumab-1 -->

## Resumo dos fatos dos registros no Brasil

Esta tabela é gerada pelo programa a partir dos dados abertos de medicamentos da ANVISA usados neste relatório. Os dados de Caplacizumab têm 1 registros: 1 vigentes e 0 cancelados. Os números da tabela contam apenas os registros vigentes, e o texto da coluna de itens é transcrito da ANVISA, sem tradução.

| Categoria | Item (como consta na ANVISA) | Registros vigentes |
|------|------|------|
| Classe terapêutica | ANTITROMBOTICO | 1 |
| Categoria regulatória | Biológico | 1 |
| Composição | Monofármaco | 1 |
| Empresa detentora | 10588595001092 - SANOFI MEDLEY FARMACÊUTICA LTDA. | 1 |

Fonte: dados abertos de medicamentos da ANVISA, conforme os dados usados neste relatório; contagem sobre os 1 registros vigentes. O programa recalcula esta tabela sempre que os dados de registro mudam. Consultado em 2026-12-25.

<!-- review:end br-lf-20261225-caplacizumab-1 -->

## Considerações de Segurança

- **Interações Medicamentosas**: foram identificadas 139 interações. As de gravidade **maior** incluem:
  - ácido acetilsalicílico
  - abciximabe
  - alteplase
  - fondaparinux
  - anagrelida
  - acalabrutinibe
  - deferasirox
  - trastuzumabe entansina
  - ibritumomabe tiuxetano
  - tositumomabe

  Em geral, o risco principal é o aumento do sangramento. Também há interações de gravidade moderada, por exemplo com ibuprofeno, cetorolaco, celecoxibe, fluvoxamina, fenfluramina, dexfenfluramina e sibutramina.
- Como se trata de um fármaco que reduz a adesão plaquetária, o risco hemorrágico é a principal preocupação em pacientes que já têm distúrbio de sangramento.

Para advertências e contraindicações, consulte a bula.

## Conclusão e Próximos Passos

**Decisão: Hold**

**Justificativa:**
- Não há ensaios clínicos nem publicações para esta indicação (nível L5).
- O mecanismo de ação (inibição da adesão plaquetária mediada por vWF) sugere possível piora de um distúrbio hemorrágico, o que contraria a previsão do modelo.

<!-- review:begin br-lic-20261106-caplacizumab-2 -->

> **Correção de verificação (2026-11-06)**: Texto original: “O mecanismo de ação (inibição da adesão plaquetária mediada por vWF) sugere possível piora de um distúrbio hemorrágico, o que contraria a previsão do modelo. / O único registro brasileiro está cancelado.” Removido: a afirmação de que os registros estariam cancelados, vencidos ou inválidos não correspondia aos dados de registro (dados abertos de medicamentos da ANVISA, em 2026-11-06). Os números atualizados de registros estão no resumo rápido e nas informações de comercialização. Fonte: [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv).

<!-- review:end br-lic-20261106-caplacizumab-2 -->

**Para prosseguir, é necessário:**
- Dados detalhados do mecanismo de ação e uma justificativa biológica que explique como bloquear vWF-GPIb poderia beneficiar um defeito de secreção plaquetária.
- Estudos pré-clínicos que mostrem benefício e não piora do fenótipo hemorrágico.
- Avaliação de segurança, com análise específica do risco de sangramento, e consulta à bula para advertências e contraindicações.
- Esclarecimento do status regulatório no Brasil.

<!-- review:begin br-lic-20261031-caplacizumab-1 -->

> **Correção de verificação (2026-10-31)**: Texto original: “Esclarecimento do status regulatório no Brasil (registro cancelado).” Removido: a afirmação de que os registros estariam cancelados, vencidos ou inválidos não correspondia aos dados de registro (dados abertos de medicamentos da ANVISA, em 2026-10-31). Os números atualizados de registros estão no resumo rápido e nas informações de comercialização. Fonte: [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv).

<!-- review:end br-lic-20261031-caplacizumab-1 -->

**Observação:** na mesma lista de previsões, a **púrpura trombocitopênica trombótica (PTT)** aparece como o 5º alvo, com 8 ensaios clínicos (incluindo os Phase 3 HERCULES e Post-HERCULES) e 20 publicações, nível de evidência L1 e recomendação *Proceed with Guardrails*. Trata-se, porém, da indicação já aprovada do fármaco e não de um reposicionamento propriamente dito. Se o objetivo é avaliar o potencial real de caplacizumabe, vale analisar o relatório dessa indicação, com atenção ao risco hemorrágico, ao uso concomitante de troca plasmática e imunossupressão e à duração guiada pela atividade de ADAMTS13.

<!-- review:begin log -->

## Registro de verificação

Abaixo está o registro de verificação desta página: afirmações conferidas com os dados oficiais de registro (dados abertos de medicamentos da ANVISA). As correções se limitam a fatos básicos; as previsões do modelo, os níveis de evidência e as conclusões não foram reescritos. A frase que dizia não haver dados sobre o mecanismo de ação foi substituída por um trecho da bula oficial ou da base de dados citada (com tradução não oficial).

| Data da verificação | Item | Ação | Fonte |
|------|------|------|------|
| 2026-10-31 | Removido: “(registro cancelado)” | Corrigido (revisado em 2026-11-24; versão anterior guardada no registro) | [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-11-06 | Removido: “O único registro brasileiro está cancelado” | Corrigido (revisado em 2026-11-24; versão anterior guardada no registro) | [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-11-19 | Frase “não há dados sobre o mecanismo de ação” substituída por trecho da bula dos EUA | Frase sobre a falta de dados do mecanismo de ação substituída por um trecho com fonte | [DailyMed: Cablivi (caplacizumab) prescribing information, Genzyme Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=2348f06e-8004-4040-832e-e9e86a39f905) |
| 2026-12-25 | Resumo dos fatos dos registros da ANVISA no Brasil (contagem sobre 1 registros vigentes) | Seção com fontes acrescentada | [ANVISA — dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |

<!-- review:end log -->

## Aviso de isenção de responsabilidade

Este conteúdo é apenas para fins de pesquisa e não constitui aconselhamento médico.
É necessária validação clínica antes de qualquer aplicação clínica.

---


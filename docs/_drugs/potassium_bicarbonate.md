---
layout: default
title: Potassium Bicarbonate
parent: Apenas Predição do Modelo (L5)
nav_order: 538
evidence_level: L5
indication_count: 1
last_modified_at: 2026-11-24
description: "Potassium Bicarbonate: nova indicação prevista, Gastroduodenite (Gastroduodenitis) (nível de evidência L5). Indicação original: Antiácido"
monitor_inn: "POTASSIUM BICARBONATE"
predicted_indications: ["gastroduodenitis"]
---

# Potassium Bicarbonate
{: .fs-9 }

Nível de evidência: **L5** | Indicações previstas: **1** 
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

## Bicarbonato de Potássio: De antiácido para gastroduodenite
{: .text-alpha }

## Resumo em Uma Frase

O bicarbonato de potássio foi originalmente registrado no Brasil como antiácido.
O modelo TxGNN prevê que pode ser eficaz para **Gastroduodenite (Gastroduodenitis)**,
mas atualmente há **0 ensaios clínicos** e **0 publicações** apoiando esta direção; trata-se apenas de uma previsão computacional.

## Visão Geral Rápida

| Item | Conteúdo |
|------|------|
| Indicação Original | Antiácido |
| Nova Indicação Prevista | Gastroduodenite (Gastroduodenitis) |
| Pontuação de Previsão TxGNN | 0,9972 |
| Nível de Evidência | L5 |
| Situação no Mercado Brasileiro | Comercializado (registros ativos: 1 de 1) |
| Número de Registros | 1 (ativos: 1) |
| Decisão Recomendada | Hold |

## Por que Esta Previsão é Razoável?

Segundo a seção “Mechanism of Action” da bula aprovada pela FDA dos EUA (Prescribing Information) para Potassium Bicarbonate (tradução não oficial): “A terapia intravenosa com bicarbonato de sódio aumenta o bicarbonato plasmático, tampona o excesso de concentração de íons hidrogênio, eleva o pH sanguíneo.” Texto original em inglês: "Intravenous sodium bicarbonate therapy increases plasma bicarbonate, buffers excess hydrogen ion concentration, raises blood pH." ([DailyMed: sodium bicarbonate prescribing information, Baxter Healthcare Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b50c858a-00c8-4cb2-ad73-8797f19e656d), versão de 2026-08-14; acessado em 2026-11-19). Segundo informações conhecidas, o bicarbonato de potássio é um agente alcalinizante que neutraliza o ácido gástrico, o que fundamenta sua indicação original como antiácido.

Essa ação oferece uma justificativa sintomática plausível para a gastroduodenite, na qual a irritação da mucosa relacionada ao ácido contribui para os sintomas. A indicação prevista, portanto, se sobrepõe de perto à indicação original, e a previsão pode ser vista mais como uma extensão do uso existente do que como um reposicionamento genuíno.

Há ressalvas importantes: a pontuação elevada do TxGNN (0,9972) é apenas uma previsão computacional. A atividade antiácida, no máximo, alivia sintomas e não trata causas subjacentes, como infecção por *H. pylori*, lesão por anti-inflamatórios não esteroidais (AINEs) ou outras etiologias.

## Informações de Comercialização no Brasil

<!-- licenses:begin -->

| Registro | Produto | Situação |
|------|------|------|
| 173900005 | LUFTAGASTRO | Ativo |

<!-- licenses:end -->

<!-- review:begin br-lf-20261225-potassium_bicarbonate-1 -->

## Resumo dos fatos dos registros no Brasil

Esta tabela é gerada pelo programa a partir dos dados abertos de medicamentos da ANVISA usados neste relatório. Os dados de Potassium Bicarbonate têm 1 registros: 1 vigentes e 0 cancelados. Os números da tabela contam apenas os registros vigentes, e o texto da coluna de itens é transcrito da ANVISA, sem tradução.

| Categoria | Item (como consta na ANVISA) | Registros vigentes |
|------|------|------|
| Classe terapêutica | ANTIACIDO | 1 |

Fonte: dados abertos de medicamentos da ANVISA, conforme os dados usados neste relatório; contagem sobre os 1 registros vigentes. O programa recalcula esta tabela sempre que os dados de registro mudam. Consultado em 2026-12-25.

<!-- review:end br-lf-20261225-potassium_bicarbonate-1 -->

## Considerações de Segurança

- **Contraindicações segundo o grafo de conhecimento (não extraídas da bula)**: insuficiência cardíaca congestiva, anúria, bloqueio atrioventricular, paralisia periódica hipercalêmica, paralisia periódica, hipoaldosteronismo e miotonia congênita. Essas associações vêm das relações do grafo de conhecimento PrimeKG e devem ser confirmadas na bula. O componente potássio explica a preocupação com hipercalemia nesses quadros.
- **Interações medicamentosas**: foram identificadas 59 interações no total. As principais, de gravidade **Maior**, incluem:
  - Inibidores da ECA: fosinopril, benazepril, captopril, enalapril
  - Bloqueadores do receptor de angiotensina: olmesartana, valsartana, azilsartana medoxomila, eprosartana
  - Diuréticos poupadores de potássio e antagonistas da aldosterona: amilorida, espironolactona, eplerenona

  Interações de gravidade **Moderada** incluem AINEs (cetorolaco, ibuprofeno, diclofenaco, oxaprozina, bromfenaco, diflunisal, etodolaco), além de alisquireno e drospirenona. De modo geral, a combinação com fármacos que elevam o potássio sérico exige cautela pelo risco de hipercalemia.

## Conclusão e Próximos Passos

**Decisão: Hold**

**Justificativa:**
Não há ensaios clínicos nem literatura que sustentem a previsão (nível L5). A indicação prevista praticamente coincide com a original. Além disso, há alertas de segurança relevantes relacionados ao potássio.

<!-- review:begin br-lic-20261106-potassium_bicarbonate-1 -->

> **Correção de verificação (2026-11-06)**: Texto original: “A indicação prevista praticamente coincide com a original, e o único registro brasileiro está cancelado.” Removido: a afirmação de que os registros estariam cancelados, vencidos ou inválidos não correspondia aos dados de registro (dados abertos de medicamentos da ANVISA, em 2026-11-06). Os números atualizados de registros estão no resumo rápido e nas informações de comercialização. Fonte: [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv).

<!-- review:end br-lic-20261106-potassium_bicarbonate-1 -->

**Para prosseguir, é necessário:**
- Obter e analisar a bula na ANVISA (advertências e contraindicações), etapa que bloqueia a triagem de segurança
- Obter os dados de mecanismo de ação no DrugBank
- Fazer busca sistemática de ensaios clínicos e literatura sobre gastroduodenite
- Avaliar se há real valor de reposicionamento, dado que a indicação se sobrepõe à antiácida original
- Esclarecer a situação do registro e a viabilidade regulatória de comercialização (situação e números atualizados no resumo rápido e na tabela de registros)
- Definir forma farmacêutica e via de administração compatíveis com a nova indicação

<!-- review:begin br-lic-20261201s-potassium_bicarbonate-1 -->

> **Correção de verificação (2026-12-01)**: Texto original: “Esclarecer o motivo do cancelamento do registro e a viabilidade regulatória de nova comercialização” Removidos números ou situação fixos dos registros (revisão de 2026-12-01): mudam com os dados semanais da ANVISA; os números e a situação atualizados estão no resumo rápido e na tabela de registros da seção de comercialização. Fonte: [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv).

<!-- review:end br-lic-20261201s-potassium_bicarbonate-1 -->

<!-- review:begin log -->

## Registro de verificação

Abaixo está o registro de verificação desta página: afirmações conferidas com os dados oficiais de registro (dados abertos de medicamentos da ANVISA). As correções se limitam a fatos básicos; as previsões do modelo, os níveis de evidência e as conclusões não foram reescritos. A frase que dizia não haver dados sobre o mecanismo de ação foi substituída por um trecho da bula oficial ou da base de dados citada (com tradução não oficial).

| Data da verificação | Item | Ação | Fonte |
|------|------|------|------|
| 2026-11-06 | Removido: “e o único registro brasileiro está cancelado” | Corrigido (revisado em 2026-11-24; versão anterior guardada no registro) | [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-11-12 | Tabela: registro 173900005 (LUFTAGASTRO) está ativo, não cancelado | Substituído pela tabela de registros gerada por programa (antes: Corrigido) | [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-11-19 | Frase “não há dados sobre o mecanismo de ação” substituída por trecho da bula dos EUA | Frase sobre a falta de dados do mecanismo de ação substituída por um trecho com fonte | [DailyMed: sodium bicarbonate prescribing information, Baxter Healthcare Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b50c858a-00c8-4cb2-ad73-8797f19e656d) |
| 2026-12-01 | „Esclarecer o motivo do cancelamento do registro e a viabilidade regulatória de nova comerc“ → „Esclarecer a situação do registro e a viabilidade regulatória de comercialização (situação“ | Corrigido | [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-12-25 | Resumo dos fatos dos registros da ANVISA no Brasil (contagem sobre 1 registros vigentes) | Seção com fontes acrescentada | [ANVISA — dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |

<!-- review:end log -->

## Aviso de isenção de responsabilidade

Este conteúdo é apenas para fins de pesquisa e não constitui aconselhamento médico.
É necessária validação clínica antes de qualquer aplicação clínica.

---


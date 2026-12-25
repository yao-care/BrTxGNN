---
layout: default
title: Brolucizumab
parent: Apenas Predição do Modelo (L5)
nav_order: 155
evidence_level: L5
indication_count: 4
last_modified_at: 2026-11-24
description: "Brolucizumab: nova indicação prevista, Transtorno mitocondrial da fosforilação oxidativa por anomalias do DNA nuclear (nível de evidência L5). Indicação original: Outros medicamentos com ação no aparelho vis…"
monitor_inn: "brolucizumab"
predicted_indications: ["mitochondrial oxidative phosphorylation disorder due to nuclear DNA anomalies", "esophageal varices with bleeding", "esophageal varices without bleeding", "exocrine pancreatic insufficiency"]
---

# Brolucizumab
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

## Brolucizumabe: De medicamento de ação no aparelho visual para Transtorno mitocondrial da fosforilação oxidativa por anomalias do DNA nuclear
{: .text-alpha }

## Resumo em Uma Frase

Brolucizumabe (VSIQQ) é um fragmento de anticorpo de cadeia única anti-VEGF-A, registrado na ANVISA na categoria "outros medicamentos com ação no aparelho visual".
O modelo TxGNN prevê que pode ser eficaz para **transtorno mitocondrial da fosforilação oxidativa por anomalias do DNA nuclear (mitochondrial oxidative phosphorylation disorder due to nuclear DNA anomalies)**,
mas atualmente há **0 ensaios clínicos** e **0 publicações** apoiando esta direção: trata-se apenas de uma previsão do modelo.

## Visão Geral Rápida

| Item | Conteúdo |
|------|------|
| Indicação Original | Outros medicamentos com ação no aparelho visual |
| Nova Indicação Prevista | Transtorno mitocondrial da fosforilação oxidativa por anomalias do DNA nuclear |
| Pontuação de Previsão TxGNN | 0,9967 |
| Nível de Evidência | L5 |
| Situação no Mercado Brasileiro | Comercializado (registros ativos: 1 de 2) |
| Número de Registros | 2 (ativos: 1) |
| Decisão Recomendada | Hold |

## Por que Esta Previsão é Razoável?

Segundo a seção “Mechanism of Action” da bula aprovada pela FDA dos EUA (Prescribing Information) para Brolucizumab (tradução não oficial): “O brolucizumabe é um inibidor do VEGF humano. O brolucizumabe liga-se às três principais isoformas do VEGF-A (p. ex., VEGF 110, VEGF 121 e VEGF 165 ), impedindo assim a interação com os receptores VEGFR-1 e VEGFR-2. Ao inibir o VEGF-A, o brolucizumabe suprime a proliferação de células endoteliais, a neovascularização e a permeabilidade vascular.” Texto original em inglês: "Brolucizumab is a human VEGF inhibitor. Brolucizumab binds to the three major isoforms of VEGF-A (e.g., VEGF 110, VEGF 121, and VEGF 165 ), thereby preventing interaction with receptors VEGFR-1 and VEGFR-2. By inhibiting VEGF-A, brolucizumab suppresses endothelial cell proliferation, neovascularization, and vascular permeability." ([DailyMed: Beovu (brolucizumab) prescribing information, Novartis Pharmaceuticals Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=5d1dc1fa-a2d3-46ed-9e9a-c1a036590d3d), versão de 2026-10-26; acessado em 2026-11-19). Segundo informações conhecidas, o brolucizumabe é um fragmento de anticorpo de cadeia única (scFv) que inibe o VEGF-A, aprovado para uso intraocular (injeção intravítrea).

**Não foi estabelecida uma ligação mecanística plausível.** Os transtornos mitocondriais da fosforilação oxidativa não são conhecidos por serem dirigidos pelo VEGF-A, e um biológico administrado por via intravítrea dificilmente alcançaria a disfunção mitocondrial sistêmica. A pontuação alta (0,9967) vem do modelo TxGNN (deep learning) e pode refletir semelhanças que o modelo aprendeu entre doenças relacionadas, não evidência biológica. Além disso, os riscos de inflamação intraocular e vasculite retiniana associados ao fármaco acrescentam uma preocupação de segurança.

### Outras indicações previstas (todas com nível L5, sem ensaios nem literatura)

| Posição | Indicação prevista | Pontuação TxGNN | Comentário |
|------|------|------|------|
| 2 | Varizes esofágicas com sangramento | 0,9912 | A angiogênese esplâncnica mediada por VEGF contribui para a hipertensão portal, mas a racionalidade é apenas indireta e especulativa. A inibição sistêmica do VEGF pode agravar sangramentos e prejudicar a cicatrização, o que é preocupante em hemorragia varicosa ativa. |
| 3 | Varizes esofágicas sem sangramento | 0,9912 | Mesma racionalidade especulativa. O tratamento padrão (betabloqueadores não seletivos, ligadura endoscópica) tem base de evidências muito superior. |
| 4 | Insuficiência pancreática exócrina | 0,9907 | Nenhuma ligação mecanística crível: resulta da perda da função acinar e é tratada com reposição enzimática; o VEGF-A não tem papel conhecido na restauração da secreção. |

<!-- review:begin br-lt-20261225-brolucizumab-1 -->

## Ensaios clínicos registrados no Brasil

Esta tabela lista os ensaios clínicos intervencionais registrados no ClinicalTrials.gov que indicam Brolucizumab como intervenção estudada e que têm pelo menos um centro de pesquisa no Brasil. Ela não é a mesma coisa que a seção “Evidências de Ensaios Clínicos” desta página: aquela seção trata dos ensaios das indicações previstas pelo modelo, sem filtro de país, enquanto esta tabela responde se o medicamento tem ensaios registrados no Brasil. Os títulos dos ensaios e os nomes dos centros são transcritos do registro e não foram traduzidos. O registro de um ensaio não é evidência de que o medicamento funcione para aquela indicação e não altera o nível de evidência nem a recomendação desta página.

| Número de registro | Título do ensaio | Fase | Situação | Participantes | Centro de pesquisa no Brasil | Período |
|------|------|------|------|------|------|------|
| [NCT04278417](https://clinicaltrials.gov/study/NCT04278417) | Study of Efficacy and Safety of Brolucizumab Versus Panretinal Photocoagulation Laser in Patients With Proliferative Diabetic Retinopathy | Phase 3 | Completed | 689 | Novartis Investigative Site | 2020-11-19 – 2024-08-19 |

Fonte: ClinicalTrials.gov (filtro AREA[LocationCountry]Brazil AND AREA[StudyType]INTERVENTIONAL); 1 registro encontrado, 1 exibido, em ordem de fase e número de participantes. Consultado em 2026-12-25.

<!-- review:end br-lt-20261225-brolucizumab-1 -->

## Informações de Comercialização no Brasil

<!-- licenses:begin -->

| Registro | Produto | Empresa detentora | Situação |
|------|------|------|------|
| 100681185 | VSIQQ | NOVARTIS BIOCIENCIAS S.A | Ativo |
| 100470634 | VSIQQ | SANDOZ DO BRASIL INDÚSTRIA FARMACÊUTICA LTDA | Cancelado |

<!-- licenses:end -->

<!-- review:begin br-lf-20261225-brolucizumab-1 -->

## Resumo dos fatos dos registros no Brasil

Esta tabela é gerada pelo programa a partir dos dados abertos de medicamentos da ANVISA usados neste relatório. Os dados de Brolucizumab têm 2 registros: 1 vigente(s) e 1 cancelado(s). Os números da tabela contam apenas os registros vigentes, e o texto da coluna de itens é transcrito da ANVISA, sem tradução.

| Categoria | Item (como consta na ANVISA) | Registros vigentes |
|------|------|------|
| Classe terapêutica | OUTROS MEDICAMENTOS COM ACAO NO APARELHO VISUAL | 1 |
| Categoria regulatória | Biológico | 1 |
| Composição | Monofármaco | 1 |
| Empresa detentora | 56994502000130 - NOVARTIS BIOCIENCIAS S.A | 1 |

Fonte: dados abertos de medicamentos da ANVISA, conforme os dados usados neste relatório; contagem sobre 1 registro vigente. O programa recalcula esta tabela sempre que os dados de registro mudam. Consultado em 2026-12-25.

<!-- review:end br-lf-20261225-brolucizumab-1 -->

## Considerações de Segurança

- **Contraindicações segundo o grafo de conhecimento (PrimeKG, não derivadas da bula)**: uveíte, doença da íris, doença do corpo ciliar, panuveíte, doenças infecciosas oculares e conjuntivite.
- **Riscos de classe e do fármaco**: inflamação intraocular e vasculite retiniana (já mencionadas acima). A inibição sistêmica do VEGF pode aumentar o risco hemorrágico e prejudicar a cicatrização, o que é relevante sobretudo nas indicações de varizes esofágicas.

Para as demais informações de segurança, consulte a bula.

## Conclusão e Próximos Passos

**Decisão: Hold**

**Justificativa:**
Todas as indicações previstas têm apenas previsão do modelo (L5), sem ensaios clínicos nem literatura, e sem ligação mecanística plausível.

<!-- review:begin br-lic-20261106-brolucizumab-1 -->

> **Correção de verificação (2026-11-06)**: Texto original: “Todas as indicações previstas têm apenas previsão do modelo (L5), sem ensaios clínicos nem literatura, e sem ligação mecanística plausível. Além disso, o único registro no Brasil está cancelado e a via de administração (intravítrea) é incompatível com doenças sistêmicas.” Removido: a afirmação de que os registros estariam cancelados, vencidos ou inválidos não correspondia aos dados de registro (dados abertos de medicamentos da ANVISA, em 2026-11-06). Os números atualizados de registros estão no resumo rápido e nas informações de comercialização. Fonte: [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv).

<!-- review:end br-lic-20261106-brolucizumab-1 -->

**Para prosseguir, é necessário:**
- Obter e analisar a bula na ANVISA (advertências e contraindicações), etapa que bloqueia a triagem de segurança
- Complementar os dados de mecanismo de ação (por exemplo, via DrugBank)
- Demonstrar uma ligação mecanística plausível e evidências pré-clínicas para a indicação prevista
- Avaliar a compatibilidade de via de administração e a exposição sistêmica necessária, com análise de risco hemorrágico e vascular
- Esclarecer o motivo do cancelamento do registro e a situação comercial atual no Brasil

<!-- review:begin log -->

## Registro de verificação

Abaixo está o registro de verificação desta página: afirmações conferidas com os dados oficiais de registro (dados abertos de medicamentos da ANVISA). As correções se limitam a fatos básicos; as previsões do modelo, os níveis de evidência e as conclusões não foram reescritos. A frase que dizia não haver dados sobre o mecanismo de ação foi substituída por um trecho da bula oficial ou da base de dados citada (com tradução não oficial).

| Data da verificação | Item | Ação | Fonte |
|------|------|------|------|
| 2026-11-06 | Removido: “Além disso, o único registro no Brasil está cancelado e a via de administração (intravítrea) é incompatível com doenças sistêmicas” | Corrigido (revisado em 2026-11-24; versão anterior guardada no registro) | [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-11-19 | Frase “não há dados sobre o mecanismo de ação” substituída por trecho da bula dos EUA | Frase sobre a falta de dados do mecanismo de ação substituída por um trecho com fonte | [DailyMed: Beovu (brolucizumab) prescribing information, Novartis Pharmaceuticals Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=5d1dc1fa-a2d3-46ed-9e9a-c1a036590d3d) |
| 2026-12-25 | Resumo dos fatos dos registros da ANVISA no Brasil (contagem sobre 1 registro vigente) | Seção com fontes acrescentada | [ANVISA — dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-12-25 | Ensaios registrados no Brasil: 1 (selecionados no ClinicalTrials.gov pelo país do centro de pesquisa) | Seção com fontes acrescentada | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Aviso de isenção de responsabilidade

Este conteúdo é apenas para fins de pesquisa e não constitui aconselhamento médico.
É necessária validação clínica antes de qualquer aplicação clínica.

---


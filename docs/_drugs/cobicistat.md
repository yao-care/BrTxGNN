---
layout: default
title: Cobicistat
parent: Apenas Predição do Modelo (L5)
nav_order: 239
evidence_level: L5
indication_count: 3
last_modified_at: 2026-11-24
description: "Cobicistat: nova indicação prevista, Síndrome da imunodeficiência adquirida felina (feline acquired immuno… (nível de evidência L5). Indicação original: Associações de antivirais para o tratamento de…"
monitor_inn: "cobicistat"
predicted_indications: ["feline acquired immunodeficiency syndrome", "simian immunodeficiency virus infection", "neurodevelopmental disorder with ataxic gait, absent speech, and decreased cortical white matter"]
---

# Cobicistat
{: .fs-9 }

Nível de evidência: **L5** | Indicações previstas: **3** 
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

## Cobicistat: Da infecção por HIV à síndrome da imunodeficiência adquirida felina
{: .text-alpha }

## Resumo em Uma Frase

Cobicistat é um potencializador farmacocinético (inibidor de CYP3A) usado em associações de antirretrovirais para o tratamento de infecções por HIV.
O modelo TxGNN prevê que pode ser eficaz para a **síndrome da imunodeficiência adquirida felina (feline acquired immunodeficiency syndrome)**,
mas atualmente há **0 ensaios clínicos** e **0 publicações** apoiando esta direção; trata-se apenas de uma previsão do modelo.

---

## Visão Geral Rápida

| Item | Conteúdo |
|------|------|
| Indicação Original | Associações de antivirais para o tratamento de infecções por HIV |
| Nova Indicação Prevista | Síndrome da imunodeficiência adquirida felina (feline acquired immunodeficiency syndrome) |
| Pontuação de Previsão TxGNN | 0,9992 |
| Nível de Evidência | L5 |
| Situação no Mercado Brasileiro | Comercializado (registros ativos: 1 de 2) |
| Número de Registros | 2 (ativos: 1) |
| Decisão Recomendada | Hold |

---

## Por que Esta Previsão é Razoável?

Segundo a seção “Mechanism of Action” da bula aprovada pela FDA dos EUA (Prescribing Information) para Cobicistat (tradução não oficial): “O cobicistate é um inibidor baseado em mecanismo do citocromo P450 3A (CYP3A). A inibição do metabolismo mediado pelo CYP3A pelo cobicistate aumenta a exposição sistêmica aos substratos do CYP3A atazanavir e darunavir.” Texto original em inglês: "Cobicistat is a mechanism-based inhibitor of cytochrome P450 3A (CYP3A). Inhibition of CYP3A-mediated metabolism by cobicistat increases the systemic exposure of CYP3A substrates atazanavir and darunavir." ([DailyMed: Tybost (cobicistat) prescribing information, Gilead Sciences, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=3784c35c-e87f-410c-900b-8fd6313c6010), versão de 2026-02-10; acessado em 2026-11-19). Segundo informações conhecidas, o cobicistat é um inibidor de CYP3A que atua como potencializador farmacocinético, sem atividade antiviral própria. Ele é usado para aumentar a exposição a inibidores de protease do HIV-1 (como darunavir e atazanavir) e ao inibidor de integrase elvitegravir.

O vírus da imunodeficiência felina (FIV) é um lentivírus relacionado ao HIV, e sua protease tem estrutura semelhante. Por isso, é concebível um raciocínio de regime potencializado. Contudo, a pontuação elevada do modelo TxGNN (deep learning) pode refletir semelhanças que o modelo aprendeu entre doenças relacionadas, e não evidência biológica.

Não foram fornecidos dados veterinários, ensaios clínicos ou literatura. Além disso, o efeito de potencialização dependeria de um antiviral parceiro ativo contra o FIV; isoladamente, o cobicistat não tem efeito antiviral.

**Outras previsões do modelo (todas com nível L5 e recomendação Hold):**
- **Infecção pelo vírus da imunodeficiência símia (SIV)** (pontuação 0,9992): o SIV é o equivalente em primatas não humanos do HIV e é amplamente usado como modelo. A aplicação do cobicistat seria, em princípio, um uso de pesquisa pré-clínica, e não uma indicação terapêutica humana.
- **Transtorno do neurodesenvolvimento com marcha atáxica, ausência de fala e redução da substância branca cortical** (pontuação 0,9991): não foi possível estabelecer vínculo mecanístico plausível. A pontuação parece ser uma previsão sem respaldo biológico.

---

<!-- review:begin br-lt-20261225-cobicistat-1 -->

## Ensaios clínicos registrados no Brasil

Esta tabela lista os ensaios clínicos intervencionais registrados no ClinicalTrials.gov que indicam Cobicistat como intervenção estudada e que têm pelo menos um centro de pesquisa no Brasil. Ela não é a mesma coisa que a seção “Evidências de Ensaios Clínicos” desta página: aquela seção trata dos ensaios das indicações previstas pelo modelo, sem filtro de país, enquanto esta tabela responde se o medicamento tem ensaios registrados no Brasil. Os títulos dos ensaios e os nomes dos centros são transcritos do registro e não foram traduzidos. O registro de um ensaio não é evidência de que o medicamento funcione para aquela indicação e não altera o nível de evidência nem a recomendação desta página.

| Número de registro | Título do ensaio | Fase | Situação | Participantes | Centro de pesquisa no Brasil | Período |
|------|------|------|------|------|------|------|
| [NCT02859558](https://clinicaltrials.gov/study/NCT02859558) | Early ART to Limit Infection and Establishment of Reservoir | Phase 2 | Completed | 195 | Hospital Nossa Senhora da Conceicao CRS (12201) · Instituto de Pesquisa Clinica Evandro Chagas (12101) | 2017-01-24 – 2025-04-16 |

Fonte: ClinicalTrials.gov (filtro AREA[LocationCountry]Brazil AND AREA[StudyType]INTERVENTIONAL); 1 registro encontrado, 1 exibido, em ordem de fase e número de participantes. Consultado em 2026-12-25.

<!-- review:end br-lt-20261225-cobicistat-1 -->

## Informações de Comercialização no Brasil

<!-- licenses:begin -->

| Registro | Produto | Empresa detentora | Situação |
|------|------|------|------|
| 112363434 | SYMTUZA® | JANSSEN-CILAG FARMACÊUTICA LTDA | Ativo |
| 109290009 | GENVOYA | GILEAD SCIENCES FARMACEUTICA DO BRASIL LTDA | Cancelado |

<!-- licenses:end -->

---

<!-- review:begin br-lf-20261225-cobicistat-1 -->

## Resumo dos fatos dos registros no Brasil

Esta tabela é gerada pelo programa a partir dos dados abertos de medicamentos da ANVISA usados neste relatório. Os dados de Cobicistat têm 2 registros: 1 vigente(s) e 1 cancelado(s). Os números da tabela contam apenas os registros vigentes, e o texto da coluna de itens é transcrito da ANVISA, sem tradução.

| Categoria | Item (como consta na ANVISA) | Registros vigentes |
|------|------|------|
| Classe terapêutica | ASSOCIAÇÕES DE ANTIVIRÓTICOS PARA O TRATAMENTO DE INFECÇÕES POR HIV | 1 |
| Categoria regulatória | Novo | 1 |
| Composição | Associação | 1 |
| Empresa detentora | 51780468000187 - JANSSEN-CILAG FARMACÊUTICA LTDA | 1 |

Fonte: dados abertos de medicamentos da ANVISA, conforme os dados usados neste relatório; contagem sobre 1 registro vigente. O programa recalcula esta tabela sempre que os dados de registro mudam. Consultado em 2026-12-25.

<!-- review:end br-lf-20261225-cobicistat-1 -->

## Considerações de Segurança

- **Interações Medicamentosas**: foram identificadas **420 interações** registradas. Exemplos de gravidade **maior**: loperamida, triamcinolona, cisaprida e budesonida. Exemplos de gravidade **moderada**: hidrocortisona, aprepitanto, betametasona, clotrimazol, dexametasona, metoclopramida, repaglinida e claritromicina. Exemplo de gravidade **menor**: prucaloprida. Há padrão marcante de interação com corticosteroides, compatível com a inibição de CYP3A.

Consulte a bula para informações adicionais de segurança (advertências e contraindicações).

---

## Conclusão e Próximos Passos

**Decisão: Hold**

**Justificativa:**
- Não há ensaios clínicos nem literatura que sustentem nenhuma das indicações previstas (nível L5). O cobicistat não tem atividade antiviral própria, as indicações previstas são veterinárias ou de pesquisa, ou sem vínculo biológico evidente.

<!-- review:begin br-lic-20261106-cobicistat-1 -->

> **Correção de verificação (2026-11-06)**: Texto original: “O cobicistat não tem atividade antiviral própria, as indicações previstas são veterinárias ou de pesquisa, ou sem vínculo biológico evidente, e o único registro brasileiro está cancelado.” Removido: a afirmação de que os registros estariam cancelados, vencidos ou inválidos não correspondia aos dados de registro (dados abertos de medicamentos da ANVISA, em 2026-11-06). Os números atualizados de registros estão no resumo rápido e nas informações de comercialização. Fonte: [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv).

<!-- review:end br-lic-20261106-cobicistat-1 -->

**Para prosseguir, é necessário:**
- Obter e analisar a bula na ANVISA (advertências e contraindicações), pois a triagem de segurança não pode avançar sem esses dados
- Complementar os dados de mecanismo de ação (consulta ao DrugBank)
- Buscar dados veterinários ou pré-clínicos (FIV/SIV) e definir o antiviral parceiro ativo
- Avaliar se há interesse regulatório e de mercado
- Descartar ou reavaliar a previsão para o transtorno do neurodesenvolvimento, por ausência de racional mecanístico

<!-- review:begin br-lic-20261106-cobicistat-2 -->

> **Correção de verificação (2026-11-06)**: Texto original: “Avaliar se há interesse regulatório e de mercado, dado que o registro no Brasil está cancelado” Removido: a afirmação de que os registros estariam cancelados, vencidos ou inválidos não correspondia aos dados de registro (dados abertos de medicamentos da ANVISA, em 2026-11-06). Os números atualizados de registros estão no resumo rápido e nas informações de comercialização. Fonte: [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv).

<!-- review:end br-lic-20261106-cobicistat-2 -->

<!-- review:begin log -->

## Registro de verificação

Abaixo está o registro de verificação desta página: afirmações conferidas com os dados oficiais de registro (dados abertos de medicamentos da ANVISA). As correções se limitam a fatos básicos; as previsões do modelo, os níveis de evidência e as conclusões não foram reescritos. A frase que dizia não haver dados sobre o mecanismo de ação foi substituída por um trecho da bula oficial ou da base de dados citada (com tradução não oficial).

| Data da verificação | Item | Ação | Fonte |
|------|------|------|------|
| 2026-11-06 | Removido: “e o único registro brasileiro está cancelado” | Corrigido (revisado em 2026-11-24; versão anterior guardada no registro) | [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-11-06 | Removido: “dado que o registro no Brasil está cancelado” | Corrigido (revisado em 2026-11-24; versão anterior guardada no registro) | [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-11-19 | Frase “não há dados sobre o mecanismo de ação” substituída por trecho da bula dos EUA | Frase sobre a falta de dados do mecanismo de ação substituída por um trecho com fonte | [DailyMed: Tybost (cobicistat) prescribing information, Gilead Sciences, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=3784c35c-e87f-410c-900b-8fd6313c6010) |
| 2026-12-25 | Resumo dos fatos dos registros da ANVISA no Brasil (contagem sobre 1 registro vigente) | Seção com fontes acrescentada | [ANVISA — dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-12-25 | Ensaios registrados no Brasil: 1 (selecionados no ClinicalTrials.gov pelo país do centro de pesquisa) | Seção com fontes acrescentada | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Aviso de isenção de responsabilidade

Este conteúdo é apenas para fins de pesquisa e não constitui aconselhamento médico.
É necessária validação clínica antes de qualquer aplicação clínica.

---


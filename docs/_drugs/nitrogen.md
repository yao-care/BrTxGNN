---
layout: default
title: Nitrogen
parent: Apenas Predição do Modelo (L5)
nav_order: 475
evidence_level: L5
indication_count: 4
last_modified_at: 2026-11-24
monitor_inn: "nitrogen"
predicted_indications: ["16q24.1 microdeletion syndrome", "primary interstitial lung disease specific to childhood", "isolated pulmonary capillaritis", "congenital pulmonary lymphangiectasia"]
description: "Nitrogen: nova indicação prevista, 16q24.1 microdeletion syndrome (nível de evidência L5). No Brasil, registros na ANVISA: 1 (ativos: 0)"
---

# Nitrogen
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

## Nitrogen: 16q24.1 microdeletion syndrome
{: .text-alpha }

## Resumo em Uma Frase

Nitrogênio (Ar Sintético Medicinal) é um gás cujas indicações originais são a displasia capilar alveolar congênita e a síndrome de circulação fetal persistente.
O modelo TxGNN prevê que pode ser eficaz para a **síndrome de microdeleção 16q24.1 (16q24.1 microdeletion syndrome)**, mas atualmente há **0 ensaios clínicos** e **0 publicações** apoiando esta direção. Trata-se de uma previsão exclusivamente computacional.

## Visão Geral Rápida

| Item | Conteúdo |
|------|------|
| Indicação Original | Não consta nos dados locais |
| Nova Indicação Prevista | 16q24.1 microdeletion syndrome |
| Pontuação de Previsão TxGNN | 0.9973 |
| Nível de Evidência | L5 |
| Situação no Mercado Brasileiro | Não comercializado (registros cancelados: 1 de 1) |
| Número de Registros | 1 (ativos: 0) |
| Decisão Recomendada | Hold |

## Por que Esta Previsão é Razoável?

Atualmente, não há dados detalhados sobre o mecanismo de ação. O nitrogênio é, provavelmente, um gás inerte usado como transportador ou diluente em misturas gasosas, e não há descrição farmacológica de um efeito terapêutico direto.

A síndrome de microdeleção 16q24.1 envolve a deleção da região do gene FOXF1, que está intimamente relacionada à displasia capilar alveolar com desalinhamento das veias pulmonares (ACD/MPV), uma das indicações originais listadas. Isso sugere uma sobreposição fenotípica plausível na hipertensão pulmonar neonatal.

Contudo, a pontuação vem do modelo TxGNN (aprendizado profundo) e pode refletir semelhanças que o modelo aprendeu entre doenças relacionadas, não evidência biológica. Não foram fornecidos dados de mecanismo ou clínicos que sustentem a previsão.

Outras indicações previstas, também apenas computacionais (pontuações de 0,9968 a 0,9972):
- Doença pulmonar intersticial primária específica da infância
- Capilarite pulmonar isolada
- Linfangiectasia pulmonar congênita

Em todas, a pontuação vem do modelo TxGNN (aprendizado profundo) e pode refletir semelhanças aprendidas pelo modelo entre doenças relacionadas, não evidência biológica de efeito do fármaco.

<!-- review:begin br-lt-20261225-nitrogen-1 -->

## Ensaios clínicos registrados no Brasil

Esta tabela lista os ensaios clínicos intervencionais registrados no ClinicalTrials.gov que indicam Nitrogen como intervenção estudada e que têm pelo menos um centro de pesquisa no Brasil. Ela não é a mesma coisa que a seção “Evidências de Ensaios Clínicos” desta página: aquela seção trata dos ensaios das indicações previstas pelo modelo, sem filtro de país, enquanto esta tabela responde se o medicamento tem ensaios registrados no Brasil. Os títulos dos ensaios e os nomes dos centros são transcritos do registro e não foram traduzidos. O registro de um ensaio não é evidência de que o medicamento funcione para aquela indicação e não altera o nível de evidência nem a recomendação desta página.

| Número de registro | Título do ensaio | Fase | Situação | Participantes | Centro de pesquisa no Brasil | Período |
|------|------|------|------|------|------|------|
| [NCT01459393](https://clinicaltrials.gov/study/NCT01459393) | Comparison Between 5-aminolevulinic Acid Photodynamic Therapy Versus Cryotherapy for Actinic Keratosis Treatment | Phase 3 | Completed | 137 | Barretos Cancer Hospital | 2010-11 – 2011-11 |

Fonte: ClinicalTrials.gov (filtro AREA[LocationCountry]Brazil AND AREA[StudyType]INTERVENTIONAL); 1 registro encontrado, 1 exibido, em ordem de fase e número de participantes. Consultado em 2026-12-25.

<!-- review:end br-lt-20261225-nitrogen-1 -->

## Informações de Comercialização no Brasil

<!-- licenses:begin -->

| Registro | Produto | Empresa detentora | Situação |
|------|------|------|------|
| 113000005 | TRENTAL | SANOFI-AVENTIS FARMACÊUTICA LTDA | Cancelado |

<!-- licenses:end -->

## Considerações de Segurança

- **Contraindicações (grafo de conhecimento, não texto de bula)**: o grafo associa o fármaco a contraindicações em metemoglobinemia, sulfemoglobinemia e insuficiência cardíaca.

Não há dados de interações medicamentosas. Consulte a bula para as demais informações de segurança.

## Conclusão e Próximos Passos

**Decisão: Hold**

**Justificativa:**
- A previsão é puramente computacional (nível L5), sem ensaios clínicos nem literatura, e sem racional farmacológico plausível para um gás inerte. A situação do registro nos dados da ANVISA está no resumo rápido e na tabela de registros.

<!-- review:begin br-lic-20261201s-nitrogen-1 -->

> **Correção de verificação (2026-12-01)**: Texto original: “O fármaco não é comercializado no Brasil.” Removidos números ou situação fixos dos registros (revisão de 2026-12-01): mudam com os dados semanais da ANVISA; os números e a situação atualizados estão no resumo rápido e na tabela de registros da seção de comercialização. Fonte: [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv).

<!-- review:end br-lic-20261201s-nitrogen-1 -->

**Para prosseguir, é necessário:**
- Obter os dados de mecanismo de ação (por exemplo, via API do DrugBank) e confirmar o papel do nitrogênio como gás transportador ou diluente
- Obter e analisar a bula da ANVISA (advertências e contraindicações), pois a ausência desses dados impede a triagem de segurança
- Buscar ensaios clínicos e literatura específicos para a síndrome de microdeleção 16q24.1 e o nitrogênio
- Avaliar a compatibilidade de via de administração e a situação regulatória no Brasil

<!-- review:begin log -->

## Registro de verificação

Abaixo está o registro de verificação desta página: afirmações conferidas com os dados oficiais de registro (dados abertos de medicamentos da ANVISA). As correções se limitam a fatos básicos; as previsões do modelo, os níveis de evidência e as conclusões não foram reescritos.

| Data da verificação | Item | Ação | Fonte |
|------|------|------|------|
| 2026-12-01 | „O fármaco não é comercializado no Brasil.“ → „A situação do registro nos dados da ANVISA está no resumo rápido e na tabela de registros.“ | Corrigido | [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-12-25 | Ensaios registrados no Brasil: 1 (selecionados no ClinicalTrials.gov pelo país do centro de pesquisa) | Seção com fontes acrescentada | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Aviso de isenção de responsabilidade

Este conteúdo é apenas para fins de pesquisa e não constitui aconselhamento médico.
É necessária validação clínica antes de qualquer aplicação clínica.

---


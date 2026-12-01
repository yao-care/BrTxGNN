---
layout: default
title: Gemifloxacin
parent: Apenas Predição do Modelo (L5)
nav_order: 339
evidence_level: L5
indication_count: 10
last_modified_at: 2026-10-31
description: "Gemifloxacin: nova indicação prevista, Síndrome de hiperviscosidade policlonal (polyclonal hyperviscosity sy… (nível de evidência L5). Indicação original: Antibióticos sistêmicos simples"
monitor_inn: "gemifloxacin"
predicted_indications: ["polyclonal hyperviscosity syndrome", "hyperamylasemia", "congenital analbuminemia", "blood group incompatibility", "premalignant hematological system disease", "monoclonal gammopathy", "hematological disease associated with an acquired peripheral neuropathy", "septicemic plague", "congenital hematological disorder", "endomyometritis"]
---

# Gemifloxacin
{: .fs-9 }

Nível de evidência: **L5** | Indicações previstas: **10** 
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

## Gemifloxacino: De antibiótico sistêmico para síndrome de hiperviscosidade policlonal
{: .text-alpha }

## Resumo em Uma Frase

Gemifloxacino (FACTIVE) é um antibiótico fluoroquinolônico, registrado na ANVISA na categoria "antibióticos sistêmicos simples".
O modelo TxGNN prevê que pode ser eficaz para **síndrome de hiperviscosidade policlonal (polyclonal hyperviscosity syndrome)**,
mas atualmente há **0 ensaios clínicos** e **0 publicações** apoiando esta direção; a previsão vem do modelo TxGNN (deep learning) e pode refletir semelhanças que o modelo aprendeu entre doenças relacionadas, não evidência biológica.

## Visão Geral Rápida

| Item | Conteúdo |
|------|------|
| Indicação Original | Antibióticos sistêmicos simples |
| Nova Indicação Prevista | Síndrome de hiperviscosidade policlonal (polyclonal hyperviscosity syndrome) |
| Pontuação de Previsão TxGNN | 0,9989 |
| Nível de Evidência | L5 |
| Situação no Mercado Brasileiro | Não comercializado (registros cancelados: 1 de 1) |
| Número de Registros | 1 (ativos: 0) |
| Decisão Recomendada | Hold |

## Por que Esta Previsão é Razoável?

Atualmente, não há dados detalhados sobre o mecanismo de ação nos dados compilados para este relatório. Segundo informações conhecidas, o gemifloxacino pertence à classe das fluoroquinolonas, que inibem a DNA girase e a topoisomerase IV bacterianas, e sua utilidade como antibacteriano é reconhecida.

Na prática, **a previsão principal não parece razoável do ponto de vista biológico**. A hiperviscosidade policlonal decorre do aumento de imunoglobulinas ou proteínas séricas, algo que um antibacteriano não deveria corrigir. A pontuação elevada (0,9989) vem do modelo TxGNN (deep learning) e pode refletir semelhanças que o modelo aprendeu entre doenças relacionadas, não evidência biológica, sem ensaios ou literatura que a sustentem. Outras previsões do topo da lista (hiperamilasemia, analbuminemia congênita, gamopatia monoclonal, entre outras) também carecem de base mecanística.

Entre as previsões analisadas, as mais plausíveis são infecções, por extrapolação de classe:
- **Peste septicêmica** (pontuação 0,9967, nível L4): fluoroquinolonas como ciprofloxacino, levofloxacino e moxifloxacino são opções reconhecidas contra *Yersinia pestis*. Seria necessário teste de suscetibilidade in vitro e dados em modelos animais.
- **Endomiometrite** (pontuação 0,9930, nível L4): infecção pélvica polimicrobiana; o gemifloxacino tem cobertura limitada de anaeróbios e já existem esquemas consolidados (como clindamicina + gentamicina).

## Considerações de Segurança

- **Contraindicações e condições de risco (grafo de conhecimento, não texto de bula)**: síndrome do QT longo (inclusive familiar), torsades de pointes, epilepsia, transtornos de ansiedade e neuróticos, distimia, deficiência de potássio, tendinite, periartrite, exostose, doenças do sistema nervoso periférico e neuropatia periférica, colite por *Clostridium difficile*, enterocolite necrosante perinatal, insuficiência renal, miastenia gravis e doenças da junção neuromuscular.
- **Interações medicamentosas**: foram identificadas 273 interações. Entre as de gravidade **maior** estão hidrocortisona, betametasona, clorpropamida e dolasetrona. Entre as moderadas estão antidiabéticos (acarbose, metformina, pioglitazona, canagliflozina, dapagliflozina, empagliflozina, alogliptina, albiglutida, dulaglutida), famotidina, ácido acetilsalicílico, bisacodil, acetato de cálcio, claritromicina e loperamida. A cimetidina tem interação menor.
- A neuropatia periférica é efeito adverso conhecido das fluoroquinolonas, o que argumenta contra o uso em condições com neuropatia associada (como a hematológica adquirida prevista no ranking).

Consulte a bula para as advertências e contraindicações oficiais.

## Informações de Comercialização no Brasil

<!-- licenses:begin -->

| Registro | Produto | Empresa detentora | Situação |
|------|------|------|------|
| 105730363 | FACTIVE | ACHÉ LABORATÓRIOS FARMACÊUTICOS S.A | Cancelado |

<!-- licenses:end -->

## Conclusão e Próximos Passos

**Decisão: Hold**

**Justificativa:**
- Não há ensaios clínicos nem literatura para a indicação prevista, e não existe vínculo mecanístico plausível entre um antibacteriano e a hiperviscosidade policlonal. Além disso, a viabilidade prática depende da situação do registro no Brasil (atualizada no resumo rápido e na tabela de registros).

<!-- review:begin br-lic-20261201s-gemifloxacin-1 -->

> **Correção de verificação (2026-12-01)**: Texto original: “Além disso, o único registro no Brasil está cancelado, o que limita a viabilidade prática.” Removidos números ou situação fixos dos registros (revisão de 2026-12-01): mudam com os dados semanais da ANVISA; os números e a situação atualizados estão no resumo rápido e na tabela de registros da seção de comercialização. Fonte: [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv).

<!-- review:end br-lic-20261201s-gemifloxacin-1 -->

**Para prosseguir, é necessário:**
- Obter e analisar a bula na ANVISA (advertências e contraindicações), pois a triagem de segurança está bloqueada sem esses dados
- Obter dados do mecanismo de ação no DrugBank
- Se houver interesse, priorizar hipóteses anti-infecciosas (peste septicêmica, endomiometrite) com testes de suscetibilidade in vitro e modelos animais
- Avaliar a viabilidade regulatória e comercial, dado o cancelamento do registro

<!-- review:begin log -->

## Registro de verificação

Abaixo está o registro de verificação desta página: afirmações conferidas com os dados oficiais de registro (dados abertos de medicamentos da ANVISA). As correções se limitam a fatos básicos; as previsões do modelo, os níveis de evidência e as conclusões não foram reescritos.

| Data da verificação | Item | Ação | Fonte |
|------|------|------|------|
| 2026-12-01 | „Além disso, o único registro no Brasil está cancelado, o que limita a viabilidade prática.“ → „Além disso, a viabilidade prática depende da situação do registro no Brasil (atualizada no“ | Corrigido | [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |

<!-- review:end log -->

## Aviso de isenção de responsabilidade

Este conteúdo é apenas para fins de pesquisa e não constitui aconselhamento médico.
É necessária validação clínica antes de qualquer aplicação clínica.

---


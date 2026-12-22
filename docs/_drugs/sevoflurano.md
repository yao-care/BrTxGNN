---
layout: default
title: Sevoflurano
parent: Apenas Predição do Modelo (L5)
nav_order: 856
evidence_level: L5
indication_count: 10
drugbank_id: DB01236
monitor_inn: "Sevoflurane"
predicted_indications: ["Prinzmetal angina", "Tourette syndrome", "fibromyalgia", "tendinitis", "myositis fibrosa", "idiopathic granulomatous myositis", "nephrogenic syndrome of inappropriate antidiuresis", "trichotillomania", "migraine disorder", "inclusion body myositis"]
last_modified_at: 2026-12-22
description: "Sevoflurano: nova indicação prevista, Angina de Prinzmetal (Prinzmetal angina) (nível de evidência L5). No Brasil, registros na ANVISA: 10 (ativos: 6)"
---

# Sevoflurano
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

## Sevoflurano: Angina de Prinzmetal (Prinzmetal angina)
{: .text-alpha }

## Resumo em Uma Frase

Sevoflurano é um anestésico geral inalatório, com registros ativos no Brasil.
O modelo TxGNN prevê que pode ser eficaz para **Angina de Prinzmetal (Prinzmetal angina)**, mas atualmente há **0 ensaios clínicos** e **0 publicações** apoiando esta direção. Trata-se apenas de uma previsão do modelo.

## Visão Geral Rápida

| Item | Conteúdo |
|------|------|
| Indicação Original | Não consta nos dados locais |
| Nova Indicação Prevista | Angina de Prinzmetal (Prinzmetal angina) |
| Pontuação de Previsão TxGNN | 0.9978 |
| Nível de Evidência | L5 |
| Situação no Mercado Brasileiro | Comercializado (registros ativos: 6 de 10) |
| Número de Registros | 10 (ativos: 6) |
| Decisão Recomendada | Hold |

## Por que Esta Previsão é Razoável?

Segundo o ChEMBL (EMBL-EBI), o mecanismo de ação registrado para Sevoflurano é (tradução não oficial): “Modulador positivo do receptor de glicina (alfa-1/beta); modulador alostérico positivo do receptor GABA-A; canal aniônico; Abridor do membro 10 da subfamília K de canais de potássio; Abridor do membro 18 da subfamília K de canais de potássio”. Texto original em inglês: "Glycine receptor (alpha-1/beta) positive modulator; GABA-A receptor; anion channel positive allosteric modulator; Potassium channel subfamily K member 10 opener; Potassium channel subfamily K member 18 opener" ([ChEMBL CHEMBL1200694 (sevoflurane): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1200694), CC BY-SA 3.0; acessado em 2026-12-21). De forma geral, anestésicos voláteis como o sevoflurano têm algum efeito vasodilatador e de modulação de canais de cálcio, o que poderia, em tese, se relacionar ao vasoespasmo coronariano que caracteriza a angina de Prinzmetal.

Essa ligação é, porém, especulativa. Não há ensaios nem literatura que a sustentem. Além disso, o sevoflurano é um anestésico inalatório de uso agudo, pouco adequado ao tratamento crônico de uma condição como a angina vasoespástica. A previsão deve ser tratada como uma hipótese a ser investigada, e não como indicação de uso.

## Evidências de Ensaios Clínicos

Atualmente não há ensaios clínicos relacionados registrados.

## Evidências da Literatura

Atualmente não há literatura relacionada.

## Informações de Comercialização no Brasil

<!-- licenses:begin -->

| Registro | Produto | Empresa detentora | Situação |
|------|------|------|------|
| 100630221 | SEVOFLURANO | INSTITUTO BIOCHIMICO INDÚSTRIA FARMACÊUTICA LTDA | Ativo |
| 102980148 | SEVOCRIS | CRISTÁLIA PRODUTOS QUÍMICOS FARMACÊUTICOS LTDA. | Ativo |
| 102980597 | SEVOQ | CRISTÁLIA PRODUTOS QUÍMICOS FARMACÊUTICOS LTDA. | Ativo |
| 104971414 | SEVOFLURANO | UNIÃO QUÍMICA FARMACÊUTICA NACIONAL S/A | Ativo |
| 104971420 | VOFLUR | UNIÃO QUÍMICA FARMACÊUTICA NACIONAL S/A | Ativo |
| 106830177 | SEVONESS | BAXTER HOSPITALAR LTDA | Ativo |
| 100630219 | ANESEVO | INSTITUTO BIOCHIMICO INDÚSTRIA FARMACÊUTICA LTDA | Cancelado |
| 100630252 | SEV | INSTITUTO BIOCHIMICO INDÚSTRIA FARMACÊUTICA LTDA | Cancelado |
| 105530202 | SEVORANE | ABBOTT LABORATÓRIOS DO BRASIL LTDA | Cancelado |
| 198600006 | SEVORANE | ABBVIE FARMACÊUTICA LTDA. | Cancelado |

<!-- licenses:end -->

Dos 10 registros, 6 estão válidos e 4 cancelados. A tabela lista os 5 principais.

## Considerações de Segurança

Consulte a bula para informações de segurança.

## Conclusão e Próximos Passos

**Decisão: Hold**

**Justificativa:**
A previsão se baseia apenas no modelo, sem ensaios clínicos nem publicações que estudem a angina de Prinzmetal, e o perfil de uso do sevoflurano (anestesia aguda inalatória) é incompatível com o tratamento crônico dessa doença.

**Para prosseguir, é necessário:**
- Dados do mecanismo de ação do fármaco e análise de sua relação com o vasoespasmo coronariano
- Estudos pré-clínicos que avaliem o efeito do sevoflurano no vasoespasmo coronariano
- Informações de segurança da bula (advertências e contraindicações), ainda não compiladas
- Avaliação da viabilidade de via de administração e regime de uso para uma condição crônica

<!-- review:begin log -->

## Registro de verificação

Abaixo, o registro de verificação desta página. A frase que dizia não haver dados sobre o mecanismo de ação foi substituída por um trecho da bula oficial ou da base de dados citada (com tradução não oficial); as previsões do modelo, os níveis de evidência e as conclusões não foram reescritos.

| Data da verificação | Item | Ação | Fonte |
|------|------|------|------|
| 2026-12-21 | Frase “não há dados sobre o mecanismo de ação” substituída por trecho da base de dados ChEMBL | Frase sobre a falta de dados do mecanismo de ação substituída por um trecho com fonte | [ChEMBL CHEMBL1200694 (sevoflurane): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1200694) |

<!-- review:end log -->

## Aviso de isenção de responsabilidade

Este conteúdo é apenas para fins de pesquisa e não constitui aconselhamento médico.
É necessária validação clínica antes de qualquer aplicação clínica.

---


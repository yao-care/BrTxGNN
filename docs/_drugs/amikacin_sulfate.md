---
layout: default
title: Amikacin Sulfate
parent: Apenas Predição do Modelo (L5)
nav_order: 51
evidence_level: L5
indication_count: 10
drugbank_id: DB00479
monitor_inn: "Amikacin"
predicted_indications: ["paratyphoid fever", "diffuse scleroderma", "punctate epithelial keratoconjunctivitis", "typhoid fever", "epiglottitis", "salmonellosis", "congenital analbuminemia", "hyperamylasemia", "polyclonal hyperviscosity syndrome", "meningococcemia"]
last_modified_at: 2026-12-23
description: "Amikacin Sulfate: nova indicação prevista, Febre paratifoide (paratyphoid fever) (nível de evidência L5). Indicação original: AMINOGLICOSIDEOS"
---

# Amikacin Sulfate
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

## Amikacin Sulfate: Febre paratifoide (paratyphoid fever)
{: .text-alpha }

## Resumo em Uma Frase

A amicacina é um antibiótico da classe dos aminoglicosídeos, com registros ativos no Brasil.
O modelo TxGNN prevê que ela pode ser eficaz para **Febre paratifoide (paratyphoid fever)**,
mas atualmente **não há ensaios clínicos** e há **9 publicações** relacionadas, todas de natureza observacional, de vigilância ou relato de caso, sem demonstração de benefício clínico.

## Visão Geral Rápida

| Item | Conteúdo |
|------|------|
| Indicação Original | AMINOGLICOSIDEOS |
| Nova Indicação Prevista | Febre paratifoide (paratyphoid fever) |
| Pontuação de Previsão TxGNN | 0.9982 |
| Nível de Evidência | L5 |
| Situação no Mercado Brasileiro | Comercializado (registros ativos: 3 de 4) |
| Número de Registros | 4 (ativos: 3) |
| Decisão Recomendada | Hold |

## Por que Esta Previsão é Razoável?

Segundo a seção “Mechanism of Action” da bula aprovada pela FDA dos EUA (Prescribing Information) para Amikacin Sulfate (tradução não oficial): “A amicacina, um aminoglicosídeo, liga-se ao ribossomo procariótico, inibindo a síntese proteica em bactérias sensíveis. Ela é bactericida in vitro contra bactérias Gram-positivas e Gram-negativas.” Texto original em inglês: "Amikacin, an aminoglycoside, binds to the prokaryotic ribosome, inhibiting protein synthesis in susceptible bacteria. It is bactericidal in vitro against Gram-positive and Gram-negative bacteria." ([DailyMed: amikacin sulfate prescribing information, Sagent Pharmaceuticals](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=f260ff2a-76a0-4672-9516-91c344b67890), versão de 2026-07-27; acessado em 2026-12-22). Segundo o conhecimento farmacológico geral, a amicacina é um aminoglicosídeo que inibe a síntese proteica bacteriana ao se ligar à subunidade ribossômica 30S, com atividade *in vitro* contra enterobactérias Gram-negativas, incluindo *Salmonella*.

Essa atividade explica por que o modelo associa o fármaco à febre paratifoide, causada por *Salmonella* Paratyphi. No entanto, a *Salmonella* é um patógeno intracelular e os aminoglicosídeos penetram mal nas células. Por isso, essa classe não é recomendada para febre entérica. O vínculo mecanístico é plausível no laboratório, mas fraco na prática clínica.

Os estudos disponíveis são sobretudo de vigilância e antibiogramas, além de relatos de caso. Nenhum estudo identificado avalia diretamente a amicacina como tratamento da febre paratifoide. Por esse motivo, o nível de evidência é L5, apesar de a classificação preliminar dos dados indicar L4.

## Evidências de Ensaios Clínicos

Atualmente não há ensaios clínicos relacionados registrados.

## Evidências da Literatura

| PMID | Ano | Tipo | Periódico | Principais Achados |
|------|-----|------|------|---------|
| [2516600](https://pubmed.ncbi.nlm.nih.gov/2516600/) | 1989 | Relato clínico | Mikrobiyoloji Bülteni | 48 pacientes com infecção por *S.* Paratyphi B tratados após resistência aos esquemas clássicos (ampicilina, cloranfenicol, cotrimoxazol); descreve antibióticos usados e resultados |
| [18383953](https://pubmed.ncbi.nlm.nih.gov/18383953/) | 2007 | Observacional prospectivo | J Indian Med Assoc | 145 crianças com febre entérica e hemocultura positiva; perfil clínico e sensibilidade de *S.* Typhi e Paratyphi |
| [10505326](https://pubmed.ncbi.nlm.nih.gov/10505326/) | 1999 | Relato de caso | Pediatr Hematol Oncol | Colecistite acalculosa por *S.* Paratyphi B em criança com leucemia, tratada com cefepima, amicacina e fator estimulador de granulócitos |
| [16410091](https://pubmed.ncbi.nlm.nih.gov/16410091/) | 2006 | Série de casos | J Pediatr Surg | Quatro crianças com abscesso esplênico tratadas com aspiração por agulha e antibióticos |
| [27407999](https://pubmed.ncbi.nlm.nih.gov/27407999/) | 2007 | Vigilância/observacional | Med J Armed Forces India | Sensibilidade *in vitro* de 45 isolados de *S.* Typhi e Paratyphi A; reemergência de sensibilidade ao cloranfenicol |
| [30724049](https://pubmed.ncbi.nlm.nih.gov/30724049/) | 2018 | Isolamento microbiológico | Pak J Biol Sci | Isolamento e identificação de *S.* Paratyphi em pacientes com febre entérica em Quetta |
| [14596347](https://pubmed.ncbi.nlm.nih.gov/14596347/) | 2003 | Vigilância | New Microbiol | Ocorrência de *S.* Typhi e Paratyphi na Jordânia entre 1988 e 2000 |
| [26905550](https://pubmed.ncbi.nlm.nih.gov/26905550/) | 2014 | Vigilância/antibiograma | JNMA | Frequência de isolados de hemocultura e perfil de sensibilidade em hospital de ensino |
| [8354556](https://pubmed.ncbi.nlm.nih.gov/8354556/) | 1993 | Vigilância | Indian J Pathol Microbiol | Cepas de *S.* Typhi multirresistentes (cloranfenicol, ampicilina, cotrimoxazol) mantiveram sensibilidade a aminoglicosídeos e ciprofloxacino |

## Informações de Comercialização no Brasil

<!-- licenses:begin -->

| Registro | Produto | Situação |
|------|------|------|
| 103700297 | SULFATO DE AMICACINA | Ativo |
| 110110002 | SULFATO DE AMICACINA | Ativo |
| 113430141 | SULFATO DE AMICACINA | Ativo |
| 100410217 | SULFATO DE AMICACINA | Cancelado |

<!-- licenses:end -->

## Considerações de Segurança

Consulte a bula para informações de segurança. Como classe, os aminoglicosídeos têm risco conhecido de nefrotoxicidade e ototoxicidade, o que limita o uso em novas indicações quando há alternativas melhores.

## Conclusão e Próximos Passos

**Decisão: Hold**

**Justificativa:**
- A pontuação do TxGNN é alta (0,9982), mas não há ensaios clínicos nem estudos que avaliem diretamente a amicacina na febre paratifoide. A literatura é de vigilância e relatos de caso, a penetração intracelular é ruim e existem alternativas estabelecidas (fluoroquinolonas, azitromicina, cefalosporinas de terceira geração).

**Para prosseguir, é necessário:**
- Obter e analisar a bula da ANVISA (advertências e contraindicações), hoje ausentes nos dados.
- Complementar os dados de mecanismo de ação a partir de fonte farmacológica confiável.
- Reunir evidência clínica comparativa específica para febre paratifoide, com desfechos de eficácia e segurança (nefro e ototoxicidade) frente aos tratamentos padrão.

<!-- review:begin log -->

## Registro de verificação

Abaixo, o registro de verificação desta página. A frase que dizia não haver dados sobre o mecanismo de ação foi substituída por um trecho da bula oficial ou da base de dados citada (com tradução não oficial); as previsões do modelo, os níveis de evidência e as conclusões não foram reescritos.

| Data da verificação | Item | Ação | Fonte |
|------|------|------|------|
| 2026-12-22 | Frase “não há dados sobre o mecanismo de ação” substituída por trecho da bula dos EUA | Frase sobre a falta de dados do mecanismo de ação substituída por um trecho com fonte | [DailyMed: amikacin sulfate prescribing information, Sagent Pharmaceuticals](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=f260ff2a-76a0-4672-9516-91c344b67890) |
| 2026-12-22 | Frase “não há dados sobre o mecanismo de ação” substituída por trecho da bula dos EUA | Frase sobre a falta de dados do mecanismo de ação substituída por um trecho com fonte | [DailyMed: amikacin sulfate prescribing information, Sagent Pharmaceuticals](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=f260ff2a-76a0-4672-9516-91c344b67890) |

<!-- review:end log -->

## Aviso de isenção de responsabilidade

Este conteúdo é apenas para fins de pesquisa e não constitui aconselhamento médico.
É necessária validação clínica antes de qualquer aplicação clínica.

---


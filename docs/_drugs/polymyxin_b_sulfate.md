---
layout: default
title: Polymyxin B Sulfate
parent: Apenas Predição do Modelo (L5)
nav_order: 762
evidence_level: L5
indication_count: 2
drugbank_id: DB00781
monitor_inn: "Polymyxin B"
predicted_indications: ["bronchitis", "laryngotracheitis"]
last_modified_at: 2026-12-22
description: "Polymyxin B Sulfate: nova indicação prevista, Bronquite (bronchitis) (nível de evidência L5). Indicação original: ANTIBIOTICOS SISTEMICOS SIMPLES"
---

# Polymyxin B Sulfate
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

## Polymyxin B Sulfate: Bronquite (bronchitis)
{: .text-alpha }

## Resumo em Uma Frase

Polimixina B (sulfato de polimixina B) é um antibiótico polipeptídico catiônico, com registros locais na categoria de antibióticos sistêmicos e de associações anti-infecciosas tópicas.
O modelo TxGNN prevê que pode ser eficaz para **Bronquite (bronchitis)**, mas a previsão tem **nenhum ensaio clínico** registrado e **12 publicações** relacionadas, em sua maioria indiretas, estudos de segurança ou modelos animais.

## Visão Geral Rápida

| Item | Conteúdo |
|------|------|
| Indicação Original | ANTIBIOTICOS SISTEMICOS SIMPLES; ANTIBACTERIANOS PARA USO SISTÊMICO; ANTINFECCIOSOS TOPICOS-ASSOCIACOES MEDICAMENTOSAS; ANTINFECCIOSOS TOPICOS PARA USO OFTALMICO; GLICOCORTICOIDES TOPICOS - ASSOCIACAO MEDICAMENTOSA |
| Nova Indicação Prevista | Bronquite (bronchitis) |
| Pontuação de Previsão TxGNN | 0.9987 |
| Nível de Evidência | L5 |
| Situação no Mercado Brasileiro | Comercializado (registros ativos: pelo menos 19) |
| Número de Registros | pelo menos 20 |
| Decisão Recomendada | Hold |

## Por que Esta Previsão é Razoável?

Segundo a seção “Clinical Pharmacology” da bula aprovada pela FDA dos EUA (Prescribing Information) para Polymyxin B Sulfate (tradução não oficial): “O sulfato de polimixina B tem ação bactericida contra quase todos os bacilos gram-negativos, exceto o grupo Proteus. As polimixinas aumentam a permeabilidade da membrana celular bacteriana, levando à morte da célula. Todas as bactérias gram-positivas, os fungos e os cocos gram-negativos são resistentes à polimixina B. Para informações específicas sobre os critérios interpretativos dos testes de sensibilidade e os métodos de teste e padrões de controle de qualidade associados reconhecidos pela FDA para este medicamento, consulte: https://www.fda.gov/STIC.” Texto original em inglês: "Polymyxin B sulfate has a bactericidal action against almost all gram-negative bacilli except the Proteus group. Polymyxins increase the permeability of the bacterial cell membrane leading to death of the cell. All gram-positive bacteria, fungi, and gram-negative cocci are resistant to polymyxin B. For specific information regarding susceptibility test criteria and associated test methods and quality control standards recognized by FDA for this drug, please see: https://www.fda.gov/STIC." ([DailyMed: Polymyxin B (polymyxin b sulfate) prescribing information, Hikma Pharmaceuticals USA Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=18daf0d1-b6f5-46f4-ab2f-01a594f3959c), versão de 2022-04-28; acessado em 2026-12-21). Segundo informações conhecidas, a polimixina B é um polipeptídeo catiônico que se liga ao lipopolissacarídeo (LPS) da membrana externa de bactérias Gram-negativas e a desestabiliza. Isso dá uma lógica antibacteriana plausível para infecções traqueobrônquicas causadas por bacilos Gram-negativos multirresistentes.

Os estudos mais próximos da previsão tratam de traqueobronquite e pneumonia por *Pseudomonas aeruginosa* ou *Acinetobacter baumannii*: uma comparação de coorte com outros antimicrobianos (2013) e uma série de 19 pacientes tratados com polimixina B inalada como resgate (2007). Esses trabalhos envolvem infecção bacteriana respiratória em contextos específicos, e não bronquite em geral, de modo que a evidência é indireta.

Há também um sinal de cautela: vários estudos mostram que a polimixina B inalada atua como broncoconstritora e agente de provocação brônquica inespecífica em asma e bronquite crônica, além de induzir acúmulo de eosinófilos em modelos animais. A pontuação alta do modelo é apenas uma previsão computacional.

## Evidências de Ensaios Clínicos

Atualmente não há ensaios clínicos relacionados registrados.

## Evidências da Literatura

Nenhum estudo citado avalia diretamente o tratamento da bronquite em si como doença-alvo com benefício demonstrado; por isso o nível de evidência é L5.

| PMID | Ano | Tipo | Periódico | Principais Achados |
|------|-----|------|------|---------|
| [23124906](https://pubmed.ncbi.nlm.nih.gov/23124906/) | 2013 | Coorte comparativa | Infection | Compara polimixina B com outros antimicrobianos em pneumonia associada à ventilação e traqueobronquite por *P. aeruginosa* ou *A. baumannii* |
| [17350201](https://pubmed.ncbi.nlm.nih.gov/17350201/) | 2007 | Série de casos | Diagn Microbiol Infect Dis | Polimixina B inalada em 19 pacientes com infecções respiratórias por bacilos Gram-negativos multirresistentes (pneumonia e traqueobronquite) |
| [4373513](https://pubmed.ncbi.nlm.nih.gov/4373513/) | 1974 | Relato clínico | J Kans Med Soc | Traqueobronquite por *Pseudomonas* tratada com gentamicina sistêmica e aerossol de polimixina B |
| [4319158](https://pubmed.ncbi.nlm.nih.gov/4319158/) | 1970 | Observação experimental | Chest | Observações experimentais com polimixina B endobrônquica em bronquite crônica |
| [231152](https://pubmed.ncbi.nlm.nih.gov/231152/) | 1979 | Estudo fisiológico | Lung | Reatividade brônquica à polimixina B inalada em asma e bronquite obstrutiva crônica (sinal de segurança) |
| [2984629](https://pubmed.ncbi.nlm.nih.gov/2984629/) | 1985 | Estudo fisiológico | Orv Hetil | Provocação brônquica inespecífica com polimixina B em asma e bronquite crônica |
| [4322737](https://pubmed.ncbi.nlm.nih.gov/4322737/) | 1971 | Carta/alerta de segurança | Ann Intern Med | Alerta sobre o perigo da inalação de polimixina B |
| [11359434](https://pubmed.ncbi.nlm.nih.gov/11359434/) | 2001 | Estudo animal | Clin Exp Allergy | Acúmulo de eosinófilos nas vias aéreas induzido por polimixina B reduz a responsividade brônquica em cobaias |
| [8054833](https://pubmed.ncbi.nlm.nih.gov/8054833/) | 1994 | Pré-clínico | Clin Auton Res | Modelo de bronquite eosinofílica em cobaias induzido por polimixina B (uso como indutor, não como terapia) |
| [28441858](https://pubmed.ncbi.nlm.nih.gov/28441858/) | 2017 | Modelo animal | Zhonghua Yi Xue Za Zhi | Modelo murino de bronquite eosinofílica induzido por polimixina B |

## Informações de Comercialização no Brasil

<!-- licenses:begin -->

| Registro | Produto | Situação |
|------|------|------|
| 100430918 | SULFATO DE POLIMIXINA B | Ativo |
| 100681106 | MAXITROL | Ativo |
| 102350174 | PREDMICIN | Ativo |
| 102351257 | OTOMIXYN | Ativo |
| 102980568 | SPOX | Ativo |
| 102980572 | SULFATO DE POLIMIXINA B | Ativo |
| 103900154 | OTOSPORIN | Ativo |
| 103900187 | LIDOSPORIN | Ativo |
| 104971311 | MAXINOM | Ativo |
| 104971471 | POLYCID | Ativo |
| 116370171 | SULFATO DE POLIMIXINA B | Ativo |
| 116370195 | POLY B | Ativo |
| 154230164 | FLUOCINOLONA ACETONIDA + SULFATO DE POLIMIXINA B + SULFATO D | Ativo |
| 154230165 | OTOSYLASE | Ativo |
| 154230188 | MAXIVIEW | Ativo |
| 154230191 | DEXAMETASONA + SULFATO DE NEOMICINA + SULFATO DE POLIMIXINA  | Ativo |
| 154230354 | TRIVIEW | Ativo |
| 155620062 | SULFATO DE POLIMIXINA B | Ativo |
| 188300026 | POLIXIL B | Ativo |
| 127480011 | BEDFORDPOLY - B | Cancelado |

Os dados contêm apenas parte dos registros; a lista pode estar incompleta.

<!-- licenses:end -->

A lista de registros pode estar parcial (pelo menos 20 registros).

## Considerações de Segurança

Consulte a bula para informações de segurança.

Os estudos compilados indicam, porém, que a polimixina B inalada pode causar broncoconstrição e funcionar como agente de provocação brônquica em pessoas com asma ou bronquite crônica, o que é um sinal de cautela para qualquer uso por via inalatória.

## Conclusão e Próximos Passos

**Decisão: Hold**

**Justificativa:**
Não há ensaios clínicos nem estudo que avalie diretamente o benefício da polimixina B na bronquite; a literatura é indireta e o achado mais consistente é o risco de broncoconstrição por via inalatória.

**Para prosseguir, é necessário:**
- Dados do mecanismo de ação (por exemplo, via DrugBank)
- Bula da ANVISA com advertências e contraindicações
- Estudos clínicos que avaliem diretamente a bronquite, separando infecção bacteriana por Gram-negativos multirresistentes de bronquite em geral
- Avaliação da via de administração e da segurança respiratória em caso de uso inalatório

<!-- review:begin log -->

## Registro de verificação

Abaixo, o registro de verificação desta página. A frase que dizia não haver dados sobre o mecanismo de ação foi substituída por um trecho da bula oficial ou da base de dados citada (com tradução não oficial); as previsões do modelo, os níveis de evidência e as conclusões não foram reescritos.

| Data da verificação | Item | Ação | Fonte |
|------|------|------|------|
| 2026-12-21 | Frase “não há dados sobre o mecanismo de ação” substituída por trecho da bula dos EUA | Frase sobre a falta de dados do mecanismo de ação substituída por um trecho com fonte | [DailyMed: Polymyxin B (polymyxin b sulfate) prescribing information, Hikma Pharmaceuticals USA Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=18daf0d1-b6f5-46f4-ab2f-01a594f3959c) |

<!-- review:end log -->

## Aviso de isenção de responsabilidade

Este conteúdo é apenas para fins de pesquisa e não constitui aconselhamento médico.
É necessária validação clínica antes de qualquer aplicação clínica.

---


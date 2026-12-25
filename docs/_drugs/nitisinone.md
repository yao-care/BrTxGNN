---
layout: default
title: Nitisinone
parent: Apenas Predição do Modelo (L5)
nav_order: 472
evidence_level: L5
indication_count: 10
last_modified_at: 2026-11-24
description: "Nitisinone: nova indicação prevista, Acidose tubular renal (renal tubular acidosis) (nível de evidência L5). Indicação original: Outros produtos para o trato alimentar e metabolismo"
monitor_inn: "nitisinone"
predicted_indications: ["renal tubular acidosis", "galactosemia", "serpinopathy with toxic serpin polymerization", "C1 inhibitor deficiency", "glycogen storage disease", "adult polyglucosan body disease", "glycogen storage disease due to glucose-6-phosphatase deficiency", "Griscelli syndrome", "granulomatous disease, chronic, X-linked", "ermine phenotype"]
---

# Nitisinone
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

## Nitisinona: De produtos para o trato alimentar e metabolismo à acidose tubular renal
{: .text-alpha }

## Resumo em Uma Frase

Nitisinona (ORFADIN) foi originalmente registrada na ANVISA na categoria "outros produtos para o trato alimentar e metabolismo". Na prática, é usada na tirosinemia hereditária tipo 1.
O modelo TxGNN prevê que pode ser eficaz para **acidose tubular renal (renal tubular acidosis)**, mas **não há ensaios clínicos nem publicações** que apoiem esta direção; trata-se apenas de uma previsão computacional.

## Visão Geral Rápida

| Item | Conteúdo |
|------|------|
| Indicação Original | Outros produtos para o trato alimentar e metabolismo |
| Nova Indicação Prevista | Acidose tubular renal (renal tubular acidosis) |
| Pontuação de Previsão TxGNN | 0,9996 |
| Nível de Evidência | L5 |
| Situação no Mercado Brasileiro | Comercializado (registros ativos: 3 de 4) |
| Número de Registros | 4 (ativos: 3) |
| Decisão Recomendada | Hold |

## Por que Esta Previsão é Razoável?

Segundo a seção “Mechanism of Action” da bula aprovada pela FDA dos EUA (Prescribing Information) para Nitisinone (tradução não oficial): “A nitisinona é um inibidor competitivo da 4-hidroxifenilpiruvato dioxigenase, uma enzima situada a montante da fumarilacetoacetato hidrolase (FAH) na via catabólica da tirosina. Ao inibir o catabolismo normal da tirosina em pacientes com HT-1, a nitisinona impede o acúmulo dos intermediários catabólicos maleilacetoacetato e fumarilacetoacetato.” Texto original em inglês: "Nitisinone is a competitive inhibitor of 4-hydroxyphenyl-pyruvate dioxygenase, an enzyme upstream of fumarylacetoacetate hydrolase (FAH) in the tyrosine catabolic pathway. By inhibiting the normal catabolism of tyrosine in patients with HT-1, nitisinone prevents the accumulation of the catabolic intermediates maleylacetoacetate and fumarylacetoacetate." ([DailyMed: Nityr (nitisinone) prescribing information, Cycle Pharmaceuticals Ltd.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=00fd1905-27e4-420e-8dc5-a69e4ddc1526), versão de 2026-10-21; acessado em 2026-11-19). Segundo informações conhecidas, a nitisinona inibe a enzima 4-hidroxifenilpiruvato dioxigenase (HPPD) e é usada na tirosinemia hereditária tipo 1, doença em que metabólitos tóxicos (como a succinilacetona) podem causar tubulopatia proximal do tipo Fanconi.

A relação com a acidose tubular renal seria apenas indireta: ao reduzir a toxicidade tubular nessa doença de base, o fármaco poderia atenuar a disfunção dos túbulos renais. Não há evidência clínica ou da literatura que sustente essa ligação.

A pontuação alta do TxGNN (0,9996) vem do modelo TxGNN (deep learning) e pode refletir semelhanças que o modelo aprendeu entre doenças relacionadas, não evidência biológica, portanto não deve ser interpretada como prova de eficácia.

## Informações de Comercialização no Brasil

<!-- licenses:begin -->

| Registro | Produto | Empresa detentora | Situação |
|------|------|------|------|
| 138400002 | ORFADIN | INNOVATIVE MEDICINES BRASIL SP DISTRIBUICAO DE MED | Ativo |
| 138400003 | ORFADIN | INNOVATIVE MEDICINES BRASIL SP DISTRIBUICAO DE MED | Ativo |
| 175360002 | NITIKABS | PHARMEDIC PHARMACEUTICALS, IMPORTACAO, EXPORTACAO, | Ativo |
| 175360001 | NITIKABS | PHARMEDIC PHARMACEUTICALS IMPORTAÇÃO, DISTRIBUIÇÃO | Cancelado |

<!-- licenses:end -->

<!-- review:begin br-lf-20261225-nitisinone-1 -->

## Resumo dos fatos dos registros no Brasil

Esta tabela é gerada pelo programa a partir dos dados abertos de medicamentos da ANVISA usados neste relatório. Os dados de Nitisinone têm 4 registros: 3 vigente(s) e 1 cancelado(s). Os números da tabela contam apenas os registros vigentes, e o texto da coluna de itens é transcrito da ANVISA, sem tradução.

| Categoria | Item (como consta na ANVISA) | Registros vigentes |
|------|------|------|
| Classe terapêutica | OUTROS PRODUTOS PARA O TRATO ALIMENTAR E METABOLISMO | 2 |
| Classe terapêutica | NITISINONA | 1 |
| Categoria regulatória | Novo | 3 |
| Composição | Monofármaco | 3 |
| Empresa detentora | 21810980000168 - INNOVATIVE MEDICINES BRASIL SP DISTRIBUICAO DE MEDICAMENTOS LTD | 2 |
| Empresa detentora | 07453785000369 - PHARMEDIC PHARMACEUTICALS, IMPORTACAO, EXPORTACAO, DISTRIBUICAO | 1 |

Fonte: dados abertos de medicamentos da ANVISA, conforme os dados usados neste relatório; contagem sobre 3 registros vigentes. O programa recalcula esta tabela sempre que os dados de registro mudam. Consultado em 2026-12-25.

<!-- review:end br-lf-20261225-nitisinone-1 -->

## Considerações de Segurança

- **Contraindicações segundo o grafo de conhecimento** (relações fármaco-doença do grafo PrimeKG, não texto de bula): doença renal, piureter, trombocitopenia, leucopenia, hipofosfatemia e tirosinemia. A presença de "tirosinemia" nessa lista contrasta com o uso conhecido do fármaco e deve ser verificada.
- **Interações medicamentosas**: foram identificadas 201 interações. Entre as 20 listadas, a maioria é de gravidade moderada, por exemplo: abametapir (tópico), abiraterona, isotretinoína, nifedipino, ibuprofeno, aldesleucina, pioglitazona, amiodarona, anlodipino, amobarbital, apalutamida, aprepitanto, atazanavir, avatrombopague, baricitinibe, dexametasona, bexaroteno, bicalutamida e gengibre. A interação com armodafinila é de gravidade leve.

Para advertências e contraindicações da bula, consulte a bula aprovada, pois esses dados não estavam disponíveis.

## Conclusão e Próximos Passos

**Decisão: Hold**

**Justificativa:**
- A previsão se baseia apenas no modelo (L5), sem ensaios clínicos ou literatura, e o mecanismo proposto é indireto.

<!-- review:begin br-lic-20261031-nitisinone-1 -->

> **Correção de verificação (2026-10-31)**: Texto original: “A previsão se baseia apenas no modelo (L5), sem ensaios clínicos ou literatura, e o mecanismo proposto é indireto. Além disso, no Brasil só há registros cancelados.” Removido: a afirmação de que os registros estariam cancelados, vencidos ou inválidos não correspondia aos dados de registro (dados abertos de medicamentos da ANVISA, em 2026-10-31). Os números atualizados de registros estão no resumo rápido e nas informações de comercialização. Fonte: [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv).

<!-- review:end br-lic-20261031-nitisinone-1 -->

**Para prosseguir, é necessário:**
- Obter os dados do mecanismo de ação (MOA) por meio do DrugBank.
- Baixar e analisar a bula da ANVISA para a triagem de segurança, hoje bloqueante.
- Realizar revisão sistemática da literatura sobre nitisinona e tubulopatia renal/acidose tubular.
- Avaliar estudos pré-clínicos que testem a hipótese de proteção tubular.
- Esclarecer a situação regulatória atual e a disponibilidade do produto no país.

<!-- review:begin br-lic-20261031-nitisinone-2 -->

> **Correção de verificação (2026-10-31)**: Texto original: “Esclarecer a situação regulatória atual (registros cancelados) e a disponibilidade do produto no país.” Removido: a afirmação de que os registros estariam cancelados, vencidos ou inválidos não correspondia aos dados de registro (dados abertos de medicamentos da ANVISA, em 2026-10-31). Os números atualizados de registros estão no resumo rápido e nas informações de comercialização. Fonte: [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv).

<!-- review:end br-lic-20261031-nitisinone-2 -->

---

**Outras previsões do modelo (todas com decisão Hold):**

| Posição | Doença prevista | Pontuação TxGNN | Nível de Evidência | Comentário |
|------|------|------|------|------|
| 2 | Galactosemia | 0,9995 | L5 | Apenas três revisões gerais sobre doenças hepáticas pediátricas; sobreposição de diagnóstico diferencial, sem racional terapêutico |
| 3 | Serpinopatia com polimerização tóxica de serpina | 0,9990 | L5 | Sem ligação mecanística clara |
| 4 | Deficiência de inibidor de C1 | 0,9990 | L5 | Sem ligação mecanística plausível |
| 5 | Doença de depósito de glicogênio | 0,9989 | L5 | Apenas uma revisão geral; sem evidência de efeito terapêutico |
| 6 | Doença do corpúsculo de poliglucosano do adulto | 0,9988 | L5 | Sem ligação mecanística evidente |
| 7 | Doença de depósito de glicogênio por deficiência de glicose-6-fosfatase | 0,9987 | L5 | Ligação apenas pela categoria geral de doenças metabólicas hepatorrenais |
| 8 | Síndrome de Griscelli | 0,9987 | L5 | Ligação tênue pela via da tirosina/melanina; a nitisinona eleva a tirosina e não corrige o defeito |
| 9 | Doença granulomatosa crônica ligada ao X | 0,9987 | L5 | Sem relação mecanística conhecida |
| 10 | Fenótipo ermine | 0,9987 | L5 | Ligação especulativa pela via tirosina/melanina |

<!-- review:begin log -->

## Registro de verificação

Abaixo está o registro de verificação desta página: afirmações conferidas com os dados oficiais de registro (dados abertos de medicamentos da ANVISA). As correções se limitam a fatos básicos; as previsões do modelo, os níveis de evidência e as conclusões não foram reescritos. A frase que dizia não haver dados sobre o mecanismo de ação foi substituída por um trecho da bula oficial ou da base de dados citada (com tradução não oficial).

| Data da verificação | Item | Ação | Fonte |
|------|------|------|------|
| 2026-10-31 | Removido: “Além disso, no Brasil só há registros cancelados” | Corrigido (revisado em 2026-11-24; versão anterior guardada no registro) | [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-10-31 | Removido: “(registros cancelados)” | Corrigido (revisado em 2026-11-24; versão anterior guardada no registro) | [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-11-19 | Frase “não há dados sobre o mecanismo de ação” substituída por trecho da bula dos EUA | Frase sobre a falta de dados do mecanismo de ação substituída por um trecho com fonte | [DailyMed: Nityr (nitisinone) prescribing information, Cycle Pharmaceuticals Ltd.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=00fd1905-27e4-420e-8dc5-a69e4ddc1526) |
| 2026-12-25 | Resumo dos fatos dos registros da ANVISA no Brasil (contagem sobre 3 registros vigentes) | Seção com fontes acrescentada | [ANVISA — dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |

<!-- review:end log -->

## Aviso de isenção de responsabilidade

Este conteúdo é apenas para fins de pesquisa e não constitui aconselhamento médico.
É necessária validação clínica antes de qualquer aplicação clínica.

---


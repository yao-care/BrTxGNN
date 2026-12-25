---
layout: default
title: Nitrofurantoína
parent: Apenas Predição do Modelo (L5)
nav_order: 666
evidence_level: L5
indication_count: 10
drugbank_id: DB00698
monitor_inn: "Nitrofurantoin"
predicted_indications: ["rheumatoid arthritis", "autosomal dominant familial hematuria-retinal arteriolar tortuosity-contractures syndrome", "brain small vessel disease 1 with or without ocular anomalies", "diabetic nephropathy", "brachydactyly-syndactyly syndrome", "colobomatous microphthalmia-rhizomelic dysplasia syndrome", "sclerosing cholangitis", "methemoglobinemia, alpha type", "gout", "methemoglobinemia"]
last_modified_at: 2026-12-23
description: "Nitrofurantoína: nova indicação prevista, Artrite reumatoide (rheumatoid arthritis) (nível de evidência L5). No Brasil, registros na ANVISA: 11 (ativos: 3)"
---

# Nitrofurantoína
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

## Nitrofurantoína: Artrite reumatoide (rheumatoid arthritis)
{: .text-alpha }

## Resumo em Uma Frase

Nitrofurantoína é um antibacteriano usado no trato urinário e comercializado no Brasil.
O modelo TxGNN prevê que poderia ser eficaz para **Artrite reumatoide (rheumatoid arthritis)**, mas não há ensaios clínicos registrados e a literatura recuperada (**9 publicações**) não demonstra benefício terapêutico; os achados apontam sobretudo para sinais de segurança.

## Visão Geral Rápida

| Item | Conteúdo |
|------|------|
| Indicação Original | Não consta nos dados locais |
| Nova Indicação Prevista | Artrite reumatoide (rheumatoid arthritis) |
| Pontuação de Previsão TxGNN | 0.9989 |
| Nível de Evidência | L5 |
| Situação no Mercado Brasileiro | Comercializado (registros ativos: 3 de 11) |
| Número de Registros | 11 (ativos: 3) |
| Decisão Recomendada | Hold |

## Por que Esta Previsão é Razoável?

Segundo as seções “Mechanism of Action” e “Microbiology” da bula aprovada pela FDA dos EUA (Prescribing Information) para Nitrofurantoína (tradução não oficial): “A nitrofurantoína é um medicamento antibacteriano. […] A nitrofurantoína é reduzida por uma ampla gama de enzimas, incluindo flavoproteínas bacterianas, a intermediários reativos que são danosos a macromoléculas como DNA e proteínas.” Texto original em inglês: "Nitrofurantoin is an antibacterial drug. […] Nitrofurantoin is reduced by a wide range of enzymes including bacterial flavoproteins to reactive intermediates which are damaging to macromolecules such as DNA and proteins." ([DailyMed: nitrofurantoin prescribing information, Somerset Therapeutics, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=dd99ba40-edff-47c3-9ee4-7e5b7774e5b5), versão de 2026-01-22; acessado em 2026-12-21). Sabe-se que a nitrofurantoína é um antibacteriano cujos intermediários nitro reativos danificam o DNA e proteínas ribossomais das bactérias.

Não há um mecanismo terapêutico plausível que ligue esse efeito antibacteriano à artrite reumatoide, uma doença autoimune inflamatória crônica. A pontuação alta do modelo (0,9989) não é sustentada por evidência clínica de benefício.

Os estudos recuperados mostram a nitrofurantoína como causa de eventos adversos (fibrose pulmonar, doença pulmonar intersticial induzida por fármacos), além de uma interação prejudicial com o metotrexato, tratamento padrão da artrite reumatoide. Uma série de casos autocontrolada associou o uso de antibióticos a surtos de artrite reumatoide. O sinal, portanto, aponta para possível dano, não para benefício.

## Evidências de Ensaios Clínicos

Atualmente não há ensaios clínicos relacionados registrados.

## Evidências da Literatura

Nenhuma das publicações avalia a nitrofurantoína como tratamento da artrite reumatoide. As mais relevantes estão listadas abaixo.

| PMID | Ano | Tipo | Periódico | Principais Achados |
|------|-----|------|------|---------|
| [31222078](https://pubmed.ncbi.nlm.nih.gov/31222078/) | 2019 | Coorte (série de casos autocontrolada) | Scientific Reports | Analisou a associação entre uso de antibióticos e surtos de artrite reumatoide em uma coorte britânica de 31.992 pacientes recém-diagnosticados |
| [35145797](https://pubmed.ncbi.nlm.nih.gov/35145797/) | 2022 | Relato de caso | Cureus | Paciente de 94 anos com artrite reumatoide em uso de metotrexato desenvolveu fibrose pulmonar irreversível após receber nitrofurantoína |
| [15195196](https://pubmed.ncbi.nlm.nih.gov/15195196/) | 2004 | Revisão | Saudi Medical Journal | Revisão da fibrose pulmonar induzida por fármacos, citando a nitrofurantoína entre as causas; a artrite reumatoide é citada como doença predisponente |
| [25362778](https://pubmed.ncbi.nlm.nih.gov/25362778/) | 2014 | Revisão | La Revue du Praticien | Doenças pulmonares intersticiais induzidas por fármacos, incluindo a nitrofurantoína |
| [3335140](https://pubmed.ncbi.nlm.nih.gov/3335140/) | 1988 | Coorte | Chest | Mau prognóstico em pacientes com artrite reumatoide internados por fibrose pulmonar intersticial; sem relação com o fármaco |
| [41635325](https://pubmed.ncbi.nlm.nih.gov/41635325/) | 2026 | Relato de caso | Cureus | Hepatite autoimune versus lesão hepática induzida por fármacos; a nitrofurantoína é citada como causa a excluir |

## Informações de Comercialização no Brasil

<!-- licenses:begin -->

| Registro | Produto | Empresa detentora | Situação |
|------|------|------|------|
| 103700443 | NITROFEN | LABORATÓRIO TEUTO BRASILEIRO S/A | Ativo |
| 103700579 | NITROFURANTOINA | LABORATÓRIO TEUTO BRASILEIRO S/A | Ativo |
| 178170787 | MACRODANTINA | COSMED INDUSTRIA DE COSMETICOS E MEDICAMENTOS S.A. | Ativo |
| 100930062 | MACRODANTINA | MANTECORP INDÚSTRIA QUÍMICA E FARMACÊUTICA S.A. | Cancelado |
| 101180142 | HANTINA | APSEN FARMACEUTICA S/A | Cancelado |
| 102350235 | UROPAC | EMS S/A | Cancelado |
| 106460169 | SOLUCAO DE NAFAZOLINA COMPOSTA BERGAMO | LABORATORIO QUIMICO FARMACEUTICO BERGAMO LTDA | Cancelado |
| 108580075 | UROGEN | PRODOTTI LABORATÓRIO FARMACÊUTICO LTDA. | Cancelado |
| 121100291 | NITROFURANTOINA | PFIZER BRASIL LTDA | Cancelado |
| 121100292 | TROFURIM | PFIZER BRASIL LTDA | Cancelado |
| 172870486 | MACRODANTINA | HYPERA S.A. | Cancelado |

<!-- licenses:end -->

Há também registros cancelados, não listados aqui, de modo que a tabela apresenta apenas os registros válidos.

<!-- review:begin br-lf-20261225-nitrofurantoína-1 -->

## Resumo dos fatos dos registros no Brasil

Esta tabela é gerada pelo programa a partir dos dados abertos de medicamentos da ANVISA usados neste relatório. Os dados de Nitrofurantoína têm 11 registros: 3 vigente(s) e 8 cancelado(s). Os números da tabela contam apenas os registros vigentes, e o texto da coluna de itens é transcrito da ANVISA, sem tradução.

| Categoria | Item (como consta na ANVISA) | Registros vigentes |
|------|------|------|
| Classe terapêutica | NITROFURANICOS | 3 |
| Categoria regulatória | Similar | 1 |
| Categoria regulatória | Genérico | 1 |
| Categoria regulatória | Novo | 1 |
| Composição | Monofármaco | 3 |
| Empresa detentora | 17159229000176 - LABORATÓRIO TEUTO BRASILEIRO S/A | 2 |
| Empresa detentora | 61082426000207 - COSMED INDUSTRIA DE COSMETICOS E MEDICAMENTOS S.A. | 1 |

Fonte: dados abertos de medicamentos da ANVISA, conforme os dados usados neste relatório; contagem sobre 3 registros vigentes. O programa recalcula esta tabela sempre que os dados de registro mudam. Consultado em 2026-12-25.

<!-- review:end br-lf-20261225-nitrofurantoína-1 -->

## Considerações de Segurança

Os dados compilados não trazem advertências, contraindicações ou interações medicamentosas registradas. Consulte a bula para informações de segurança.

Sinais de segurança identificados na literatura recuperada: fibrose pulmonar e doença pulmonar intersticial induzidas por fármacos, interação com o metotrexato resultando em fibrose pulmonar irreversível e possível lesão hepática induzida por fármacos.

## Conclusão e Próximos Passos

**Decisão: Hold**

**Justificativa:**
Não há ensaios clínicos nem estudos que avaliem diretamente a nitrofurantoína no tratamento da artrite reumatoide. A literatura indica principalmente riscos, incluindo toxicidade pulmonar e uma interação desfavorável com o metotrexato. O nível de evidência é L5.

**Para prosseguir, é necessário:**
- Dados de mecanismo de ação e uma hipótese biológica plausível para a artrite reumatoide
- Estudos pré-clínicos que sustentem algum benefício antes de qualquer avaliação clínica
- Informações de segurança da bula (advertências e contraindicações), ainda pendentes nos dados compilados
- Avaliação específica do risco de toxicidade pulmonar e hepática em pacientes com artrite reumatoide, especialmente em uso de metotrexato

<!-- review:begin log -->

## Registro de verificação

Abaixo está o registro de verificação desta página: afirmações conferidas com os dados oficiais de registro (dados abertos de medicamentos da ANVISA). As correções se limitam a fatos básicos; as previsões do modelo, os níveis de evidência e as conclusões não foram reescritos. A frase que dizia não haver dados sobre o mecanismo de ação foi substituída por um trecho da bula oficial ou da base de dados citada (com tradução não oficial).

| Data da verificação | Item | Ação | Fonte |
|------|------|------|------|
| 2026-12-21 | Frase “não há dados sobre o mecanismo de ação” substituída por trecho da bula dos EUA | Frase sobre a falta de dados do mecanismo de ação substituída por um trecho com fonte | [DailyMed: nitrofurantoin prescribing information, Somerset Therapeutics, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=dd99ba40-edff-47c3-9ee4-7e5b7774e5b5) |
| 2026-12-25 | Resumo dos fatos dos registros da ANVISA no Brasil (contagem sobre 3 registros vigentes) | Seção com fontes acrescentada | [ANVISA — dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |

<!-- review:end log -->

## Aviso de isenção de responsabilidade

Este conteúdo é apenas para fins de pesquisa e não constitui aconselhamento médico.
É necessária validação clínica antes de qualquer aplicação clínica.

---


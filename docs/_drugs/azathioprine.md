---
layout: default
title: Azathioprine
parent: Apenas Predição do Modelo (L5)
nav_order: 98
evidence_level: L5
indication_count: 7
last_modified_at: 2026-11-24
monitor_inn: "AZATHIOPRINE"
predicted_indications: ["colobomatous microphthalmia-rhizomelic dysplasia syndrome", "brachydactyly-syndactyly syndrome", "WHIM syndrome", "granulomatous disease, chronic, autosomal recessive, 5", "osteoarthritis", "granulomatous disease with defect in neutrophil chemotaxis", "acromesomelic dysplasia, Hunter-Thompson type"]
description: "Azathioprine: nova indicação prevista, Colobomatous microphthalmia-rhizomelic dysplasia syndrome (nível de evidência L5). Indicação original: IMUNODEPRESSOR"
---

# Azathioprine
{: .fs-9 }

Nível de evidência: **L5** | Indicações previstas: **7** 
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

## Azathioprine: Colobomatous microphthalmia-rhizomelic dysplasia syndrome
{: .text-alpha }

## Resumo em Uma Frase

Azatioprina é um imunossupressor análogo da purina, registrado na ANVISA como imunodepressor e imunomodulador.
O modelo TxGNN prevê que pode ser eficaz para **Doença Inflamatória Intestinal (Inflammatory Bowel Disease)**, com **25 ensaios clínicos** e **20 publicações** apoiando esta direção.
Atenção: as duas primeiras previsões do modelo (síndromes congênitas raras) não têm nenhuma evidência.

## Visão Geral Rápida

| Item | Conteúdo |
|------|------|
| Indicação Original | IMUNODEPRESSOR; ANTIMETABOLICOS ANALOGOS DA PURINA; IMUNOMODULADOR |
| Nova Indicação Prevista | Colobomatous microphthalmia-rhizomelic dysplasia syndrome |
| Pontuação de Previsão TxGNN | 1.0000 |
| Nível de Evidência | L5 |
| Situação no Mercado Brasileiro | Comercializado (registros ativos: 5 de 14) |
| Número de Registros | 14 (ativos: 5) |
| Decisão Recomendada | Proceed with Guardrails |

**Observação sobre a ordem das previsões:** as previsões de maior pontuação (síndrome de microftalmia colobomatosa com displasia rizomélica, síndrome de braquidactilia-sindactilia e síndrome WHIM) não têm ensaios clínicos nem literatura, e não há racional mecanístico plausível. As pontuações vêm do modelo TxGNN (deep learning) e podem refletir semelhanças que o modelo aprendeu entre doenças relacionadas, não evidência biológica.

## Por que Esta Previsão é Razoável?

Segundo o ChEMBL (EMBL-EBI), o mecanismo de ação registrado para Azathioprine é (tradução não oficial): “Inibidor da amidofosforribosiltransferase; inibidor do DNA”. Texto original em inglês: "Amidophosphoribosyltransferase inhibitor; DNA inhibitor" ([ChEMBL CHEMBL1542 (azathioprine): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1542), CC BY-SA 3.0; acessado em 2026-11-19). Segundo informações conhecidas, a azatioprina é um pró-fármaco da 6-mercaptopurina. Seus metabólitos nucleotídicos (6-TGN) inibem a síntese de purinas e induzem apoptose de linfócitos T ativados (via inibição de Rac1), o que reduz a resposta imune da mucosa intestinal.

A indicação original (imunossupressão e antimetabólito análogo da purina) se relaciona diretamente com a DII, uma doença inflamatória crônica mediada por mecanismos imunes. A azatioprina é um imunomodulador consolidado para manutenção da remissão na doença de Crohn e na colite ulcerativa, com revisões Cochrane que sustentam o uso na colite ulcerativa.

Na prática, trata-se de uma indicação já estabelecida e não de um reposicionamento propriamente dito.

## Evidências de Ensaios Clínicos

Dos ensaios identificados para DII e colite ulcerativa, estes são os mais relevantes (com a azatioprina como braço ou foco direto):

| Número do Ensaio | Fase | Status | Participantes | Principais Achados |
|---------|------|------|------|---------|
| [NCT00537316](https://clinicaltrials.gov/study/NCT00537316) | Phase 3 | Encerrado precocemente | 242 | Infliximabe em monoterapia ou com azatioprina vs. azatioprina em monoterapia na colite ulcerativa moderada a grave |
| [NCT00976690](https://clinicaltrials.gov/study/NCT00976690) | Phase 3 | Concluído | 83 | Azatioprina vs. mesalazina na prevenção de recorrência pós-operatória na doença de Crohn |
| [NCT00098111](https://clinicaltrials.gov/study/NCT00098111) | Phase 3 | Encerrado precocemente | 31 | Estudo de dose de azatioprina (Imuran) na doença de Crohn ativa |
| [NCT03101800](https://clinicaltrials.gov/study/NCT03101800) | Phase 3 | Desconhecido | 84 | Azatioprina em baixa dose com alopurinol vs. azatioprina em monoterapia na colite ulcerativa |
| [NCT00984568](https://clinicaltrials.gov/study/NCT00984568) | Phase 3 | Encerrado precocemente | 28 | Terapia convencional escalonada (com azatioprina) vs. infliximabe na colite ulcerativa; amostra pequena |
| [NCT02177071](https://clinicaltrials.gov/study/NCT02177071) | Phase 4 | Concluído | 211 | Infliximabe + antimetabólitos vs. cada um isolado na doença de Crohn em remissão sustentada |
| [NCT02425852](https://clinicaltrials.gov/study/NCT02425852) | Phase 4 | Concluído | 65 | Azatioprina + infliximabe precoce vs. corticoide + azatioprina na colite aguda grave |
| [NCT00546546](https://clinicaltrials.gov/study/NCT00546546) | Phase 4 | Concluído | 120 | Imunossupressores precoces vs. estratégia convencional nos três primeiros anos da doença de Crohn |
| [NCT02247258](https://clinicaltrials.gov/study/NCT02247258) | Phase 2 | Encerrado precocemente | 63 | Azatioprina sistemática vs. guiada por endoscopia na recorrência pós-operatória da doença de Crohn ileal |
| [NCT07235904](https://clinicaltrials.gov/study/NCT07235904) | Phase 4 | Recrutando | 300 | Mirikizumabe "top-down" vs. tratamento padrão com azatioprina na colite ulcerativa recém-diagnosticada |

## Evidências da Literatura

| PMID | Ano | Tipo | Periódico | Principais Achados |
|------|-----|------|------|---------|
| [39586616](https://pubmed.ncbi.nlm.nih.gov/39586616/) | 2025 | RCT | Gut | Estudo ACTIVE: infliximabe + azatioprina vs. azatioprina isolada na colite ulcerativa aguda grave responsiva a corticoide intravenoso |
| [40013523](https://pubmed.ncbi.nlm.nih.gov/40013523/) | 2025 | Revisão sistemática (Cochrane) | Cochrane Database Syst Rev | Azatioprina e 6-mercaptopurina na manutenção da remissão da colite ulcerativa (atualização) |
| [27192092](https://pubmed.ncbi.nlm.nih.gov/27192092/) | 2016 | Revisão sistemática (Cochrane) | Cochrane Database Syst Rev | Versão anterior da mesma revisão; a eficácia era considerada controversa |
| [19392869](https://pubmed.ncbi.nlm.nih.gov/19392869/) | 2009 | Meta-análise | Aliment Pharmacol Ther | Eficácia de azatioprina e mercaptopurina na colite ulcerativa |
| [29293971](https://pubmed.ncbi.nlm.nih.gov/29293971/) | 2018 | Revisão | J Crohns Colitis | Tiopurinas na DII: panorama atual e perspectivas |
| [16048561](https://pubmed.ncbi.nlm.nih.gov/16048561/) | 2005 | Revisão | J Gastroenterol Hepatol | Farmacogenética e monitoramento de metabólitos de azatioprina e 6-MP |
| [19072367](https://pubmed.ncbi.nlm.nih.gov/19072367/) | 2008 | Revisão | Expert Rev Gastroenterol Hepatol | Mecanismos moleculares e implicações clínicas da azatioprina na DII |
| [15177535](https://pubmed.ncbi.nlm.nih.gov/15177535/) | 2004 | Revisão | Gastroenterol Clin North Am | Eficácia clínica e toxicidade de azatioprina e 6-MP na DII |
| [37586320](https://pubmed.ncbi.nlm.nih.gov/37586320/) | 2023 | Pré-clínico/mecanístico | Cell Rep Med | Bactérias comensais (Blautia wexlerae) reduzem a biodisponibilidade da 6-MP e favorecem falha terapêutica |
| [32799195](https://pubmed.ncbi.nlm.nih.gov/32799195/) | 2020 | Revisão | Digestion | Neoplasias malignas na DII |

<!-- review:begin br-lt-20261225-azathioprine-1 -->

## Ensaios clínicos registrados no Brasil

Esta tabela lista os ensaios clínicos intervencionais registrados no ClinicalTrials.gov que indicam Azathioprine como intervenção estudada e que têm pelo menos um centro de pesquisa no Brasil. Ela não é a mesma coisa que a seção “Evidências de Ensaios Clínicos” desta página: aquela seção trata dos ensaios das indicações previstas pelo modelo, sem filtro de país, enquanto esta tabela responde se o medicamento tem ensaios registrados no Brasil. Os títulos dos ensaios e os nomes dos centros são transcritos do registro e não foram traduzidos. O registro de um ensaio não é evidência de que o medicamento funcione para aquela indicação e não altera o nível de evidência nem a recomendação desta página.

| Número de registro | Título do ensaio | Fase | Situação | Participantes | Centro de pesquisa no Brasil | Período |
|------|------|------|------|------|------|------|
| [NCT00377637](https://clinicaltrials.gov/study/NCT00377637) | A Study of Mycophenolate Mofetil (CellCept) in Management of Patients With Lupus Nephritis. | Phase 3 | Completed | 370 | Rio de Janeiro · São Paulo · Sorocaba | 2005-07 – 2010-03 |
| [NCT00741338](https://clinicaltrials.gov/study/NCT00741338) | Immune Tolerance Study With Aldurazyme® (Laronidase) | Phase 1/2 | Completed | 7 | HCPA | 2008-09 – 2012-09 |

Fonte: ClinicalTrials.gov (filtro AREA[LocationCountry]Brazil AND AREA[StudyType]INTERVENTIONAL); 2 registros encontrados, 2 exibidos, em ordem de fase e número de participantes. Consultado em 2026-12-25.

<!-- review:end br-lt-20261225-azathioprine-1 -->

## Informações de Comercialização no Brasil

Há 5 registros válidos de 14 no total; o medicamento está comercializado no Brasil.

<!-- licenses:begin -->

| Registro | Produto | Empresa detentora | Situação |
|------|------|------|------|
| 100630306 | AZATIOPRINA | INSTITUTO BIOCHIMICO INDÚSTRIA FARMACÊUTICA LTDA | Ativo |
| 102980090 | IMUNEN | CRISTÁLIA PRODUTOS QUÍMICOS FARMACÊUTICOS LTDA. | Ativo |
| 105830003 | IMUSSUPREX | GERMED FARMACEUTICA LTDA | Ativo |
| 110390107 | FURP-AZATIOPRINA | FUNDAÇÃO PARA O REMÉDIO POPULAR - FURP | Ativo |
| 137640128 | IMURAN | ASPEN PHARMA INDÚSTRIA FARMACÊUTICA LTDA | Ativo |
| 100250071 | IMURAN | GLAXO WELLCOME S/A | Cancelado |
| 101070186 | IMURAN | GLAXOSMITHKLINE BRASIL LTDA | Cancelado |
| 104080056 | AZATON | ROYTON QUÍMICA FARMACÊUTICA LTDA | Cancelado |
| 104650157 | NEOPLASTIN | LABORATÓRIO NEO QUÍMICA COMÉRCIO E INDÚSTRIA LTDA | Cancelado |
| 104971210 | SUPRESSAN | UNIÃO QUÍMICA FARMACÊUTICA NACIONAL S/A | Cancelado |
| 107140126 | PRIMATION | SANVAL COMERCIO E INDUSTRIA LTDA | Cancelado |
| 108580144 | PRODOZATI | PRODOTTI LABORATÓRIO FARMACÊUTICO LTDA. | Cancelado |
| 120190073 | SUPREMUNE | GREENPHARMA QUÍMICA E FARMACÊUTICA LTDA | Cancelado |
| 126030033 | ASEROPRIN | ÍTACA LABORATÓRIOS LTDA | Cancelado |

<!-- licenses:end -->

<!-- review:begin br-lf-20261225-azathioprine-1 -->

## Resumo dos fatos dos registros no Brasil

Esta tabela é gerada pelo programa a partir dos dados abertos de medicamentos da ANVISA usados neste relatório. Os dados de Azathioprine têm 14 registros: 5 vigente(s) e 9 cancelado(s). Os números da tabela contam apenas os registros vigentes, e o texto da coluna de itens é transcrito da ANVISA, sem tradução.

| Categoria | Item (como consta na ANVISA) | Registros vigentes |
|------|------|------|
| Classe terapêutica | IMUNODEPRESSOR | 2 |
| Classe terapêutica | ANTIMETABOLICOS ANALOGOS DA PURINA | 2 |
| Classe terapêutica | IMUNOMODULADOR | 1 |
| Categoria regulatória | Similar | 3 |
| Categoria regulatória | Genérico | 1 |
| Categoria regulatória | Novo | 1 |
| Composição | Monofármaco | 5 |
| Empresa detentora | 33258401000103 - INSTITUTO BIOCHIMICO INDÚSTRIA FARMACÊUTICA LTDA | 1 |
| Empresa detentora | 44734671000151 - CRISTÁLIA PRODUTOS QUÍMICOS FARMACÊUTICOS LTDA. | 1 |
| Empresa detentora | 45992062000165 - GERMED FARMACEUTICA LTDA | 1 |
| Empresa detentora | 43640754000119 - FUNDAÇÃO PARA O REMÉDIO POPULAR - FURP | 1 |
| Empresa detentora | 02433631000120 - ASPEN PHARMA INDÚSTRIA FARMACÊUTICA LTDA | 1 |

Fonte: dados abertos de medicamentos da ANVISA, conforme os dados usados neste relatório; contagem sobre 5 registros vigentes. O programa recalcula esta tabela sempre que os dados de registro mudam. Consultado em 2026-12-25.

<!-- review:end br-lf-20261225-azathioprine-1 -->

## Considerações de Segurança

- **Contraindicações (associações no grafo de conhecimento, não texto de bula):** pancreatite, trombocitopenia, anemia (incluindo macrocítica), insuficiência renal, infecções (incluindo fúngicas e dermatofitose), linfomas (incluindo linfoma primário do SNC, linfossarcoma e linfoma hepatoesplênico de células T), trombose da veia hepática e síndrome de Budd-Chiari.
- **Riscos a vigiar:** mielossupressão, hepatotoxicidade, infecções e neoplasias (linfoma, câncer de pele). A genotipagem de TPMT/NUDT15 e o monitoramento de metabólitos são recomendados.
- **Interações medicamentosas** (100 interações registradas; principais):
  - **Moderadas:** mesalazina, balsalazida, olsalazina e sulfassalazina (aminossalicilatos).
  - **Leves:** acetato, gluconato e sulfato de zinco.
  - **Nível desconhecido:** epinefrina, anfotericina B, ácido acetilsalicílico, calcitriol, pantoprazol, omeprazol, glimepirida, doxiciclina, clotrimazol, morfina, metformina, sucralfato e rosiglitazona.
  - Evitar também o uso de alopurinol sem redução de dose da azatioprina.

Os dados de advertências e contraindicações da bula da ANVISA não estavam disponíveis. Consulte a bula para informações de segurança completas.

## Conclusão e Próximos Passos

**Decisão: Proceed with Guardrails**

**Justificativa:**
Há ensaios de Fase 3 e Fase 4, um RCT recente publicado (Gut, 2025) e revisões Cochrane que sustentam o uso na DII, sobretudo na colite ulcerativa. Trata-se de uso já estabelecido, e o medicamento está comercializado no Brasil, com 5 registros válidos de 14. As demais previsões de alta pontuação (síndromes congênitas, osteoartrite, WHIM, doença granulomatosa crônica) devem permanecer em **Hold**, por falta de evidência e de racional mecanístico.

**Para prosseguir, é necessário:**
- Verificar a disponibilidade comercial da azatioprina no Brasil (5 registros válidos de 14) e a situação regulatória atual.
- Obter as advertências e contraindicações da bula na ANVISA.
- Complementar os dados do mecanismo de ação.
- Implementar protocolo de segurança: genotipagem de TPMT/NUDT15, hemograma e função hepática periódicos, e vigilância de infecções e neoplasias.
- Revisar o risco de interações, em especial com aminossalicilatos e alopurinol.

<!-- review:begin log -->

## Registro de verificação

Abaixo está o registro de verificação desta página: afirmações conferidas com os dados oficiais de registro (dados abertos de medicamentos da ANVISA). As correções se limitam a fatos básicos; as previsões do modelo, os níveis de evidência e as conclusões não foram reescritos. A frase que dizia não haver dados sobre o mecanismo de ação foi substituída por um trecho da bula oficial ou da base de dados citada (com tradução não oficial).

| Data da verificação | Item | Ação | Fonte |
|------|------|------|------|
| 2026-11-19 | Frase “não há dados sobre o mecanismo de ação” substituída por trecho da base de dados ChEMBL | Frase sobre a falta de dados do mecanismo de ação substituída por um trecho com fonte (revisado em 2026-11-20; versão anterior guardada no registro) | [ChEMBL CHEMBL1542 (azathioprine): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1542) |
| 2026-12-25 | Resumo dos fatos dos registros da ANVISA no Brasil (contagem sobre 5 registros vigentes) | Seção com fontes acrescentada | [ANVISA — dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-12-25 | Ensaios registrados no Brasil: 2 (selecionados no ClinicalTrials.gov pelo país do centro de pesquisa) | Seção com fontes acrescentada | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Aviso de isenção de responsabilidade

Este conteúdo é apenas para fins de pesquisa e não constitui aconselhamento médico.
É necessária validação clínica antes de qualquer aplicação clínica.

---


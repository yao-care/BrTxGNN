---
layout: default
title: Cetuximabe
parent: Apenas Predição do Modelo (L5)
nav_order: 221
evidence_level: L5
indication_count: 10
drugbank_id: DB00002
monitor_inn: "Cetuximab"
predicted_indications: ["ductal or ductular proliferation", "non-seminomatous lesion", "chondroid hamartoma", "bronchial adenomas/carcinoids childhood", "tumor of testis and paratestis", "odontogenic cyst", "thyroglossal duct cyst", "cystic neoplasm", "epiglottis neoplasm", "pre-malignant neoplasm"]
last_modified_at: 2026-12-22
description: "Cetuximabe: nova indicação prevista, Proliferação ductal ou ductular (ductal or ductular proliferation) (nível de evidência L5). No Brasil, registros na ANVISA: 1 (ativos: 1)"
---

# Cetuximabe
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

## Cetuximabe: Proliferação ductal ou ductular (ductal or ductular proliferation)
{: .text-alpha }

## Resumo em Uma Frase

Cetuximabe é um anticorpo monoclonal que bloqueia o receptor do fator de crescimento epidérmico (EGFR).
O modelo TxGNN prevê que pode ser eficaz para **proliferação ductal ou ductular (ductal or ductular proliferation)**,
mas os dados compilados para este relatório não incluem **nenhum ensaio clínico** e apresentam **20 publicações** sobre o tema, todas pré-clínicas, de imagem, de revisão ou de modelagem, sem relato de eficácia clínica do cetuximabe nessa condição.

## Visão Geral Rápida

| Item | Conteúdo |
|------|------|
| Indicação Original | Não consta nos dados locais |
| Nova Indicação Prevista | Proliferação ductal ou ductular (ductal or ductular proliferation) |
| Pontuação de Previsão TxGNN | 0.9995 |
| Nível de Evidência | L5 |
| Situação no Mercado Brasileiro | Comercializado (registros ativos: 1 de 1) |
| Número de Registros | 1 (ativos: 1) |
| Decisão Recomendada | Hold |

## Por que Esta Previsão é Razoável?

Segundo a seção “Mechanism of Action” da bula aprovada pela FDA dos EUA (Prescribing Information) para Cetuximabe (tradução não oficial): “O receptor do fator de crescimento epidérmico (EGFR, HER1, c-ErbB-1) é uma glicoproteína transmembrana que é membro de uma subfamília de receptores tirosina quinases do tipo I, incluindo EGFR, HER2, HER3 e HER4. O EGFR é expresso constitutivamente em muitos tecidos epiteliais normais, incluindo a pele e o folículo piloso. […] O cetuximabe liga-se especificamente ao EGFR tanto em células normais quanto em células tumorais e inibe competitivamente a ligação do fator de crescimento epidérmico (EGF) e de outros ligantes, como o fator de crescimento transformador alfa.” Texto original em inglês: "The epidermal growth factor receptor (EGFR, HER1, c-ErbB-1) is a transmembrane glycoprotein that is a member of a subfamily of type I receptor tyrosine kinases including EGFR, HER2, HER3, and HER4. The EGFR is constitutively expressed in many normal epithelial tissues, including the skin and hair follicle. […] Cetuximab binds specifically to the EGFR on both normal and tumor cells, and competitively inhibits the binding of epidermal growth factor (EGF) and other ligands, such as transforming growth factor-alpha." ([DailyMed: Erbitux (cetuximab) prescribing information, ImClone LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=8bc6397e-4bd8-4d37-a007-a327e4da34d9), versão de 2026-04-16; acessado em 2026-12-21). Segundo informações conhecidas, o cetuximabe é um anticorpo dirigido contra o EGFR, e o bloqueio dessa via é o seu princípio de ação.

Na literatura recuperada, o rótulo "proliferação ductal ou ductular" corresponde ao adenocarcinoma ductal pancreático (PDAC). O EGFR é superexpresso nesse tumor e participa da sua progressão, o que dá uma plausibilidade biológica à previsão.

Há, porém, uma limitação importante: mutações de KRAS ocorrem em mais de 90% dos PDAC e impulsionam resistência ao bloqueio do EGFR. Um dos estudos recuperados descreve resistência ao cetuximabe em células de PDAC mediada por integrina β1 e ativação de Src-Akt. Portanto, a plausibilidade mecanística é apenas parcial.

## Evidências de Ensaios Clínicos

Atualmente não há ensaios clínicos relacionados registrados.

## Evidências da Literatura

Nenhum dos estudos abaixo relata eficácia clínica do cetuximabe na proliferação ductal ou ductular. Os principais, em ordem de relevância:

| PMID | Ano | Tipo | Periódico | Principais Achados |
|------|-----|------|------|---------|
| [22571859](https://pubmed.ncbi.nlm.nih.gov/22571859/) | 2012 | Estudo clínico | Annals of Oncology | Cetuximabe com gencitabina duas vezes por semana e radioterapia IMRT como terapia neoadjuvante em adenocarcinoma de pâncreas localizado ou localmente avançado |
| [23992319](https://pubmed.ncbi.nlm.nih.gov/23992319/) | 2014 | Revisão | Current Medicinal Chemistry | Terapias-alvo no carcinoma pancreático; quimioterapia citotóxica tradicional oferece benefício modesto |
| [32699558](https://pubmed.ncbi.nlm.nih.gov/32699558/) | 2020 | Revisão | Therapeutic Advances in Medical Oncology | Medicina de precisão no PDAC metastático, com prognóstico desfavorável |
| [36383067](https://pubmed.ncbi.nlm.nih.gov/36383067/) | 2022 | Revisão | Molecular Oncology | Inibidores de KRAS não covalentes (MRTX1133) contra KRAS G12D, frequente em câncer pancreático e colorretal |
| [27797376](https://pubmed.ncbi.nlm.nih.gov/27797376/) | 2017 | Pré-clínico | Oncogene | Resistência ao cetuximabe em PDAC por integrina β1 e Src-Akt; coinibição de EGFR e neuropilina-1 supera a resistência |
| [30952434](https://pubmed.ncbi.nlm.nih.gov/30952434/) | 2019 | Pré-clínico | Biochem Biophys Res Commun | Pares de anticorpos, incluindo cetuximabe, inibem modelo animal de PDAC |
| [37844759](https://pubmed.ncbi.nlm.nih.gov/37844759/) | 2024 | Pré-clínico (modelagem PK/PD) | J Pharm Sci | Inibidores de Smoothened influenciam a distribuição intratumoral do cetuximabe em modelos de câncer pancreático |
| [27428782](https://pubmed.ncbi.nlm.nih.gov/27428782/) | 2016 | Pré-clínico | Int J Cancer | Cetuximabe marcado com fluorescência no infravermelho próximo como ferramenta de cirurgia guiada por fluorescência |
| [29667116](https://pubmed.ncbi.nlm.nih.gov/29667116/) | 2018 | Pré-clínico / imagem | Ann Surg Oncol | Imagem molecular multimodal intraoperatória para detecção de câncer pancreático |
| [30723062](https://pubmed.ncbi.nlm.nih.gov/30723062/) | 2019 | Imagem | HPB | Imagem fluorescente direcionada para detectar linfonodos metastáticos na ressecção de PDAC |

## Informações de Comercialização no Brasil

<!-- licenses:begin -->

| Registro | Produto | Empresa detentora | Situação |
|------|------|------|------|
| 100890335 | ERBITUX | MERCK S/A | Ativo |

<!-- licenses:end -->

## Citotoxicidade

| Item | Conteúdo |
|------|------|
| Classificação de Citotoxicidade | Terapia alvo (anticorpo monoclonal anti-EGFR) |
| Risco de Mielossupressão | Baixo como agente isolado; consulte as advertências e precauções na bula |
| Classificação de Emetogenicidade | Baixa |
| Itens de Monitoramento | Reações à infusão, reações cutâneas, eletrólitos (especialmente magnésio), função hepática e renal |
| Proteção no Manuseio | Consulte as advertências e precauções na bula |

<!-- review:begin br-lf-20261225-cetuximabe-1 -->

## Resumo dos fatos dos registros no Brasil

Esta tabela é gerada pelo programa a partir dos dados abertos de medicamentos da ANVISA usados neste relatório. Os dados de Cetuximabe têm 1 registros: 1 vigentes e 0 cancelados. Os números da tabela contam apenas os registros vigentes, e o texto da coluna de itens é transcrito da ANVISA, sem tradução.

| Categoria | Item (como consta na ANVISA) | Registros vigentes |
|------|------|------|
| Classe terapêutica | ANTINEOPLASICO | 1 |
| Categoria regulatória | Biológico | 1 |
| Composição | Monofármaco | 1 |
| Empresa detentora | 33069212000184 - MERCK S/A | 1 |

Fonte: dados abertos de medicamentos da ANVISA, conforme os dados usados neste relatório; contagem sobre os 1 registros vigentes. O programa recalcula esta tabela sempre que os dados de registro mudam. Consultado em 2026-12-25.

<!-- review:end br-lf-20261225-cetuximabe-1 -->

## Considerações de Segurança

Consulte a bula para informações de segurança.

## Conclusão e Próximos Passos

**Decisão: Hold**

**Justificativa:**
A previsão tem pontuação alta (0,9995), mas não há ensaio clínico nem estudo que mostre eficácia do cetuximabe nesta condição; as publicações são pré-clínicas, de imagem ou revisões. A resistência associada a mutações de KRAS no PDAC reduz ainda mais a plausibilidade.

**Para prosseguir, é necessário:**
- Obter a bula da ANVISA, com advertências e contraindicações (lacuna que bloqueia a triagem de segurança)
- Obter dados do mecanismo de ação em fonte oficial
- Definir com precisão a condição-alvo (se corresponde ao adenocarcinoma ductal pancreático) e o status de KRAS dos pacientes
- Gerar evidência clínica direta, por exemplo, ensaio clínico em população selecionada por biomarcadores

<!-- review:begin log -->

## Registro de verificação

Abaixo está o registro de verificação desta página: afirmações conferidas com os dados oficiais de registro (dados abertos de medicamentos da ANVISA). As correções se limitam a fatos básicos; as previsões do modelo, os níveis de evidência e as conclusões não foram reescritos. A frase que dizia não haver dados sobre o mecanismo de ação foi substituída por um trecho da bula oficial ou da base de dados citada (com tradução não oficial).

| Data da verificação | Item | Ação | Fonte |
|------|------|------|------|
| 2026-12-21 | Frase “não há dados sobre o mecanismo de ação” substituída por trecho da bula dos EUA | Frase sobre a falta de dados do mecanismo de ação substituída por um trecho com fonte | [DailyMed: Erbitux (cetuximab) prescribing information, ImClone LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=8bc6397e-4bd8-4d37-a007-a327e4da34d9) |
| 2026-12-25 | Resumo dos fatos dos registros da ANVISA no Brasil (contagem sobre 1 registros vigentes) | Seção com fontes acrescentada | [ANVISA — dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |

<!-- review:end log -->

## Aviso de isenção de responsabilidade

Este conteúdo é apenas para fins de pesquisa e não constitui aconselhamento médico.
É necessária validação clínica antes de qualquer aplicação clínica.

---


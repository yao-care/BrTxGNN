---
layout: default
title: Trastuzumab
parent: Apenas Predição do Modelo (L5)
nav_order: 651
evidence_level: L5
indication_count: 6
last_modified_at: 2026-11-24
monitor_inn: "Trastuzumab"
predicted_indications: ["malignant cutaneous granular cell skin tumor", "ectomesenchymoma", "human herpesvirus 8-related tumor", "middle ear neuroendocrine tumor", "kidney pelvis sarcomatoid transitional cell carcinoma", "prostatic urethra urothelial carcinoma"]
description: "Trastuzumab: nova indicação prevista, Malignant cutaneous granular cell skin tumor (nível de evidência L5). No Brasil, registros na ANVISA: 15 (ativos: 14)"
---

# Trastuzumab
{: .fs-9 }

Nível de evidência: **L5** | Indicações previstas: **6** 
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

## Trastuzumab: Malignant cutaneous granular cell skin tumor
{: .text-alpha }

## Resumo em Uma Frase

Trastuzumabe é um anticorpo monoclonal anti-HER2, originalmente usado no tratamento do carcinoma de mama HER2-positivo.
O modelo TxGNN prevê que pode ser eficaz para **câncer de mama com receptor de progesterona positivo (progesterone-receptor positive breast cancer)**,
atualmente com **13 ensaios clínicos** e **20 publicações** apoiando esta direção. Na prática, trata-se de um subgrupo da indicação original (tumores HR+/HER2+), e não de um reposicionamento propriamente dito.

## Visão Geral Rápida

| Item | Conteúdo |
|------|------|
| Indicação Original | Não consta nos dados locais |
| Nova Indicação Prevista | Malignant cutaneous granular cell skin tumor |
| Pontuação de Previsão TxGNN | 0.9948 |
| Nível de Evidência | L5 |
| Situação no Mercado Brasileiro | Comercializado (registros ativos: 14 de 15) |
| Número de Registros | 15 (ativos: 14) |
| Decisão Recomendada | Proceed with Guardrails |

## Por que Esta Previsão é Razoável?

Segundo a seção “Mechanism of Action” da bula aprovada pela FDA dos EUA (Prescribing Information) para Trastuzumab (tradução não oficial): “O proto-oncogene HER2 (ou c-erbB2) codifica uma proteína receptora transmembrana de 185 kDa, estruturalmente relacionada ao receptor do fator de crescimento epidérmico. Os produtos de trastuzumabe demonstraram, tanto em ensaios in vitro quanto em animais, inibir a proliferação de células tumorais humanas que superexpressam HER2.” Texto original em inglês: "The HER2 (or c-erbB2) proto-oncogene encodes a transmembrane receptor protein of 185 kDa, which is structurally related to the epidermal growth factor receptor. Trastuzumab products have been shown, in both in vitro assays and in animals, to inhibit the proliferation of human tumor cells that overexpress HER2." ([DailyMed: Ogivri (trastuzumab-dkst) prescribing information, Biocon Biologics Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b6465b44-a6dd-f99c-d009-6851cf05169c), versão de 2026-06-26; acessado em 2026-11-19). Segundo informações conhecidas, o trastuzumabe liga-se ao domínio extracelular do HER2, inibe a sinalização mediada por esse receptor e induz citotoxicidade celular dependente de anticorpo (ADCC).

Uma fração substancial dos cânceres de mama HER2-positivos também expressa receptor de progesterona (perfil HR+/HER2+, ou "triplo-positivo"). Assim, a nova indicação prevista é, na prática, um subgrupo da indicação original, e não uma indicação totalmente nova. A evidência para pacientes HER2-positivos é sólida. Já o benefício em doença PR-positiva HER2-negativa não é sustentado; as exceções são cenários HER2-low, que usam trastuzumabe deruxtecana, um produto diferente.

## Evidências de Ensaios Clínicos

| Número do Ensaio | Fase | Status | Participantes | Principais Achados |
|---------|------|------|------|---------|
| [NCT01275677](https://clinicaltrials.gov/study/NCT01275677) | Phase 3 | Concluído | 3270 | Ensaio adjuvante randomizado: quimioterapia isolada vs. quimioterapia + trastuzumabe em câncer de mama inicial; inclui pacientes HR+ |
| [NCT04629846](https://clinicaltrials.gov/study/NCT04629846) | Phase 3 | Concluído | 517 | Biossimilar de pertuzumabe (QL1209) + trastuzumabe + docetaxel em HER2+ e ER/PR-negativo; foco em equivalência, não em PR+ |
| [NCT00053339](https://clinicaltrials.gov/study/NCT00053339) | Phase 3 | Retirado | 0 | Trastuzumabe com ou sem tamoxifeno em doença estágio IV ER/PR+ e HER2+; diretamente pertinente, mas sem participantes, portanto sem evidência |
| [NCT01750073](https://clinicaltrials.gov/study/NCT01750073) | Phase 2 | Concluído | 92 | Quimioterapia neoadjuvante com e sem trastuzumabe |
| [NCT02260531](https://clinicaltrials.gov/study/NCT02260531) | Phase 2 | Concluído | 36 | Cabozantinibe isolado ou com trastuzumabe em metástases cerebrais; estudo pequeno e exploratório |
| [NCT00134680](https://clinicaltrials.gov/study/NCT00134680) | Phase 2 | Concluído | 33 | Letrozol + trastuzumabe em doença metastática ErbB2+ e ER e/ou PR+ |
| [NCT00194779](https://clinicaltrials.gov/study/NCT00194779) | Phase 2 | Concluído | 50 | Quimioterapia neoadjuvante seguida de trastuzumabe em HER2+; estudo pequeno |
| [NCT04886531](https://clinicaltrials.gov/study/NCT04886531) | Phase 2 | Recrutando | 30 | Neratinibe + terapia endócrina + trastuzumabe pré-operatório em ER+/HER2+ |
| [NCT04334330](https://clinicaltrials.gov/study/NCT04334330) | Phase 2 | Desconhecido | 34 | Palbociclibe, trastuzumabe, pirotinibe e fulvestranto em metástases cerebrais ER/PR+ e HER2+ |
| [NCT02152943](https://clinicaltrials.gov/study/NCT02152943) | Phase 1 | Concluído | 37 | Everolimo, letrozol e trastuzumabe em tumores HR+/HER2+; estudo de dose e segurança |

## Evidências da Literatura

| PMID | Ano | Tipo | Periódico | Principais Achados |
|------|-----|------|------|---------|
| [27179402](https://pubmed.ncbi.nlm.nih.gov/27179402/) | 2016 | RCT | Lancet Oncol | Análise de 5 anos do NeoSphere: pertuzumabe + trastuzumabe neoadjuvante em câncer de mama HER2+ (sobrevida livre de progressão e de doença, segurança) |
| [32353342](https://pubmed.ncbi.nlm.nih.gov/32353342/) | 2020 | RCT | Lancet Oncol | monarcHER: abemaciclibe + trastuzumabe ± fulvestranto vs. quimioterapia + trastuzumabe em HR+/HER2+ avançado |
| [28945833](https://pubmed.ncbi.nlm.nih.gov/28945833/) | 2017 | RCT | Ann Oncol | WSG-ADAPT HER2+/HR-: bloqueio duplo neoadjuvante com ou sem paclitaxel |
| [26874901](https://pubmed.ncbi.nlm.nih.gov/26874901/) | 2016 | RCT | Lancet Oncol | ExteNET: neratinibe após terapia adjuvante com trastuzumabe em HER2+ inicial |
| [41780642](https://pubmed.ncbi.nlm.nih.gov/41780642/) | 2026 | RCT | Ann Oncol | DESTINY-Breast06: trastuzumabe deruxtecana em HR+/HER2-low/ultralow (produto diferente) |
| [29117498](https://pubmed.ncbi.nlm.nih.gov/29117498/) | 2017 | Meta-análise | N Engl J Med | Risco de recorrência em 20 anos após suspender terapia endócrina aos 5 anos em câncer ER+ |
| [15894097](https://pubmed.ncbi.nlm.nih.gov/15894097/) | 2005 | Meta-análise | Lancet | Efeitos de quimioterapia e terapia hormonal na recorrência e sobrevida em 15 anos |
| [31410192](https://pubmed.ncbi.nlm.nih.gov/31410192/) | 2019 | Estudo molecular | Theranostics | Perfil molecular e resposta ao trastuzumabe em tumores ER+/PR+/HER2+ |
| [21151204](https://pubmed.ncbi.nlm.nih.gov/21151204/) | 2011 | Revisão | Nat Rev Clin Oncol | Bloqueio do alvo correto em câncer HER2+ e receptor hormonal positivo |
| [35640077](https://pubmed.ncbi.nlm.nih.gov/35640077/) | 2022 | Diretriz | J Clin Oncol | Atualização da diretriz ASCO sobre terapia sistêmica em câncer de mama HER2+ avançado |

## Informações de Comercialização no Brasil

<!-- licenses:begin -->

| Registro | Produto | Empresa detentora | Situação |
|------|------|------|------|
| 100330199 | ZEDORA | LIBBS FARMACÊUTICA LTDA | Ativo |
| 100431494 | HERMAB | EUROFARMA LABORATORIOS S.A. | Ativo |
| 101000552 | HERCEPTIN | PRODUTOS ROCHE QUÍMICOS E FARMACÊUTICOS S.A. | Ativo |
| 101000659 | KADCYLA | PRODUTOS ROCHE QUÍMICOS E FARMACÊUTICOS S.A. | Ativo |
| 101000672 | PHESGO | PRODUTOS ROCHE QUÍMICOS E FARMACÊUTICOS S.A. | Ativo |
| 102440016 | KANJINTI | AMGEN BIOTECNOLOGIA DO BRASIL LTDA. | Ativo |
| 104540191 | ENHERTU | DAIICHI SANKYO BRASIL FARMACÊUTICA LTDA | Ativo |
| 105530398 | BISINTEX | ABBOTT LABORATÓRIOS DO BRASIL LTDA | Ativo |
| 109600002 | TECPAR TRASTUZUMABE | INSTITUTO DE TECNOLOGIA DO PARANA | Ativo |
| 110630154 | BIO-MANGUINHOS TRASTUZUMABE | FUNDAÇÃO OSWALDO CRUZ | Ativo |
| 121100473 | TRAZIMERA | PFIZER BRASIL LTDA | Ativo |
| 151430108 | TUZNUE | DR. REDDYS FARMACÊUTICA DO BRASIL LTDA | Ativo |
| 159210003 | ONTRUZANT | SAMSUNG BIOEPIS BR PHARMACEUTICAL LTDA. | Ativo |
| 192160002 | HERZUMA | CELLTRION HEALTHCARE DISTRIBUICAO DE PRODUTOS FARM | Ativo |
| 101000658 | PERJETA HER | PRODUTOS ROCHE QUÍMICOS E FARMACÊUTICOS S.A. | Cancelado |

<!-- licenses:end -->

<!-- review:begin br-lf-20261225-trastuzumab-1 -->

## Resumo dos fatos dos registros no Brasil

Esta tabela é gerada pelo programa a partir dos dados abertos de medicamentos da ANVISA usados neste relatório. Os dados de Trastuzumab têm 15 registros: 14 vigentes e 1 cancelados. Os números da tabela contam apenas os registros vigentes, e o texto da coluna de itens é transcrito da ANVISA, sem tradução.

| Categoria | Item (como consta na ANVISA) | Registros vigentes |
|------|------|------|
| Classe terapêutica | ANTINEOPLASICO | 12 |
| Classe terapêutica | AGENTES ANTINEOPLÁSICOS | 1 |
| Categoria regulatória | Biológico | 13 |
| Categoria regulatória | Novo | 1 |
| Composição | Monofármaco | 13 |
| Composição | Associação | 1 |
| Empresa detentora | 33009945000123 - PRODUTOS ROCHE QUÍMICOS E FARMACÊUTICOS S.A. | 3 |
| Empresa detentora | 61230314000175 - LIBBS FARMACÊUTICA LTDA | 1 |
| Empresa detentora | 61190096000192 - EUROFARMA LABORATORIOS S.A. | 1 |
| Empresa detentora | 18774815000193 - AMGEN BIOTECNOLOGIA DO BRASIL LTDA. | 1 |
| Empresa detentora | 60874187000184 - DAIICHI SANKYO BRASIL FARMACÊUTICA LTDA | 1 |
| Empresa detentora | mais 7 itens | 7 |

Fonte: dados abertos de medicamentos da ANVISA, conforme os dados usados neste relatório; contagem sobre os 14 registros vigentes. O programa recalcula esta tabela sempre que os dados de registro mudam. Consultado em 2026-12-25.

<!-- review:end br-lf-20261225-trastuzumab-1 -->

## Considerações de Segurança

- **Interações Medicamentosas**: foram identificadas 94 interações. Entre as de gravidade **maior**: deferiprona, samário (153Sm) lexidronam, adalimumabe e baricitinibe. Entre as de gravidade **moderada**: paclitaxel, varfarina, dicumarol, zidovudina, cloranfenicol, alentuzumabe, azatioprina, anakinra, canaquinumabe, roflumilaste, palifermina, cloreto de estrôncio Sr-89 e algumas vacinas (toxoide tetânico, antraz).
- Para advertências e contraindicações, consulte a bula.

## Conclusão e Próximos Passos

**Decisão: Proceed with Guardrails**

**Justificativa:**
- Há um ensaio Phase 3 randomizado concluído (n=3270) e várias publicações de RCT apoiando o uso de trastuzumabe em câncer de mama HER2-positivo, que inclui o subgrupo PR-positivo. A indicação prevista sobrepõe-se à indicação original; por isso, o uso deve se restringir a tumores com HER2 confirmado.

**Para prosseguir, é necessário:**
- Confirmar o status de HER2 (superexpressão/amplificação) antes de qualquer uso; não há suporte para doença HER2-negativa.
- Obter as advertências e contraindicações da bula na ANVISA (dados ausentes), incluindo monitoramento cardíaco, dado o risco de cardiotoxicidade descrito na literatura.
- Obter dados detalhados do mecanismo de ação (MOA) na base DrugBank.
- Avaliar o plano de manejo das interações de gravidade maior.

<!-- review:begin br-lic-20261106-trastuzumab-1 -->

> **Correção de verificação (2026-11-06)**: Texto original: “Obter as advertências e contraindicações da bula na ANVISA (dados ausentes), incluindo monitoramento cardíaco, dado o risco de cardiotoxicidade descrito na literatura. / Esclarecer a situação regulatória no Brasil: os dados compilados indicam 0 registros, o que deve ser verificado.” Removido: o número ou a situação dos registros informado não correspondia aos dados de registro (dados abertos de medicamentos da ANVISA, em 2026-11-06). Os números atualizados de registros estão no resumo rápido e nas informações de comercialização. Fonte: [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv).

<!-- review:end br-lic-20261106-trastuzumab-1 -->

<!-- review:begin log -->

## Registro de verificação

Abaixo está o registro de verificação desta página: afirmações conferidas com os dados oficiais de registro (dados abertos de medicamentos da ANVISA). As correções se limitam a fatos básicos; as previsões do modelo, os níveis de evidência e as conclusões não foram reescritos. A frase que dizia não haver dados sobre o mecanismo de ação foi substituída por um trecho da bula oficial ou da base de dados citada (com tradução não oficial).

| Data da verificação | Item | Ação | Fonte |
|------|------|------|------|
| 2026-11-06 | Removido: “Esclarecer a situação regulatória no Brasil: os dados compilados indicam 0 registros, o que deve ser verificado” | Corrigido (revisado em 2026-11-24; versão anterior guardada no registro) | [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-11-19 | Frase “não há dados sobre o mecanismo de ação” substituída por trecho da bula dos EUA | Frase sobre a falta de dados do mecanismo de ação substituída por um trecho com fonte | [DailyMed: Ogivri (trastuzumab-dkst) prescribing information, Biocon Biologics Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b6465b44-a6dd-f99c-d009-6851cf05169c) |
| 2026-12-25 | Resumo dos fatos dos registros da ANVISA no Brasil (contagem sobre 14 registros vigentes) | Seção com fontes acrescentada | [ANVISA — dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |

<!-- review:end log -->

## Aviso de isenção de responsabilidade

Este conteúdo é apenas para fins de pesquisa e não constitui aconselhamento médico.
É necessária validação clínica antes de qualquer aplicação clínica.

---


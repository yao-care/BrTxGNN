---
layout: default
title: Pemetrexed
parent: Apenas Predição do Modelo (L5)
nav_order: 514
evidence_level: L5
indication_count: 3
last_modified_at: 2026-11-24
monitor_inn: "pemetrexed"
predicted_indications: ["pleural adenomatoid tumor", "pericardium cancer", "iminoglycinuria"]
description: "Pemetrexed: nova indicação prevista, Pleural adenomatoid tumor (nível de evidência L5). Indicação original: ANTINEOPLASICO"
---

# Pemetrexed
{: .fs-9 }

Nível de evidência: **L5** | Indicações previstas: **3** 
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

## Pemetrexed: Pleural adenomatoid tumor
{: .text-alpha }

## Resumo em Uma Frase

Pemetrexede é um antineoplásico antifolato, registrado no Brasil com a indicação genérica "antineoplásico".
O modelo TxGNN prevê que pode ser eficaz para **Mesotelioma Peritoneal Maligno (Malignant Peritoneal Mesothelioma)**,
atualmente com **7 ensaios clínicos** e **20 publicações** apoiando esta direção.

## Visão Geral Rápida

| Item | Conteúdo |
|------|------|
| Indicação Original | ANTINEOPLASICO |
| Nova Indicação Prevista | Pleural adenomatoid tumor |
| Pontuação de Previsão TxGNN | 0.9999 |
| Nível de Evidência | L5 |
| Situação no Mercado Brasileiro | Comercializado (registros ativos: 20 de 27) |
| Número de Registros | 27 (ativos: 20) |
| Decisão Recomendada | Proceed with Guardrails |

## Por que Esta Previsão é Razoável?

O pemetrexede inibe a timidilato sintase, a di-hidrofolato redutase (DHFR) e a GARFT (glicinamida ribonucleotídeo formiltransferase), bloqueando a síntese de nucleotídeos dependente de folato. As células de mesotelioma são sensíveis a esse efeito antifolato. Os dados compilados não trazem uma descrição formal do mecanismo de ação no registro do fármaco, mas o mecanismo acima é consistente com a literatura incluída.

Mesotelioma peritoneal e pleural compartilham histologia e biologia. A combinação de pemetrexede com platina já é a base do tratamento no mesotelioma pleural, e estendê-la à doença peritoneal é um passo biologicamente coerente. Importante: trata-se de uma extensão dentro da mesma área terapêutica (oncologia para oncologia), e não de um reposicionamento entre áreas diferentes.

Não há ensaio de fase 3 específico para a doença peritoneal. A evidência vem de ensaios de fase 2 (alguns com populações mistas pleural/peritoneal) e de séries retrospectivas.

## Evidências de Ensaios Clínicos

| Número do Ensaio | Fase | Status | Participantes | Principais Achados |
|---------|------|------|------|---------|
| [NCT00061477](https://clinicaltrials.gov/study/NCT00061477) | Phase 2 | Concluído | 48 | Pemetrexede + gencitabina em primeira linha no mesotelioma pleural ou peritoneal; avalia segurança, sobrevida e resposta tumoral (coorte mista) |
| [NCT05001880](https://clinicaltrials.gov/study/NCT05001880) | Phase 2 | Recrutando | 66 | Randomizado: carboplatina + pemetrexede + bevacizumabe com ou sem atezolizumabe no mesotelioma peritoneal; resultados pendentes |
| [NCT03875144](https://clinicaltrials.gov/study/NCT03875144) | Phase 2 | Suspenso | 66 | MESOTIP: PIPAC (cisplatina + doxorrubicina) associada à quimioterapia sistêmica (cisplatina + pemetrexede) versus quimioterapia isolada |
| [NCT06543069](https://clinicaltrials.gov/study/NCT06543069) | Phase 2 | Recrutando | 28 | Braço único: sintilimabe + bevacizumabe + pemetrexede + cisplatina no mesotelioma peritoneal irressecável |
| [NCT06057935](https://clinicaltrials.gov/study/NCT06057935) | Phase 2 | Recrutando | 64 | ICARuS II: quimioterapia intraperitoneal normotérmica versus intravenosa após citorredução e HIPEC; a questão principal é a via de administração |
| [NCT02535312](https://clinicaltrials.gov/study/NCT02535312) | Phase 1/2 | Ativo, sem recrutamento | 30 | TRC102 + cisplatina + pemetrexede em tumores sólidos avançados, incluindo mesotelioma |
| [NCT00402766](https://clinicaltrials.gov/study/NCT00402766) | Phase 1 | Concluído | 19 | Cisplatina + pemetrexede + imatinibe em mesotelioma maligno; determinação da dose máxima tolerada |

## Evidências da Literatura

| PMID | Ano | Tipo | Periódico | Principais Achados |
|------|-----|------|------|---------|
| [31287877](https://pubmed.ncbi.nlm.nih.gov/31287877/) | 2019 | Estudo clínico (retrospectivo) | Jpn J Clin Oncol | Eficácia e segurança de pemetrexede + cisplatina em primeira linha no mesotelioma peritoneal avançado |
| [28594258](https://pubmed.ncbi.nlm.nih.gov/28594258/) | 2017 | Estudo retrospectivo | Expert Rev Anticancer Ther | Avaliação retrospectiva de pemetrexede + cisplatina em primeira linha no mesotelioma peritoneal |
| [21528659](https://pubmed.ncbi.nlm.nih.gov/21528659/) | 2011 | Série institucional | Tumori | Eficácia e segurança de pemetrexede + cisplatina em pacientes virgens de quimioterapia |
| [39413826](https://pubmed.ncbi.nlm.nih.gov/39413826/) | 2024 | Revisão | JNCCN | Opções sistêmicas: recomendações extrapoladas de ensaios em mesotelioma pleural; inclui nivolumabe + ipilimumabe ou quimioterapia com pemetrexede |
| [38806763](https://pubmed.ncbi.nlm.nih.gov/38806763/) | 2024 | Coorte multicêntrica | Ann Surg Oncol | Estratégias de tratamento e desfechos no mesotelioma peritoneal |
| [36765620](https://pubmed.ncbi.nlm.nih.gov/36765620/) | 2023 | Revisão | Cancers | Via diagnóstica e terapêutica; CRS + HIPEC com sobrevida mediana de 34 a 92 meses em pacientes selecionados |
| [35407498](https://pubmed.ncbi.nlm.nih.gov/35407498/) | 2022 | Revisão | J Clin Med | Citorredução com HIPEC como tratamento inicial preferencial em pacientes selecionados |
| [30450291](https://pubmed.ncbi.nlm.nih.gov/30450291/) | 2018 | Revisão | Transl Lung Cancer Res | Doença rara de prognóstico ruim |
| [33257382](https://pubmed.ncbi.nlm.nih.gov/33257382/) | 2020 | Relato de caso | BMJ Case Rep | Nivolumabe no mesotelioma peritoneal |
| [31583526](https://pubmed.ncbi.nlm.nih.gov/31583526/) | 2020 | Pré-clínico | Hum Cell | Linhagem celular KOG-1 de paciente com resistência ao pemetrexede |

## Informações de Comercialização no Brasil

O pemetrexede está comercializado neste país.

<!-- review:begin br-lic-20261106-pemetrexed-2 -->

> **Correção de verificação (2026-11-06)**: Texto original: “Os 3 registros encontrados estão **válidos** (3 licenças válidas de 3); o pemetrexede está comercializado neste país.” Removido: o número ou a situação dos registros informado não correspondia aos dados de registro (dados abertos de medicamentos da ANVISA, em 2026-11-06). Os números atualizados de registros estão no resumo rápido e nas informações de comercialização. Fonte: [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv).

<!-- review:end br-lic-20261106-pemetrexed-2 -->

<!-- licenses:begin -->

| Registro | Produto | Empresa detentora | Situação |
|------|------|------|------|
| 100330166 | ATRED | LIBBS FARMACÊUTICA LTDA | Ativo |
| 100431234 | PEMETREXEDE DISSÓDICO | EUROFARMA LABORATORIOS S.A. | Ativo |
| 100431250 | EROXYM | EUROFARMA LABORATORIOS S.A. | Ativo |
| 102980498 | MESOTEM | CRISTÁLIA PRODUTOS QUÍMICOS FARMACÊUTICOS LTDA. | Ativo |
| 106460214 | PLEXEDEN | LABORATORIO QUIMICO FARMACEUTICO BERGAMO LTDA | Ativo |
| 106460215 | PEMETREXEDE DISSÓDICO HEPTAIDRATADO | LABORATORIO QUIMICO FARMACEUTICO BERGAMO LTDA | Ativo |
| 110130269 | PEMEGLENN | GLENMARK FARMACÊUTICA LTDA | Ativo |
| 110130270 | PEMETREXEDE | GLENMARK FARMACÊUTICA LTDA | Ativo |
| 112600166 | ALIMTA | ELI LILLY DO BRASIL LTDA | Ativo |
| 116370153 | PEMETREXEDE DISSÓDICO | BLAU FARMACÊUTICA S.A. | Ativo |
| 116370212 | PREMEXEDE | BLAU FARMACÊUTICA S.A. | Ativo |
| 146820076 | PEMETREXEDE DISSODICO | SUN FARMACÊUTICA DO BRASIL LTDA | Ativo |
| 146820084 | SUKHI | SUN FARMACÊUTICA DO BRASIL LTDA | Ativo |
| 151430050 | PEMETREXEDE DISSÓDICO | DR. REDDYS FARMACÊUTICA DO BRASIL LTDA | Ativo |
| 155370033 | PEMETREXEDE DISSODICO | ACCORD FARMACÊUTICA LTDA | Ativo |
| 155370034 | PEMTRYX | ACCORD FARMACÊUTICA LTDA | Ativo |
| 155730068 | PEMDIA | TEVA FARMACÊUTICA LTDA. | Ativo |
| 165070029 | HOPEM | CAMBER FARMACEUTICA LTDA | Ativo |
| 165070032 | PEMETREXEDE DISSÓDICO | CAMBER FARMACEUTICA LTDA | Ativo |
| 188300090 | PEMETREXEDE DISSÓDICO | VIATRIS FARMACEUTICA DO BRASIL LTDA | Ativo |
| 116370194 | PREMEXEDE | BLAU FARMACÊUTICA S.A. | Cancelado |
| 122140088 | PEMETREXEDE DISSÓDICO | ADIUM S.A. | Cancelado |
| 122140089 | PEMEKER | ADIUM S.A. | Cancelado |
| 149320014 | PEMETREXEDE DISSODICO | KEMMI PHARMA LTDA | Cancelado |
| 151430053 | FONHEP | DR. REDDYS FARMACÊUTICA DO BRASIL LTDA | Cancelado |
| 155730025 | PEMETREXEDE DISSODICO | TEVA FARMACÊUTICA LTDA. | Cancelado |
| 155730027 | TACTROL | TEVA FARMACÊUTICA LTDA. | Cancelado |

<!-- licenses:end -->

## Citotoxicidade

| Item | Conteúdo |
|------|------|
| Classificação de Citotoxicidade | Citotóxico convencional (antimetabólito, classe antifolato) |
| Risco de Mielossupressão | Alto a médio. Os dados de segurança compilados associam o fármaco a neutropenia, trombocitopenia, agranulocitose e anemia |
| Classificação de Emetogenicidade | Baixa a média (classificação geral da classe; consulte a bula) |
| Itens de Monitoramento | Hemograma completo com diferencial, função renal (depuração de creatinina), função hepática |
| Proteção no Manuseio | Seguir as normas de manuseio de citotóxicos |

<!-- review:begin br-lf-20261225-pemetrexed-1 -->

## Resumo dos fatos dos registros no Brasil

Esta tabela é gerada pelo programa a partir dos dados abertos de medicamentos da ANVISA usados neste relatório. Os dados de Pemetrexed têm 27 registros: 20 vigentes e 7 cancelados. Os números da tabela contam apenas os registros vigentes, e o texto da coluna de itens é transcrito da ANVISA, sem tradução.

| Categoria | Item (como consta na ANVISA) | Registros vigentes |
|------|------|------|
| Classe terapêutica | ANTINEOPLASICO | 17 |
| Classe terapêutica | AGENTES ANTINEOPLÁSICOS | 3 |
| Categoria regulatória | Similar | 9 |
| Categoria regulatória | Genérico | 9 |
| Categoria regulatória | Novo | 2 |
| Composição | Monofármaco | 18 |
| Composição | Associação | 2 |
| Empresa detentora | 61190096000192 - EUROFARMA LABORATORIOS S.A. | 2 |
| Empresa detentora | 61282661000141 - LABORATORIO QUIMICO FARMACEUTICO BERGAMO LTDA | 2 |
| Empresa detentora | 44363661000157 - GLENMARK FARMACÊUTICA LTDA | 2 |
| Empresa detentora | 58430828000160 - BLAU FARMACÊUTICA S.A. | 2 |
| Empresa detentora | 05035244000123 - SUN FARMACÊUTICA DO BRASIL LTDA | 2 |
| Empresa detentora | mais 8 itens | 10 |

Fonte: dados abertos de medicamentos da ANVISA, conforme os dados usados neste relatório; contagem sobre os 20 registros vigentes. O programa recalcula esta tabela sempre que os dados de registro mudam. Consultado em 2026-12-25.

<!-- review:end br-lf-20261225-pemetrexed-1 -->

## Considerações de Segurança

- **Doenças com contraindicação ou risco indicado no grafo de conhecimento** (relações do grafo, não texto de bula): doença renal, comprometimento da função renal, trombocitopenia, neutropenia, agranulocitose, anemia, anemia macrocítica e piureter.
- **Interações medicamentosas**: foram identificadas 367 interações no total. As amostras listadas são de nível moderado: bloqueadores H2 (famotidina, ranitidina, cimetidina), metformina, anfotericina B (e formulações lipídicas/lipossomais), amoxicilina, salicilatos e derivados do ácido aminossalicílico (mesalazina, balsalazida, olsalazina, ácido acetilsalicílico), vancomicina, aminoglicosídeos (canamicina, neomicina), levofloxacino, polimixina B e sapropterina.

Consulte a bula para advertências e contraindicações formais.

## Conclusão e Próximos Passos

**Decisão: Proceed with Guardrails**

**Justificativa:**
Há ensaios randomizados de fase 2 e séries clínicas com pemetrexede + platina no mesotelioma peritoneal, além de forte respaldo no mesotelioma pleural (fase 3 pivotal, Vogelzang 2003). Contudo, não há ensaio de fase 3 específico para a doença peritoneal.

<!-- review:begin br-lic-20261106-pemetrexed-3 -->

> **Correção de verificação (2026-11-06)**: Texto original: “Contudo, não há ensaio de fase 3 específico para a doença peritoneal e os registros brasileiros estão todos cancelados.” Removido: a afirmação de que os registros estariam cancelados, vencidos ou inválidos não correspondia aos dados de registro (dados abertos de medicamentos da ANVISA, em 2026-11-06). Os números atualizados de registros estão no resumo rápido e nas informações de comercialização. Fonte: [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv).

<!-- review:end br-lic-20261106-pemetrexed-3 -->

**Para prosseguir, é necessário:**
- Verificar a situação regulatória e a disponibilidade atual do pemetrexede no Brasil, incluindo possíveis registros de outros fabricantes.
- Obter a bula na ANVISA para advertências e contraindicações formais.
- Acompanhar os resultados dos ensaios de fase 2 em andamento (NCT05001880, NCT06543069, NCT06057935).
- Definir plano de monitoramento hematológico, renal e de interações (anti-inflamatórios, nefrotóxicos), com suplementação de folato e vitamina B12 conforme a bula.

<!-- review:begin br-lic-20261031-pemetrexed-1 -->

> **Correção de verificação (2026-10-31)**: Texto original: “Verificar a situação regulatória e a disponibilidade atual do pemetrexede no Brasil (registros cancelados), incluindo possíveis registros de outros fabricantes.” Removido: a afirmação de que os registros estariam cancelados, vencidos ou inválidos não correspondia aos dados de registro (dados abertos de medicamentos da ANVISA, em 2026-10-31). Os números atualizados de registros estão no resumo rápido e nas informações de comercialização. Fonte: [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv).

<!-- review:end br-lic-20261031-pemetrexed-1 -->

---

### Observações sobre outras indicações previstas

- **Mesotelioma pleural** (nível L1, Proceed with Guardrails): é a indicação com a evidência mais forte, sustentada por ensaio de fase 3 (pemetrexede + cisplatina versus cisplatina isolada) e por ensaios posteriores (MAPS, CheckMate 743, pembrolizumabe + quimioterapia). Na prática, já é padrão de cuidado, e não um reposicionamento propriamente dito.
- **Mesotelioma pleural epitelioide, sarcomatoide e bifásico** (L1 a L2): evidência derivada de subgrupos de ensaios de mesotelioma pleural. O subtipo sarcomatoide é menos quimiossensível, e a imunoterapia costuma ser preferida.
- **Câncer de pericárdio** (L4, questão de pesquisa): apenas relatos de caso e revisão de casos publicados.
- **Tumor adenomatoide pleural e iminoglicinúria** (L4 a L5, Hold): sem suporte clínico credível; os escores altos vêm do modelo TxGNN (deep learning) e podem refletir similaridades que o modelo aprendeu entre doenças relacionadas, não evidência biológica.

<!-- review:begin log -->

## Registro de verificação

Abaixo está o registro de verificação desta página: afirmações conferidas com os dados oficiais de registro (dados abertos de medicamentos da ANVISA). As correções se limitam a fatos básicos; as previsões do modelo, os níveis de evidência e as conclusões não foram reescritos.

| Data da verificação | Item | Ação | Fonte |
|------|------|------|------|
| 2026-10-31 | Removido: “(registros cancelados)” | Corrigido (revisado em 2026-11-24; versão anterior guardada no registro) | [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-11-06 | Removido: “s 3 registros encontrados estão **válidos** (3 licenças válidas de 3); o” | Corrigido (revisado em 2026-11-24; versão anterior guardada no registro) | [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-11-06 | Removido: “e os registros brasileiros estão todos cancelados” | Corrigido (revisado em 2026-11-24; versão anterior guardada no registro) | [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-12-25 | Resumo dos fatos dos registros da ANVISA no Brasil (contagem sobre 20 registros vigentes) | Seção com fontes acrescentada | [ANVISA — dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |

<!-- review:end log -->

## Aviso de isenção de responsabilidade

Este conteúdo é apenas para fins de pesquisa e não constitui aconselhamento médico.
É necessária validação clínica antes de qualquer aplicação clínica.

---


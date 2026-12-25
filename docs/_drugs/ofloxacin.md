---
layout: default
title: Ofloxacin
parent: Apenas Predição do Modelo (L5)
nav_order: 483
evidence_level: L5
indication_count: 10
last_modified_at: 2026-11-24
description: "Ofloxacin: nova indicação prevista, Polyclonal hyperviscosity syndrome (síndrome de hiperviscosidade poli… (nível de evidência L5). Indicação original: Antiinfecciosos"
monitor_inn: "ofloxacin"
predicted_indications: ["polyclonal hyperviscosity syndrome", "hyperamylasemia", "congenital analbuminemia", "blood group incompatibility", "premalignant hematological system disease", "monoclonal gammopathy", "hematological disease associated with an acquired peripheral neuropathy", "septicemic plague", "congenital hematological disorder", "punctate epithelial keratoconjunctivitis"]
---

# Ofloxacin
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

## Ofloxacino: De antiinfeccioso a polyclonal hyperviscosity syndrome (previsão do modelo, sem evidências)
{: .text-alpha }

## Resumo em Uma Frase

Ofloxacino é um antibiótico fluoroquinolona, registrado no Brasil como antiinfeccioso (inclusive de uso oftálmico tópico) e antibiótico sistêmico simples.
O modelo TxGNN prevê que pode ser eficaz para a **síndrome de hiperviscosidade policlonal (polyclonal hyperviscosity syndrome)**, mas a previsão não tem **nenhum ensaio clínico** nem **nenhuma publicação** que a sustente.
Entre as 10 previsões analisadas, a mais bem sustentada por dados é a **peste septicêmica (septicemic plague)**, com 11 publicações pré-clínicas (estudos in vitro e em animais).

## Visão Geral Rápida

| Item | Conteúdo |
|------|------|
| Indicação Original | Antiinfecciosos |
| Nova Indicação Prevista | Polyclonal hyperviscosity syndrome (síndrome de hiperviscosidade policlonal) |
| Pontuação de Previsão TxGNN | 0,9991 |
| Nível de Evidência | L5 |
| Situação no Mercado Brasileiro | Comercializado (registros ativos: 5 de 30) |
| Número de Registros | 30 (ativos: 5) |
| Decisão Recomendada | Hold |

> Observação: as 10 previsões têm pontuações muito próximas (0,9957 a 0,9991), então a posição no ranking do modelo não distingue bem a plausibilidade biológica. A pontuação da previsão de maior valor vem do modelo TxGNN (aprendizado profundo) e pode refletir semelhanças que o modelo aprendeu entre doenças relacionadas, não evidência biológica. A tabela abaixo resume as demais previsões.

| Posição | Indicação prevista | Pontuação TxGNN | Nível | Recomendação |
|------|------|------|------|------|
| 1 | Polyclonal hyperviscosity syndrome | 0,9991 | L5 | Hold |
| 2 | Hiperamilasemia (hyperamylasemia) | 0,9991 | L5 | Hold |
| 3 | Analbuminemia congênita | 0,9990 | L5 | Hold |
| 4 | Incompatibilidade de grupo sanguíneo | 0,9986 | L5 | Hold |
| 5 | Doença hematológica pré-maligna | 0,9984 | L5 | Hold |
| 6 | Gamopatia monoclonal | 0,9982 | L5 | Hold |
| 7 | Doença hematológica associada a neuropatia periférica adquirida | 0,9980 | L5 | Hold |
| 8 | Peste septicêmica | 0,9979 | L4 | Questão de pesquisa |
| 9 | Distúrbio hematológico congênito | 0,9972 | L5 | Hold |
| 10 | Ceratoconjuntivite epitelial punctata | 0,9957 | L4 | Hold |

## Por que Esta Previsão é Razoável?

Segundo a seção “Clinical Pharmacology” da bula aprovada pela FDA dos EUA (Prescribing Information) para Ofloxacin (tradução não oficial): “A ofloxacina exerce sua atividade antibacteriana inibindo a DNA girase, uma topoisomerase bacteriana. A DNA girase é uma enzima essencial que controla a topologia do DNA e auxilia na replicação, reparo, desativação e transcrição do DNA.” Texto original em inglês: "Ofloxacin exerts its antibacterial activity by inhibiting DNA gyrase, a bacterial topoisomerase. DNA gyrase is an essential enzyme which controls DNA topology and assists in DNA replication, repair, deactivation, and transcription." ([DailyMed: Ofloxacin Otic (ofloxacin) prescribing information, REMEDYREPACK INC.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=42366170-e536-46a1-9735-d76e5820a9de), versão de 2026-10-23; acessado em 2026-11-19). Segundo informações conhecidas, o ofloxacino é uma fluoroquinolona que inibe a DNA girase e a topoisomerase IV bacterianas, e sua eficácia antibacteriana está estabelecida.

Para a previsão principal (síndrome de hiperviscosidade policlonal), **não há vínculo mecanístico plausível**: o ofloxacino não tem efeito conhecido sobre a viscosidade sérica nem sobre a elevação policlonal de imunoglobulinas. A pontuação alta vem do modelo TxGNN (aprendizado profundo) e pode refletir semelhanças que o modelo aprendeu entre doenças relacionadas, não evidência biológica. O mesmo vale para hiperamilasemia, analbuminemia congênita, doenças hematológicas e gamopatia monoclonal. Para a doença hematológica associada a neuropatia periférica, as fluoroquinolonas podem causar neuropatia periférica como efeito adverso, o que contraria a hipótese de benefício e levanta preocupação de segurança.

Duas previsões têm algum respaldo biológico, ambas como extensão do uso antibacteriano já conhecido, e não como um novo mecanismo:
- **Peste septicêmica:** *Yersinia pestis* é sensível às fluoroquinolonas in vitro, e há estudos em camundongos e em outros animais com ofloxacino em peste pneumônica e bubônica experimental.
- **Ceratoconjuntivite epitelial punctata:** o ofloxacino já é usado como antibacteriano oftálmico, então o uso na superfície ocular é plausível para tratar ou prevenir infecção bacteriana secundária. Muitos casos, porém, são virais ou alérgicos, nos quais antibacterianos não oferecem benefício primário.

## Evidências de Ensaios Clínicos

Atualmente não há ensaios clínicos relacionados registrados para a previsão principal nem para as demais previsões analisadas.

## Evidências da Literatura

Para a previsão principal (síndrome de hiperviscosidade policlonal), atualmente não há literatura relacionada. Para as demais previsões, a literatura recuperada é a seguinte (até 10 publicações mais relevantes, priorizando a previsão mais bem sustentada, a peste septicêmica):

| PMID | Ano | Tipo | Periódico | Principais Achados |
|------|-----|------|------|---------|
| [9517950](https://pubmed.ncbi.nlm.nih.gov/9517950/) | 1998 | Estudo animal | Antimicrob Agents Chemother | Modelo murino de peste pneumônica para comparar o tratamento antibiótico com estreptomicina e outros antibióticos |
| [16127904](https://pubmed.ncbi.nlm.nih.gov/16127904/) | 2002 | Estudo animal | Antibiot Khimioter | Eficácia do ofloxacino na profilaxia e no tratamento de peste experimental em camundongos; menor eficácia com cepas sem fração I e toxina murina |
| [8203841](https://pubmed.ncbi.nlm.nih.gov/8203841/) | 1994 | Estudo animal | Antimicrob Agents Chemother | Ofloxacino, entre outros antibióticos, foi ativo in vitro e avaliado em infecção murina sistêmica por *Y. pestis* |
| [8540736](https://pubmed.ncbi.nlm.nih.gov/8540736/) | 1995 | In vitro | Antimicrob Agents Chemother | Em 78 cepas de *Y. pestis*, ceftriaxona e ciprofloxacino foram os mais ativos, seguidos de ofloxacino e ampicilina |
| [8913481](https://pubmed.ncbi.nlm.nih.gov/8913481/) | 1996 | In vitro | Antimicrob Agents Chemother | Em 100 isolados humanos, ofloxacino e levofloxacino tiveram alta atividade (CIM90 < 0,03 µg/mL) |
| [10987101](https://pubmed.ncbi.nlm.nih.gov/10987101/) | 2000 | Estudo animal | Antibiot Khimioter | Fluoroquinolonas, incluindo ofloxacino, impediram a formação de imunidade pós-vacinal em camundongos; uma cepa vacinal resistente permitiu a imunidade |
| [11871319](https://pubmed.ncbi.nlm.nih.gov/11871319/) | 2001 | Estudo animal | Antibiot Khimioter | Modelo de peste bubônica em babuínos para avaliar a eficácia de novos antibacterianos |
| [11858365](https://pubmed.ncbi.nlm.nih.gov/11858365/) | 2002 | Relato de caso | Joint Bone Spine | Discite por *S. lugdunensis* em paciente com mieloma múltiplo tratado com ofloxacino e pristinamicina; o artigo não trata de gamopatia monoclonal como alvo terapêutico |
| [16670489](https://pubmed.ncbi.nlm.nih.gov/16670489/) | 2006 | Relato de caso | Cornea | Cicatrização de úlcera em escudo vernal após desbridamento cirúrgico; evidência indireta |
| [18644132](https://pubmed.ncbi.nlm.nih.gov/18644132/) | 2008 | In vitro | BMC Microbiol | Triagem de determinantes de resistência a antibióticos em *Y. pestis*; apenas indiretamente relevante |

Outros trabalhos recuperados tratam de resistência em outros organismos (por exemplo, *Burkholderia pseudomallei* e *Vibrio cholerae*) ou de mutantes resistentes de *Y. pestis*, e têm relevância apenas indireta. Um artigo sobre estreptococo beta-hemolítico (PMID 22808724) foi associado à incompatibilidade de grupo sanguíneo, mas parece ser um artefato de palavras-chave.

<!-- review:begin br-lt-20261225-ofloxacin-1 -->

## Ensaios clínicos registrados no Brasil

Esta tabela lista os ensaios clínicos intervencionais registrados no ClinicalTrials.gov que indicam Ofloxacin como intervenção estudada e que têm pelo menos um centro de pesquisa no Brasil. Ela não é a mesma coisa que a seção “Evidências de Ensaios Clínicos” desta página: aquela seção trata dos ensaios das indicações previstas pelo modelo, sem filtro de país, enquanto esta tabela responde se o medicamento tem ensaios registrados no Brasil. Os títulos dos ensaios e os nomes dos centros são transcritos do registro e não foram traduzidos. O registro de um ensaio não é evidência de que o medicamento funcione para aquela indicação e não altera o nível de evidência nem a recomendação desta página.

| Número de registro | Título do ensaio | Fase | Situação | Participantes | Centro de pesquisa no Brasil | Período |
|------|------|------|------|------|------|------|
| [NCT06498414](https://clinicaltrials.gov/study/NCT06498414) | Shorter and Safer Treatment Regimens for Latent TB | Phase 2/3 | Recruiting | 1800 | Manaus | 2025-06-10 – 2029-06-01 |
| [NCT01345929](https://clinicaltrials.gov/study/NCT01345929) | Study Comparing the Safety and Efficacy of Intravenous CXA-201 and Intravenous Levofloxacin in Complicated Urinary Tract Infection, Including Pyelonep… | Phase 3 | Completed | 558 | Belo Horizonte · Porto Alegre · Joinville e mais 4 | 2011-06-20 – 2013-09-04 |
| [NCT00644449](https://clinicaltrials.gov/study/NCT00644449) | A Multicenter, Randomized, Double-Blind, Double-Dummy Trial of Azithromycin SR Compared With Levofloxacin for the Treatment of Acute Symptoms of Chron… | Phase 3 | Completed | 551 | Pfizer Investigational Site | 2003-01 – 2004-03 |
| [NCT02166476](https://clinicaltrials.gov/study/NCT02166476) | Efficacy/Safety of Meropenem-Vaborbactam Compared to Piperacillin-Tazobactam in Adults With cUTI and AP | Phase 3 | Completed | 550 | São José do Rio Preto · Belo Horizonte · Campinas e mais 2 | 2014-11-20 – 2016-04-28 |
| [NCT00396084](https://clinicaltrials.gov/study/NCT00396084) | Early Bactericidal Activity of Linezolid, Gatifloxacin, Levofloxacin, Isoniazid (INH) and Moxifloxacin in HIV Negative Adults With Initial Episodes of… | Phase 1/2 | Completed | 70 | Universidade Federal do Espirito Santo - Duke Hubert-Yeargan Center | 2004-02-10 – 2007-12-28 |

Fonte: ClinicalTrials.gov (filtro AREA[LocationCountry]Brazil AND AREA[StudyType]INTERVENTIONAL); 5 registros encontrados, 5 exibidos, em ordem de fase e número de participantes. Consultado em 2026-12-25.

<!-- review:end br-lt-20261225-ofloxacin-1 -->

## Informações de Comercialização no Brasil

O medicamento é comercializado no Brasil.

<!-- review:begin br-lic-20261111-ofloxacin-3 -->

> **Correção de verificação (2026-11-11)**: Texto original: “Todos os 8 registros estão vigentes (8 licenças válidas de 8); o medicamento é comercializado no Brasil.” Removido: o número ou a situação dos registros informado não correspondia aos dados de registro (dados abertos de medicamentos da ANVISA, em 2026-11-11). Os números atualizados de registros estão no resumo rápido e nas informações de comercialização. Fonte: [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv).

<!-- review:end br-lic-20261111-ofloxacin-3 -->

<!-- licenses:begin -->

| Registro | Produto | Empresa detentora | Situação |
|------|------|------|------|
| 101470027 | OFLOX | ALLERGAN PRODUTOS FARMACÊUTICOS LTDA | Ativo |
| 102350779 | OFLOXACINO | EMS S/A | Ativo |
| 102980492 | NOSTIL | CRISTÁLIA PRODUTOS QUÍMICOS FARMACÊUTICOS LTDA. | Ativo |
| 107150097 | FLOXINA | CAZI QUIMICA FARMACEUTICA INDUSTRIA E COMERCIO LTD | Ativo |
| 126250061 | LFM - OFLOXACINO | LABORATÓRIO FARMACÊUTICO DA MARINHA | Ativo |
| 100230246 | OFLOXACINO | ALCON LABORATÓRIOS DO BRASIL LTDA. | Cancelado |
| 102700116 | OXITOPENA | ARISTON INDS QUIMS FTCAS LTDA | Cancelado |
| 103700384 | OFLOXACINO | LABORATÓRIO TEUTO BRASILEIRO S/A | Cancelado |
| 104650507 | OFLOXACINO | LABORATÓRIO NEO QUÍMICA COMÉRCIO E INDÚSTRIA LTDA | Cancelado |
| 104970260 | OFLOXITRAT | UNIÃO QUÍMICA FARMACÊUTICA NACIONAL S/A | Cancelado |
| 104971284 | GENOXACIN | UNIÃO QUÍMICA FARMACÊUTICA NACIONAL S/A | Cancelado |
| 105730423 | OFLOXACINO | ACHÉ LABORATÓRIOS FARMACÊUTICOS S.A | Cancelado |
| 105830453 | OFLOXACINO | GERMED FARMACEUTICA LTDA | Cancelado |
| 105830871 | OFLOXACINO | GERMED FARMACEUTICA LTDA | Cancelado |
| 108840356 | IQUEGO-OFLOXACINO | INDÚSTRIA QUÍMICA DO ESTADO DE GOIÁS S/A - IQUEGO | Cancelado |
| 112080033 | LQFEX - OFLOXACINO | LABORATÓRIO QUÍMICO FARMACÊUTICO DO EXÉRCITO | Cancelado |
| 112130437 | OFLOXACINO | BIOSINTÉTICA FARMACÊUTICA LTDA | Cancelado |
| 112363340 | FLOXSTAT | JANSSEN-CILAG FARMACÊUTICA LTDA | Cancelado |
| 117250016 | NOSTIL | LATINOFARMA INDUSTRIAS FARMACEUTICAS LTDA | Cancelado |
| 123520082 | OFLOXACINO | RANBAXY FARMACÊUTICA LTDA | Cancelado |
| 123610008 | OFLOCIN | UCB BIOPHARMA LTDA. | Cancelado |
| 135690324 | OFLOXACINO | EMS SIGMA PHARMA LTDA | Cancelado |
| 137640056 | FLOGIRAX | ASPEN PHARMA INDÚSTRIA FARMACÊUTICA LTDA | Cancelado |
| 148690018 | GENOXACIN | FORMIL FARMACÊUTICA LTDA | Cancelado |
| 155840312 | OFLOXACINO | BRAINFARMA INDÚSTRIA QUÍMICA E FARMACÊUTICA S.A | Cancelado |
| 167730240 | OFLOXACINO | LEGRAND PHARMA INDÚSTRIA FARMACÊUTICA LTDA | Cancelado |
| 167730512 | OFLOXACINO | LEGRAND PHARMA INDÚSTRIA FARMACÊUTICA LTDA | Cancelado |
| 167730555 | OFLOXALIS | LEGRAND PHARMA INDÚSTRIA FARMACÊUTICA LTDA | Cancelado |
| 172870405 | OFLOXACINO | HYPERA S.A. | Cancelado |
| 178170124 | OFLOXINO | COSMED INDUSTRIA DE COSMETICOS E MEDICAMENTOS S.A. | Cancelado |

<!-- licenses:end -->

<!-- review:begin br-lf-20261225-ofloxacin-1 -->

## Resumo dos fatos dos registros no Brasil

Esta tabela é gerada pelo programa a partir dos dados abertos de medicamentos da ANVISA usados neste relatório. Os dados de Ofloxacin têm 30 registros: 5 vigente(s) e 25 cancelado(s). Os números da tabela contam apenas os registros vigentes, e o texto da coluna de itens é transcrito da ANVISA, sem tradução.

| Categoria | Item (como consta na ANVISA) | Registros vigentes |
|------|------|------|
| Classe terapêutica | ANTINFECCIOSOS TOPICOS PARA USO OFTALMICO | 3 |
| Classe terapêutica | ANTIBIOTICOS SISTEMICOS SIMPLES | 1 |
| Classe terapêutica | ANTINFECCIOSOS | 1 |
| Categoria regulatória | Similar | 3 |
| Categoria regulatória | Novo | 1 |
| Categoria regulatória | Genérico | 1 |
| Composição | Monofármaco | 5 |
| Empresa detentora | 43426626000177 - ALLERGAN PRODUTOS FARMACÊUTICOS LTDA | 1 |
| Empresa detentora | 57507378000365 - EMS S/A | 1 |
| Empresa detentora | 44734671000151 - CRISTÁLIA PRODUTOS QUÍMICOS FARMACÊUTICOS LTDA. | 1 |
| Empresa detentora | 44010437000181 - CAZI QUIMICA FARMACEUTICA INDUSTRIA E COMERCIO LTDA | 1 |
| Empresa detentora | 00394502007157 - LABORATÓRIO FARMACÊUTICO DA MARINHA | 1 |

Fonte: dados abertos de medicamentos da ANVISA, conforme os dados usados neste relatório; contagem sobre 5 registros vigentes. O programa recalcula esta tabela sempre que os dados de registro mudam. Consultado em 2026-12-25.

<!-- review:end br-lf-20261225-ofloxacin-1 -->

## Considerações de Segurança

- **Contraindicações (associações do grafo de conhecimento, não texto de bula):** síndrome do QT longo (inclusive familiar) e torsades de pointes; insuficiência e doença hepáticas, lesão hepática induzida por fármacos; doença renal e função renal comprometida; epilepsia; miastenia gravis e doenças da junção neuromuscular; tendinite e outras doenças de tendão e periarticulares; neuropatia periférica; diabetes mellitus e cetoacidose diabética; rabdomiólise; trombocitopenia, leucopenia e anemias; deficiência de potássio; colite por *Clostridium difficile*; doenças da vesícula biliar.
- **Interações medicamentosas:** foram identificadas 383 interações. Entre as listadas, as de gravidade **maior** incluem corticosteroides (hidrocortisona, triamcinolona, dexametasona, betametasona), bupropiona e clorpropamida. As de gravidade **moderada** incluem antidiabéticos (acarbose, metformina, pioglitazona, canagliflozina, alogliptina, albiglutida), famotidina, loperamida, ácido acetilsalicílico, balsalazida, bisacodil e sais de cálcio e potássio.

Consulte a bula para advertências principais e contraindicações oficiais; os dados da bula da ANVISA não estavam disponíveis.

## Conclusão e Próximos Passos

**Decisão: Hold**

**Justificativa:**
- A previsão principal (síndrome de hiperviscosidade policlonal) é apenas uma previsão do modelo (L5), sem ensaios, sem literatura e sem mecanismo plausível. Além disso, o medicamento é comercializado no Brasil, e o perfil de segurança exige cautela em várias condições.
- A peste septicêmica (L4) é a hipótese mais defensável, mas é uma extensão do uso antibacteriano existente e se apoia apenas em dados in vitro e em animais. Pode ser tratada como questão de pesquisa, não como candidata a reposicionamento imediato.

<!-- review:begin br-lic-20261106-ofloxacin-1 -->

> **Correção de verificação (2026-11-06)**: Texto original: “Além disso, o medicamento é comercializado no Brasil (8 registros válidos de 8), e o perfil de segurança exige cautela em várias condições.” Removido: o número ou a situação dos registros informado não correspondia aos dados de registro (dados abertos de medicamentos da ANVISA, em 2026-11-06). Os números atualizados de registros estão no resumo rápido e nas informações de comercialização. Fonte: [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv).

<!-- review:end br-lic-20261106-ofloxacin-1 -->

**Para prosseguir, é necessário:**
- Obter e analisar a bula da ANVISA (advertências e contraindicações), hoje um bloqueio para a triagem de segurança.
- Obter dados detalhados do mecanismo de ação (por exemplo, via DrugBank).
- Para peste septicêmica: revisar diretrizes e dados clínicos de fluoroquinolonas e avaliar a viabilidade de estudos em humanos.
- Para qualquer nova indicação: confirmar a compatibilidade de via de administração e a situação regulatória.
- Descartar ou despriorizar as previsões hematológicas sem respaldo mecanístico.

<!-- review:begin br-lic-20261106-ofloxacin-2 -->

> **Correção de verificação (2026-11-06)**: Texto original: “Para qualquer nova indicação: confirmar a compatibilidade de via de administração e a situação regulatória, já que não há registro vigente no Brasil.” Removido: a afirmação de que os registros estariam cancelados, vencidos ou inválidos não correspondia aos dados de registro (dados abertos de medicamentos da ANVISA, em 2026-11-06). Os números atualizados de registros estão no resumo rápido e nas informações de comercialização. Fonte: [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv).

<!-- review:end br-lic-20261106-ofloxacin-2 -->

<!-- review:begin log -->

## Registro de verificação

Abaixo está o registro de verificação desta página: afirmações conferidas com os dados oficiais de registro (dados abertos de medicamentos da ANVISA). As correções se limitam a fatos básicos; as previsões do modelo, os níveis de evidência e as conclusões não foram reescritos. A frase que dizia não haver dados sobre o mecanismo de ação foi substituída por um trecho da bula oficial ou da base de dados citada (com tradução não oficial).

| Data da verificação | Item | Ação | Fonte |
|------|------|------|------|
| 2026-11-06 | Removido: “(8 registros válidos de 8)” | Corrigido (revisado em 2026-11-24; versão anterior guardada no registro) | [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-11-06 | Removido: “já que não há registro vigente no Brasil” | Corrigido (revisado em 2026-11-24; versão anterior guardada no registro) | [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-11-11 | Removido: “Todos os 8 registros estão vigentes (8 licenças válidas de 8); o” | Corrigido (revisado em 2026-11-24; versão anterior guardada no registro) | [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-11-19 | Frase “não há dados sobre o mecanismo de ação” substituída por trecho da bula dos EUA | Frase sobre a falta de dados do mecanismo de ação substituída por um trecho com fonte | [DailyMed: Ofloxacin Otic (ofloxacin) prescribing information, REMEDYREPACK INC.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=42366170-e536-46a1-9735-d76e5820a9de) |
| 2026-12-25 | Resumo dos fatos dos registros da ANVISA no Brasil (contagem sobre 5 registros vigentes) | Seção com fontes acrescentada | [ANVISA — dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-12-25 | Ensaios registrados no Brasil: 5 (selecionados no ClinicalTrials.gov pelo país do centro de pesquisa) | Seção com fontes acrescentada | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Aviso de isenção de responsabilidade

Este conteúdo é apenas para fins de pesquisa e não constitui aconselhamento médico.
É necessária validação clínica antes de qualquer aplicação clínica.

---


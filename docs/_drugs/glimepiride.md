---
layout: default
title: Glimepiride
parent: Apenas Predição do Modelo (L5)
nav_order: 344
evidence_level: L5
indication_count: 9
last_modified_at: 2026-12-21
description: "Glimepiride: nova indicação prevista, Síndrome do membro rígido focal (focal stiff limb syndrome) (nível de evidência L5). Indicação original: Antidiabéticos"
monitor_inn: "GLIMEPIRIDE"
predicted_indications: ["focal stiff limb syndrome", "classic stiff person syndrome", "opsismodysplasia", "thiamine-responsive dysfunction syndrome", "drug-induced localized lipodystrophy", "centrifugal lipodystrophy", "pressure-induced localized lipoatrophy", "idiopathic localized lipodystrophy", "pancreatic agenesis"]
---

# Glimepiride
{: .fs-9 }

Nível de evidência: **L5** | Indicações previstas: **9** 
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

## Glimepirida: De antidiabético a síndrome do membro rígido focal
{: .text-alpha }

## Resumo em Uma Frase

Glimepirida é um antidiabético da classe das sulfonilureias, registrado no Brasil na categoria "antidiabéticos".
O modelo TxGNN prevê que pode ser eficaz para **síndrome do membro rígido focal (focal stiff limb syndrome)**,
mas atualmente há **0 ensaios clínicos** e **0 publicações** apoiando esta direção; trata-se de uma previsão puramente computacional.

## Visão Geral Rápida

| Item | Conteúdo |
|------|------|
| Indicação Original | Antidiabéticos |
| Nova Indicação Prevista | Síndrome do membro rígido focal (focal stiff limb syndrome) |
| Pontuação de Previsão TxGNN | 0,9975 |
| Nível de Evidência | L5 |
| Situação no Mercado Brasileiro | Comercializado (registros ativos: 11 de 63) |
| Número de Registros | 63 (ativos: 11) |
| Decisão Recomendada | Hold |

## Por que Esta Previsão é Razoável?

Segundo a seção “Mechanism of Action” da bula aprovada pela FDA dos EUA (Prescribing Information) para Glimepiride (tradução não oficial): “A glimepirida reduz a glicemia principalmente por estimular a liberação de insulina pelas células beta pancreáticas. As sulfonilureias ligam-se ao receptor de sulfonilureia na membrana plasmática da célula beta pancreática, levando ao fechamento do canal de potássio sensível ao ATP e, desse modo, estimulando a liberação de insulina.” Texto original em inglês: "Glimepiride primarily lowers blood glucose by stimulating the release of insulin from pancreatic beta cells. Sulfonylureas bind to the sulfonylurea receptor in the pancreatic beta-cell plasma membrane, leading to closure of the ATP-sensitive potassium channel, thereby stimulating the release of insulin." ([DailyMed: Glimepiride 3 Mg (glimepiride) prescribing information, Lifsa Drugs LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=51157849-7990-4a8b-ae50-eda1baf93cfa), versão de 2024-08-20; acessado em 2026-11-19). Segundo informações conhecidas, a glimepirida é uma sulfonilureia que bloqueia os canais de potássio sensíveis ao ATP (K-ATP) das células beta pancreáticas, estimulando a secreção de insulina. Sua eficácia no diabetes é estabelecida.

A relação com a nova indicação é fraca. A síndrome do membro rígido focal pertence ao espectro da síndrome da pessoa rígida, que envolve autoimunidade (frequentemente anti-GAD65) e comprometimento da inibição GABAérgica. O bloqueio de canais K-ATP não atua sobre esse processo. A pontuação do modelo TxGNN (deep learning) pode refletir similaridades aprendidas entre doenças relacionadas, não evidência biológica, e provavelmente decorre da associação com o diabetes autoimune com anticorpos anti-GAD, um fator de confusão e não uma justificativa terapêutica.

**Não há vínculo mecanístico claro.** A pontuação alta (0,9975) vem do modelo TxGNN (deep learning) e pode refletir similaridades aprendidas entre doenças relacionadas, não evidência biológica.

Outras previsões do modelo seguem a mesma lógica (síndrome da pessoa rígida clássica, opsismodisplasia, síndrome de disfunção responsiva à tiamina, lipodistrofias localizadas e agenesia pancreática). Em geral, refletem a proximidade com o diabetes ou a resistência à insulina, e nenhuma delas tem evidência clínica. Na agenesia pancreática, a glimepirida deveria ser ineficaz, pois depende de tecido pancreático funcional.

<!-- review:begin br-lt-20261225-glimepiride-1 -->

## Ensaios clínicos registrados no Brasil

Esta tabela lista os ensaios clínicos intervencionais registrados no ClinicalTrials.gov que indicam Glimepiride como intervenção estudada e que têm pelo menos um centro de pesquisa no Brasil. Ela não é a mesma coisa que a seção “Evidências de Ensaios Clínicos” desta página: aquela seção trata dos ensaios das indicações previstas pelo modelo, sem filtro de país, enquanto esta tabela responde se o medicamento tem ensaios registrados no Brasil. Os títulos dos ensaios e os nomes dos centros são transcritos do registro e não foram traduzidos. O registro de um ensaio não é evidência de que o medicamento funcione para aquela indicação e não altera o nível de evidência nem a recomendação desta página.

| Número de registro | Título do ensaio | Fase | Situação | Participantes | Centro de pesquisa no Brasil | Período |
|------|------|------|------|------|------|------|
| [NCT00949442](https://clinicaltrials.gov/study/NCT00949442) | Lantus Versus NPH: Comparison in Insulin Naive People Not Adequately Controlled With at Least One Oral Anti Diabetics (OAD) Treatment | Phase 4 | Completed | 708 | Investigational Site Number 076-001 · Investigational Site Number 076-006 · Investigational Site Number 076-005 e mais 4 | 2009-07 – 2012-07 |
| [NCT00642915](https://clinicaltrials.gov/study/NCT00642915) | Insulin Glargine Benefits in Japanese Pts Outside of Japan (US or Brazil) | Phase 4 | Completed | 100 | Sanofi-Aventis | 2003-06 – 2004-07 |
| [NCT01509001](https://clinicaltrials.gov/study/NCT01509001) | Study of Metabolic and Haemodynamic Effects of Metformin and Glimepiride in Patients With Type 2 Diabetes Mellitus | Phase 4 | Completed | 20 | Clinical Hospital of São Paulo Medical School | 2011-01 – 2012-01 |
| [NCT01243424](https://clinicaltrials.gov/study/NCT01243424) | CAROLINA: Cardiovascular Outcome Study of Linagliptin Versus Glimepiride in Patients With Type 2 Diabetes | Phase 3 | Completed | 6103 | Hospital Universitário João de Barros Barreto · Universidade Federal do Paraná · Hospital Geral de Goiânia Alberto Rassi e mais 9 | 2010-11-11 – 2018-08-21 |
| [NCT00318422](https://clinicaltrials.gov/study/NCT00318422) | Effect of Liraglutide on Blood Glucose Control in Subjects With Type 2 Diabetes | Phase 3 | Completed | 1041 | Novo Nordisk Investigational Site | 2006-05 – 2007-05 |
| [NCT01075282](https://clinicaltrials.gov/study/NCT01075282) | A Study in Participants With Type 2 Diabetes Mellitus (AWARD-2) | Phase 3 | Completed | 810 | For additional information regarding investigative sites for this trial, contact 1-877-CTLILLY (1-877-285-4559, 1-317-615-4559) Mon - Fri from 9 AM to 5 PM Eastern Time (UTC/GMT - 5 hours, EST), or speak with your personal physician. | 2010-02 – 2012-11 |
| [NCT00331851](https://clinicaltrials.gov/study/NCT00331851) | Effect of Liraglutide on Blood Glucose Control in Subjects With Type 2 Diabetes | Phase 3 | Completed | 584 | Novo Nordisk Investigational Site | 2006-05 – 2007-04 |

Fonte: ClinicalTrials.gov (filtro AREA[LocationCountry]Brazil AND AREA[StudyType]INTERVENTIONAL); 7 registros encontrados, 7 exibidos, em ordem de fase e número de participantes. Consultado em 2026-12-25.

<!-- review:end br-lt-20261225-glimepiride-1 -->

## Informações de Comercialização no Brasil

Os registros estão na tabela abaixo (os ativos primeiro); os números atualizados estão no resumo rápido.

<!-- review:begin br-lic-20261124b-glimepiride-1 -->

> **Correção de verificação (2026-11-24)**: Texto original: “Dos 13 registros encontrados, 13 estão válidos. Os 5 principais:” Corrigido conforme os dados abertos de medicamentos da ANVISA: o número ou a situação dos registros informado não correspondia aos dados; o texto não traz mais números fixos, e os números atualizados estão no resumo rápido e na tabela de registros desta página. Fonte: [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv).

<!-- review:end br-lic-20261124b-glimepiride-1 -->

<!-- licenses:begin -->

| Registro | Produto | Empresa detentora | Situação |
|------|------|------|------|
| 100430965 | BETES | EUROFARMA LABORATORIOS S.A. | Ativo |
| 100431143 | GLIMEPIRIDA | EUROFARMA LABORATORIOS S.A. | Ativo |
| 102350967 | GLIMEPIRIDA | EMS S/A | Ativo |
| 102351379 | GLIMEPIRIDA + CLORIDRATO DE METFORMINA | EMS S/A | Ativo |
| 103900130 | GLIMEPIL | FARMOQUÍMICA S/A | Ativo |
| 105730377 | MERITOR | ACHÉ LABORATÓRIOS FARMACÊUTICOS S.A | Ativo |
| 105730627 | GLIMEPIRIDA | ACHÉ LABORATÓRIOS FARMACÊUTICOS S.A | Ativo |
| 105831032 | GLIMEPIRIDA | GERMED FARMACEUTICA LTDA | Ativo |
| 125680297 | GLIMEPIRIDA | PRATI DONADUZZI & CIA LTDA | Ativo |
| 143810146 | GLIMEPIRIDA | CIMED INDUSTRIA S.A | Ativo |
| 154230236 | GLIMEPIRIDA | GEOLAB INDÚSTRIA FARMACÊUTICA S/A | Ativo |
| 100430042 | GLIMEPIRIDA | EUROFARMA LABORATORIOS S.A. | Cancelado |
| 100470294 | GLIMEPRID | SANDOZ DO BRASIL INDÚSTRIA FARMACÊUTICA LTDA | Cancelado |
| 100470420 | GLIMEPIRIDA | SANDOZ DO BRASIL INDÚSTRIA FARMACÊUTICA LTDA | Cancelado |
| 100470539 | GLIPRYD | SANDOZ DO BRASIL INDÚSTRIA FARMACÊUTICA LTDA | Cancelado |
| 100681019 | GLIMEPIRIDA | NOVARTIS BIOCIENCIAS S.A | Cancelado |
| 100890316 | GLIMEPIRIDA | MERCK S/A | Cancelado |
| 101460079 | GLIMEPIBAL | LABORATÓRIOS BALDACCI LTDA | Cancelado |
| 101550197 | GLIMESEC | MARJAN INDÚSTRIA E COMÉRCIO LTDA | Cancelado |
| 101810509 | GLIMEPIRIDA | MEDLEY INDÚSTRIA FARMACÊUTICA LTDA | Cancelado |
| 101810527 | GLIMEPAC | MEDLEY INDÚSTRIA FARMACÊUTICA LTDA | Cancelado |
| 102350694 | GLIANSOR | EMS S/A | Cancelado |
| 103700279 | GLIMEPIRIDA | LABORATÓRIO TEUTO BRASILEIRO S/A | Cancelado |
| 103700614 | AMAGLYN | LABORATÓRIO TEUTO BRASILEIRO S/A | Cancelado |
| 103700617 | GLIMEPIRIDA | LABORATÓRIO TEUTO BRASILEIRO S/A | Cancelado |
| 104650336 | GLIMERAN | LABORATÓRIO NEO QUÍMICA COMÉRCIO E INDÚSTRIA LTDA | Cancelado |
| 104810115 | GLIMEPIRIDA | 1FARMA INDUSTRIA FARMACEUTICA LTDA | Cancelado |
| 105250020 | AZULIX | TORRENT DO BRASIL LTDA | Cancelado |
| 105250070 | AZULIX MF | TORRENT DO BRASIL LTDA | Cancelado |
| 105250071 | GLIMEPIRIDA | TORRENT DO BRASIL LTDA | Cancelado |

A tabela mostra até 30 registros (os ativos primeiro), de 63 registros nos dados. A lista completa está na consulta de medicamentos da ANVISA (https://consultas.anvisa.gov.br/#/medicamentos/).

<!-- licenses:end -->

<!-- review:begin br-lf-20261225-glimepiride-1 -->

## Resumo dos fatos dos registros no Brasil

Esta tabela é gerada pelo programa a partir dos dados abertos de medicamentos da ANVISA usados neste relatório. Os dados de Glimepiride têm 63 registros: 11 vigente(s) e 52 cancelado(s). Os números da tabela contam apenas os registros vigentes, e o texto da coluna de itens é transcrito da ANVISA, sem tradução.

| Categoria | Item (como consta na ANVISA) | Registros vigentes |
|------|------|------|
| Classe terapêutica | ANTIDIABETICOS | 11 |
| Categoria regulatória | Genérico | 8 |
| Categoria regulatória | Similar | 2 |
| Categoria regulatória | Novo | 1 |
| Composição | Monofármaco | 9 |
| Composição | Associação | 2 |
| Empresa detentora | 61190096000192 - EUROFARMA LABORATORIOS S.A. | 2 |
| Empresa detentora | 57507378000365 - EMS S/A | 2 |
| Empresa detentora | 60659463002992 - ACHÉ LABORATÓRIOS FARMACÊUTICOS S.A | 2 |
| Empresa detentora | 33349473000158 - FARMOQUÍMICA S/A | 1 |
| Empresa detentora | 45992062000165 - GERMED FARMACEUTICA LTDA | 1 |
| Empresa detentora | mais 3 itens | 3 |

Fonte: dados abertos de medicamentos da ANVISA, conforme os dados usados neste relatório; contagem sobre 11 registros vigentes. O programa recalcula esta tabela sempre que os dados de registro mudam. Consultado em 2026-12-25.

<!-- review:end br-lf-20261225-glimepiride-1 -->

## Considerações de Segurança

- **Contraindicações (grafo de conhecimento, não texto de bula)**: o grafo de conhecimento associa o fármaco a contraindicações em doença renal, doença hepática, doença da vesícula biliar, insuficiência cardíaca congestiva, hipopituitarismo e deficiências hormonais hipofisárias (incluindo deficiência de hormônio do crescimento, síndrome de Sheehan e hipogonadismo hipogonadotrófico/síndrome de Kallmann), doença do timo, osteoporose (incluindo pós-menopausa) e doenças infecciosas.
- **Interações Medicamentosas**: foram identificadas 100 interações; entre as listadas, a maioria é de gravidade moderada. Exemplos:
  - Anti-histamínicos H2: famotidina, ranitidina
  - Beta-agonistas e simpaticomiméticos: formoterol, salbutamol, epinefrina, fenilefrina, pseudoefedrina
  - Outros: acebutolol, acetazolamida, acitretina, cetorolaco, ibuprofeno, etinilestradiol, hidrocortisona, albiglutida, nitazoxanida, hidroclorotiazida, etanol
  - Interações menores: hidrocortisona tópica, alclometasona tópica
- Para advertências e contraindicações da bula, consulte a bula, pois não estavam disponíveis nos dados compilados.

## Conclusão e Próximos Passos

**Decisão: Hold**

**Justificativa:**
A previsão vem do modelo TxGNN (deep learning) (nível L5), sem ensaios clínicos nem literatura de suporte, e sem vínculo mecanístico plausível. O medicamento tem registros na ANVISA (situação e números atualizados no resumo rápido e na tabela de registros).

<!-- review:begin br-lic-20261201s-glimepiride-1 -->

> **Correção de verificação (2026-12-01)**: Texto original: “O medicamento está comercializado no Brasil (13 dos 13 registros são válidos).” Removidos números ou situação fixos dos registros (revisão de 2026-12-01): mudam com os dados semanais da ANVISA; os números e a situação atualizados estão no resumo rápido e na tabela de registros da seção de comercialização. Fonte: [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv).

<!-- review:end br-lic-20261201s-glimepiride-1 -->

**Para prosseguir, é necessário:**
- Evidência clínica ou pré-clínica que sustente o uso em síndrome do membro rígido focal (hoje inexistente)
- Dados detalhados do mecanismo de ação e análise da relação com a autoimunidade anti-GAD
- Advertências e contraindicações da bula na ANVISA, necessárias para a triagem de segurança
- Esclarecimento da situação regulatória e da compatibilidade de vias de administração

<!-- review:begin br-lic-20261031-glimepiride-1 -->

> **Correção de verificação (2026-10-31)**: Texto original: “Esclarecimento da situação regulatória (registros cancelados) e da compatibilidade de vias de administração” Removido: a afirmação de que os registros estariam cancelados, vencidos ou inválidos não correspondia aos dados de registro (dados abertos de medicamentos da ANVISA, em 2026-10-31). Os números atualizados de registros estão no resumo rápido e nas informações de comercialização. Fonte: [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv).

<!-- review:end br-lic-20261031-glimepiride-1 -->

<!-- review:begin log -->

## Registro de verificação

Abaixo está o registro de verificação desta página: afirmações conferidas com os dados oficiais de registro (dados abertos de medicamentos da ANVISA). As correções se limitam a fatos básicos; as previsões do modelo, os níveis de evidência e as conclusões não foram reescritos. A frase que dizia não haver dados sobre o mecanismo de ação foi substituída por um trecho da bula oficial ou da base de dados citada (com tradução não oficial).

| Data da verificação | Item | Ação | Fonte |
|------|------|------|------|
| 2026-10-31 | Removido: “(registros cancelados)” | Corrigido (revisado em 2026-11-24; versão anterior guardada no registro) | [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-11-19 | Frase “não há dados sobre o mecanismo de ação” substituída por trecho da bula dos EUA | Frase sobre a falta de dados do mecanismo de ação substituída por um trecho com fonte | [DailyMed: Glimepiride 3 Mg (glimepiride) prescribing information, Lifsa Drugs LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=51157849-7990-4a8b-ae50-eda1baf93cfa) |
| 2026-11-24 | “Dos 13 registros encontrados, 13 estão válidos. Os 5 principais:” → “Os registros estão na tabela abaixo (os ativos primeiro); os números atualizados estão no resumo rápido.” | Corrigido | [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-12-01 | „O medicamento está comercializado no Brasil (13 dos 13 registros são válidos).“ → „O medicamento tem registros na ANVISA (situação e números atualizados no resumo rápido e n“ | Corrigido | [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-12-25 | Resumo dos fatos dos registros da ANVISA no Brasil (contagem sobre 11 registros vigentes) | Seção com fontes acrescentada | [ANVISA — dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-12-25 | Ensaios registrados no Brasil: 7 (selecionados no ClinicalTrials.gov pelo país do centro de pesquisa) | Seção com fontes acrescentada | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Aviso de isenção de responsabilidade

Este conteúdo é apenas para fins de pesquisa e não constitui aconselhamento médico.
É necessária validação clínica antes de qualquer aplicação clínica.

---


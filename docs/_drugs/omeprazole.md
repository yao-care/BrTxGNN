---
layout: default
title: Omeprazole
parent: Apenas Predição do Modelo (L5)
nav_order: 486
drugbank_id: DB00338
evidence_level: L5
indication_count: 1
last_modified_at: 2026-11-24
monitor_inn: "OMEPRAZOLE"
predicted_indications: ["duodenal obstruction"]
description: "Omeprazole: nova indicação prevista, Duodenal obstruction (nível de evidência L5). No Brasil, registros na ANVISA: 128 (ativos: 39)"
---

# Omeprazole
{: .fs-9 }

Nível de evidência: **L5** | Indicações previstas: **1** 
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

## Omeprazole: Duodenal obstruction
{: .text-alpha }

## Resumo em Uma Frase

Omeprazol é um inibidor da bomba de prótons, originalmente usado no tratamento de úlcera gástrica e duodenal, doença do refluxo gastroesofágico, esofagite e síndrome de Zollinger-Ellison.
O modelo TxGNN prevê que pode ser eficaz para **Refluxo Duodenogástrico (Duodenogastric Reflux)**,
mas atualmente há apenas **1 ensaio clínico** (sem relação direta com o tratamento) e **15 publicações** (em sua maioria estudos pequenos, pré-clínicos ou observacionais) associados a esta direção.

## Visão Geral Rápida

| Item | Conteúdo |
|------|------|
| Indicação Original | Não consta nos dados locais |
| Nova Indicação Prevista | Duodenal obstruction |
| Pontuação de Previsão TxGNN | 0.9964 |
| Nível de Evidência | L5 |
| Situação no Mercado Brasileiro | Comercializado (registros ativos: 39 de 128) |
| Número de Registros | 128 (ativos: 39) |
| Decisão Recomendada | Hold |

## Por que Esta Previsão é Razoável?

Segundo a seção “Mechanism of Action” da bula aprovada pela FDA dos EUA (Prescribing Information) para Omeprazole (tradução não oficial): “O omeprazol pertence a uma classe de compostos antissecretores, os benzimidazóis substituídos, que suprimem a secreção de ácido gástrico pela inibição específica do sistema enzimático H + /K + ATPase na superfície secretora da célula parietal gástrica. Como esse sistema enzimático é considerado a bomba de ácido (prótons) da mucosa gástrica, o omeprazol foi caracterizado como um inibidor da bomba de ácido gástrico, uma vez que bloqueia a etapa final da produção de ácido.” Texto original em inglês: "Omeprazole belongs to a class of antisecretory compounds, the substituted benzimidazoles, that suppress gastric acid secretion by specific inhibition of the H + /K + ATPase enzyme system at the secretory surface of the gastric parietal cell. Because this enzyme system is regarded as the acid (proton) pump within the gastric mucosa, omeprazole has been characterized as a gastric acid-pump inhibitor, in that it blocks the final step of acid production." ([DailyMed: Prilosec (omeprazole magnesium) prescribing information, Covis Pharma US, Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b6761f84-53ac-4745-a8c8-1e5427d7e179), versão de 2024-03-19; acessado em 2026-11-19). Segundo informações conhecidas, omeprazol é um inibidor da bomba de prótons que suprime a secreção de ácido gástrico, e sua eficácia em doenças ácido-relacionadas do trato digestivo superior (refluxo gastroesofágico, esofagite, úlcera duodenal) é bem estabelecida.

O refluxo duodenogástrico (retorno de bile e conteúdo duodenal ao estômago) é mecanisticamente adjacente a essas doenças, e a redução da acidez poderia aliviar sintomas e lesões da mucosa. No entanto, inibidores da bomba de prótons **não impedem o refluxo de bile em si**. Estudos pequenos em esôfago de Barrett (omeprazol 20 mg duas vezes ao dia) e um estudo pediátrico prospectivo avaliaram o refluxo biliar, mas mostraram redução de medidas relacionadas ao refluxo, não um benefício claro para o refluxo duodenogástrico como doença.

Além disso, estudos em ratos sugerem que o bloqueio ácido na presença de refluxo duodenogástrico pode potencializar o crescimento da mucosa e a carcinogênese gástrica, um sinal de segurança relevante. A pontuação elevada do TxGNN para obstrução duodenal (0,9964) é uma previsão computacional do modelo de aprendizado profundo, podendo refletir similaridades aprendidas entre doenças relacionadas, e não evidência biológica; ela não substitui evidência clínica.

## Evidências de Ensaios Clínicos

| Número do Ensaio | Fase | Status | Participantes | Principais Achados |
|---------|------|------|------|---------|
| [NCT02685150](https://clinicaltrials.gov/study/NCT02685150) | N/A | Concluído | 157 | Estudo diagnóstico de imagem endoscópica tri-modal para diferenciar dispepsia funcional de doença do refluxo. Não testa omeprazol como tratamento; fornece apenas contexto. |

## Evidências da Literatura

| PMID | Ano | Tipo | Periódico | Principais Achados |
|------|-----|------|------|---------|
| [10994616](https://pubmed.ncbi.nlm.nih.gov/10994616/) | 2000 | Estudo clínico pequeno | Scand J Gastroenterol | Efeito do omeprazol sobre o refluxo duodenogástrico antral em esôfago de Barrett; sugere possível redução do refluxo. |
| [9824338](https://pubmed.ncbi.nlm.nih.gov/9824338/) | 1998 | Estudo clínico pequeno | Gut | Omeprazol 20 mg duas vezes ao dia e refluxo biliar duodenogástrico e duodenogastroesofágico em esôfago de Barrett. |
| [16641575](https://pubmed.ncbi.nlm.nih.gov/16641575/) | 2006 | Estudo prospectivo pediátrico | J Pediatr Gastroenterol Nutr | Efeito de inibidor da bomba de prótons (omeprazol) sobre o refluxo biliar esofágico em crianças. |
| [18679668](https://pubmed.ncbi.nlm.nih.gov/18679668/) | 2008 | Revisão | Eur J Clin Pharmacol | Atualização sobre uso clínico e farmacocinética dos inibidores da bomba de prótons. |
| [12836018](https://pubmed.ncbi.nlm.nih.gov/12836018/) | 2003 | Série clínica | Eur J Pediatr | Refluxo duodenogástrico primário em seis crianças e adolescentes com sintomas atípicos, sem resposta a antiácidos. |
| [8076761](https://pubmed.ncbi.nlm.nih.gov/8076761/) | 1994 | Observacional | Gastroenterology | Relação entre pH, refluxo duodenogastroesofágico e esôfago de Barrett. |
| [10389684](https://pubmed.ncbi.nlm.nih.gov/10389684/) | 1999 | Estudo animal (sinal de segurança) | Dig Dis Sci | Em ratos, o bloqueio ácido com omeprazol promoveu a carcinogênese gástrica induzida por refluxo duodenogástrico. |
| [8943968](https://pubmed.ncbi.nlm.nih.gov/8943968/) | 1996 | Estudo animal (sinal de segurança) | Dig Dis Sci | Refluxo duodenogástrico estimula o crescimento da mucosa do trato digestivo superior, potencializado pelo bloqueio ácido. |
| [33027361](https://pubmed.ncbi.nlm.nih.gov/33027361/) | 2020 | Estudo animal | Acta Cir Bras | Investigação do efeito protetor do omeprazol contra adenocarcinoma gástrico em ratos com refluxo duodenogástrico. |

## Citotoxicidade

Não aplicável: omeprazol não é antineoplásico, portanto esta seção foi omitida.

<!-- review:begin br-lt-20261225-omeprazole-1 -->

## Ensaios clínicos registrados no Brasil

Esta tabela lista os ensaios clínicos intervencionais registrados no ClinicalTrials.gov que indicam Omeprazole como intervenção estudada e que têm pelo menos um centro de pesquisa no Brasil. Ela não é a mesma coisa que a seção “Evidências de Ensaios Clínicos” desta página: aquela seção trata dos ensaios das indicações previstas pelo modelo, sem filtro de país, enquanto esta tabela responde se o medicamento tem ensaios registrados no Brasil. Os títulos dos ensaios e os nomes dos centros são transcritos do registro e não foram traduzidos. O registro de um ensaio não é evidência de que o medicamento funcione para aquela indicação e não altera o nível de evidência nem a recomendação desta página.

| Número de registro | Título do ensaio | Fase | Situação | Participantes | Centro de pesquisa no Brasil | Período |
|------|------|------|------|------|------|------|
| [NCT00141102](https://clinicaltrials.gov/study/NCT00141102) | Study Of Celecoxib Or Diclofenac And Omeprazole For Gastrointestinal (GI) Safety In High GI Risk Patients With Arthritis | Phase 4 | Completed | 4484 | Pfizer Investigational Site | 2005-10 – 2009-05 |
| [NCT02730026](https://clinicaltrials.gov/study/NCT02730026) | Comparison of the Clinical Efficacy of Ketoprofen, Associated or Not With Omeprazole in Lower Third Molar Removal | Phase 4 | Completed | 50 | University of Sao Paulo | 2015-06 – 2017-03 |
| [NCT01661101](https://clinicaltrials.gov/study/NCT01661101) | Management of Myocardial Injury After Noncardiac Surgery Trial | Phase 3 | Completed | 1754 | Hospital Maternidade · Sociendade Hospitalar Angelina Caron · Hospital Lifecenter e mais 3 | 2013-01 – 2018-03-01 |
| [NCT05646862](https://clinicaltrials.gov/study/NCT05646862) | A Study Evaluating the Efficacy and Safety of Inavolisib Plus Fulvestrant Compared With Alpelisib Plus Fulvestrant in Participants With HR-Positive, H… | Phase 3 | Recruiting | 420 | Hospital da Bahia · Instituto D?Or de Pesquisa e Ensino ? Hospital DF STAR · NUPEC e mais 9 | 2023-06-07 – 2029-03-30 |
| [NCT00404534](https://clinicaltrials.gov/study/NCT00404534) | Helicobacter Eradication Relief of Dyspeptic Symptoms | Phase 3 | Completed | 407 | Hospital de Clinicas de Porto Alegre | 2006-10 – 2009-06 |
| [NCT01471925](https://clinicaltrials.gov/study/NCT01471925) | Study Comparing Esomeprazole Associated With Sodium Bicarbonate From Eurofarma and Esomeprazole in Treatment of Gastroesophageal Reflux Disease ESOBIC | Phase 3 | Withdrawn | 0 | Instituto Goiano de Gastroenterologia · Centro de pesquisa Clínica do Serviço de gastroenterologia · Mãe de Deus Center e mais 3 | – |
| [NCT02609386](https://clinicaltrials.gov/study/NCT02609386) | IRX-2 Regimen in Patients With Newly Diagnosed Stage II, III, or IVA Squamous Cell Carcinoma of the Oral Cavity | Phase 2 | Completed | 105 | Hospital Erasto Gaertner · Instituto Goiano de Oncologia e Hematologia (INGOH) · Instituto do Câncer de Londrina e mais 4 | 2016-01-11 – 2022-02-28 |
| [NCT01408849](https://clinicaltrials.gov/study/NCT01408849) | Use of Maytenus Ilicifolia in the Treatment of Dyspepsia | Phase 2 | Terminated | 4 | Hospital das Clinicas FMRP-USP | 2015-02 – 2016-01 |
| [NCT05487235](https://clinicaltrials.gov/study/NCT05487235) | A Study to Evaluate the Safety, Pharmacokinetics, and Activity of GDC-1971 in Combination With Atezolizumab in Participants With Locally Advanced or M… | Phase 1 | Completed | 57 | Liga Paranaense de Combate Ao Cancer - Hospital Erasto Gaertner · Hospital de Clinicas de Porto Alegre HCPA PPDS · ONCOSITE Centro de Pesquisa Clínica Em Oncologia e mais 5 | 2022-08-17 – 2025-06-23 |

Fonte: ClinicalTrials.gov (filtro AREA[LocationCountry]Brazil AND AREA[StudyType]INTERVENTIONAL); 9 registros encontrados, 9 exibidos, em ordem de fase e número de participantes. Consultado em 2026-12-25.

<!-- review:end br-lt-20261225-omeprazole-1 -->

## Informações de Comercialização no Brasil

<!-- licenses:begin -->

| Registro | Produto | Empresa detentora | Situação |
|------|------|------|------|
| 100430730 | OMEPRAZOL SÓDICO | EUROFARMA LABORATORIOS S.A. | Ativo |
| 100630259 | OMEPRAZOL | INSTITUTO BIOCHIMICO INDÚSTRIA FARMACÊUTICA LTDA | Ativo |
| 102350616 | OMEPRAZOL | EMS S/A | Ativo |
| 102980327 | OMEPRAZOL SÓDICO | CRISTÁLIA PRODUTOS QUÍMICOS FARMACÊUTICOS LTDA. | Ativo |
| 102980354 | OMEPRAZOL | CRISTÁLIA PRODUTOS QUÍMICOS FARMACÊUTICOS LTDA. | Ativo |
| 103700357 | OMEPRAZOL | LABORATÓRIO TEUTO BRASILEIRO S/A | Ativo |
| 103700675 | TEUTOZOL | LABORATÓRIO TEUTO BRASILEIRO S/A | Ativo |
| 103700771 | OMEPRAZOL SÓDICO | LABORATÓRIO TEUTO BRASILEIRO S/A | Ativo |
| 104810140 | OMEPRAZOL | 1FARMA INDUSTRIA FARMACEUTICA LTDA | Ativo |
| 104810141 | NEPRAZOL GASTRO | 1FARMA INDUSTRIA FARMACEUTICA LTDA | Ativo |
| 104971196 | UNIPRAZOL | UNIÃO QUÍMICA FARMACÊUTICA NACIONAL S/A | Ativo |
| 105350172 | OMEPRAZOL | LABORATÓRIO GLOBO SA | Ativo |
| 105350178 | NOVOPRAZOL | LABORATÓRIO GLOBO SA | Ativo |
| 105710083 | OMOPREL | BELFAR LTDA | Ativo |
| 105730216 | GASTRIUM | ACHÉ LABORATÓRIOS FARMACÊUTICOS S.A | Ativo |
| 105730282 | OMEPRAMIX | ACHÉ LABORATÓRIOS FARMACÊUTICOS S.A | Ativo |
| 105730544 | OMEPRAZOL | ACHÉ LABORATÓRIOS FARMACÊUTICOS S.A | Ativo |
| 105830969 | OMEPRAZOL | GERMED FARMACEUTICA LTDA | Ativo |
| 113430173 | OMEPRAZOL | HIPOLABOR FARMACEUTICA LTDA | Ativo |
| 115600174 | EUPEPT | CIFARMA CIENTÍFICA FARMACÊUTICA LTDA | Ativo |
| 115600184 | OMEPRAZOL | CIFARMA CIENTÍFICA FARMACÊUTICA LTDA | Ativo |
| 116370096 | OPRAZON | BLAU FARMACÊUTICA S.A. | Ativo |
| 116370165 | OMEPRAZOL SÓDICO | BLAU FARMACÊUTICA S.A. | Ativo |
| 118190233 | LOZEPREL | MULTILAB INDUSTRIA E COMERCIO DE PRODUTOS FARMACEU | Ativo |
| 118190267 | OMEPRAZOL | MULTILAB INDUSTRIA E COMERCIO DE PRODUTOS FARMACEU | Ativo |
| 118190417 | OMEPRAZOL | MULTILAB INDUSTRIA E COMERCIO DE PRODUTOS FARMACEU | Ativo |
| 125680337 | PRATIPRAZOL | PRATI DONADUZZI & CIA LTDA | Ativo |
| 125680345 | OMEPRAZOL | PRATI DONADUZZI & CIA LTDA | Ativo |
| 141070007 | ELPRAZOL | PHARLAB INDÚSTRIA FARMACÊUTICA S.A. | Ativo |
| 141070618 | OMEPRAZOL | PHARLAB INDÚSTRIA FARMACÊUTICA S.A. | Ativo |

A tabela mostra até 30 registros (os ativos primeiro), de 128 registros nos dados. A lista completa está na consulta de medicamentos da ANVISA (https://consultas.anvisa.gov.br/#/medicamentos/).

<!-- licenses:end -->

<!-- review:begin br-lf-20261225-omeprazole-1 -->

## Resumo dos fatos dos registros no Brasil

Esta tabela é gerada pelo programa a partir dos dados abertos de medicamentos da ANVISA usados neste relatório. Os dados de Omeprazole têm 128 registros: 39 vigente(s) e 89 cancelado(s). Os números da tabela contam apenas os registros vigentes, e o texto da coluna de itens é transcrito da ANVISA, sem tradução.

| Categoria | Item (como consta na ANVISA) | Registros vigentes |
|------|------|------|
| Classe terapêutica | ANTIULCEROSOS | 33 |
| Classe terapêutica | ANTIACIDOS E ANTIULCEROSOS | 2 |
| Classe terapêutica | INIBIDORES DA BOMBA DE PRÓTONS | 2 |
| Classe terapêutica | ANTIACIDOS E ANTIULCEROSOS SIMPLES | 1 |
| Classe terapêutica | ANTIACIDOS E ANTIULCEROSOS ASSOCIADOS | 1 |
| Categoria regulatória | Genérico | 22 |
| Categoria regulatória | Similar | 16 |
| Categoria regulatória | Novo | 1 |
| Composição | Monofármaco | 37 |
| Composição | Associação | 2 |
| Empresa detentora | 17159229000176 - LABORATÓRIO TEUTO BRASILEIRO S/A | 3 |
| Empresa detentora | 60659463002992 - ACHÉ LABORATÓRIOS FARMACÊUTICOS S.A | 3 |
| Empresa detentora | 92265552000905 - MULTILAB INDUSTRIA E COMERCIO DE PRODUTOS FARMACEUTICOS LTDA | 3 |
| Empresa detentora | 44734671000151 - CRISTÁLIA PRODUTOS QUÍMICOS FARMACÊUTICOS LTDA. | 2 |
| Empresa detentora | 48113906000149 - 1FARMA INDUSTRIA FARMACEUTICA LTDA | 2 |
| Empresa detentora | mais 18 itens | 26 |

Fonte: dados abertos de medicamentos da ANVISA, conforme os dados usados neste relatório; contagem sobre 39 registros vigentes. O programa recalcula esta tabela sempre que os dados de registro mudam. Consultado em 2026-12-25.

<!-- review:end br-lf-20261225-omeprazole-1 -->

## Considerações de Segurança

- **Contraindicações segundo o grafo de conhecimento (não é texto de bula)**: insuficiência hepática, doença hepática, doença da vesícula biliar, insuficiência cardíaca congestiva, osteoporose, osteoporose pós-menopausa, fratura óssea e gastrite atrófica crônica.
- **Sinal de segurança pré-clínico**: em modelos animais, o bloqueio ácido na presença de refluxo duodenogástrico potencializou o crescimento da mucosa e a carcinogênese.
- **Interações medicamentosas** (100 interações registradas; exemplos da lista consultada):
  - **Maior gravidade**: acalabrutinibe, atazanavir.
  - **Moderada**: hidroclorotiazida, alprazolam, anfotericina B (incluindo formulações lipídicas), amicacina, anfetamina, anagrelida, fenofibrato, apalutamida, armodafinila, atorvastatina, abametapir (tópico).
  - **Menor**: lidocaína, nifedipino, ambrisentana, ácido acetilsalicílico.

Para advertências e contraindicações oficiais, consulte a bula.

## Conclusão e Próximos Passos

**Decisão: Hold**

**Justificativa:**
Há um sinal de segurança (carcinogênese em modelos animais). A pontuação alta do modelo, isoladamente, não sustenta avanço.

**Para prosseguir, é necessário:**
- Obter e analisar a bula aprovada pela ANVISA (advertências e contraindicações), lacuna que bloqueia a triagem de segurança.
- Complementar os dados de mecanismo de ação (consulta ao DrugBank).
- Confirmar a situação regulatória do omeprazol no Brasil.
- Realizar ensaios clínicos randomizados que avaliem desfechos de refluxo duodenogástrico (sintomas, exposição biliar, histologia da mucosa).
- Avaliar o risco de carcinogênese gástrica com o bloqueio ácido prolongado nesse contexto.

<!-- review:begin br-lic-20261106-omeprazole-1 -->

> **Correção de verificação (2026-11-06)**: Texto original: “Confirmar a situação regulatória do omeprazol no Brasil, já que os dados compilados indicam 0 registros.” Removido: o número ou a situação dos registros informado não correspondia aos dados de registro (dados abertos de medicamentos da ANVISA, em 2026-11-06). Os números atualizados de registros estão no resumo rápido e nas informações de comercialização. Fonte: [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv).

<!-- review:end br-lic-20261106-omeprazole-1 -->

---

**Nota sobre a segunda previsão (obstrução duodenal; pontuação TxGNN 0,9964; nível L4; recomendação Hold):** a obstrução duodenal é uma condição principalmente mecânica, tratada com dilatação endoscópica ou cirurgia. O omeprazol poderia ter apenas papel de apoio indireto na cicatrização de úlceras. A literatura disponível se limita a relatos de caso e revisões, e o único ensaio (NCT00557921, Fase 3, encerrado, clopidogrel + omeprazol para eventos gastrointestinais) não avalia obstrução. Esta direção é menos sustentada que a primeira.

<!-- review:begin log -->

## Registro de verificação

Abaixo está o registro de verificação desta página: afirmações conferidas com os dados oficiais de registro (dados abertos de medicamentos da ANVISA). As correções se limitam a fatos básicos; as previsões do modelo, os níveis de evidência e as conclusões não foram reescritos. A frase que dizia não haver dados sobre o mecanismo de ação foi substituída por um trecho da bula oficial ou da base de dados citada (com tradução não oficial).

| Data da verificação | Item | Ação | Fonte |
|------|------|------|------|
| 2026-11-06 | Removido: “já que os dados compilados indicam 0 registros” | Corrigido (revisado em 2026-11-24; versão anterior guardada no registro) | [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-11-19 | Frase “não há dados sobre o mecanismo de ação” substituída por trecho da bula dos EUA | Frase sobre a falta de dados do mecanismo de ação substituída por um trecho com fonte | [DailyMed: Prilosec (omeprazole magnesium) prescribing information, Covis Pharma US, Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b6761f84-53ac-4745-a8c8-1e5427d7e179) |
| 2026-12-25 | Resumo dos fatos dos registros da ANVISA no Brasil (contagem sobre 39 registros vigentes) | Seção com fontes acrescentada | [ANVISA — dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-12-25 | Ensaios registrados no Brasil: 9 (selecionados no ClinicalTrials.gov pelo país do centro de pesquisa) | Seção com fontes acrescentada | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Aviso de isenção de responsabilidade

Este conteúdo é apenas para fins de pesquisa e não constitui aconselhamento médico.
É necessária validação clínica antes de qualquer aplicação clínica.

---


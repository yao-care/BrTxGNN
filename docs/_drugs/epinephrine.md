---
layout: default
title: Epinephrine
parent: Apenas Predição do Modelo (L5)
nav_order: 292
evidence_level: L5
indication_count: 3
last_modified_at: 2026-11-24
description: "Epinephrine: nova indicação prevista, Doença pulmonar obstrutiva (Obstructive Lung Disease) (nível de evidência L5). Indicação original: Vasoconstritores e hipertensores"
monitor_inn: "epinephrine"
predicted_indications: ["obstructive lung disease", "Rienhoff syndrome", "respiratory malformation"]
---

# Epinephrine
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

## Epinefrina: De vasoconstritor e anestésico local para doença pulmonar obstrutiva
{: .text-alpha }

## Resumo em Uma Frase

A epinefrina (adrenalina) foi originalmente registrada no Brasil como vasoconstritor/hipertensor, medicamento com ação no miocárdio e componente de anestésicos locais.
O modelo TxGNN prevê que pode ser eficaz para **doença pulmonar obstrutiva (obstructive lung disease)**,
atualmente com **15 ensaios clínicos** e **20 publicações** apoiando esta direção. Vale notar que o uso inalatório em asma já é estabelecido, de modo que a previsão se aproxima de uma indicação conhecida, e não de um reposicionamento propriamente dito.

## Visão Geral Rápida

| Item | Conteúdo |
|------|------|
| Indicação Original | Vasoconstritores e hipertensores |
| Nova Indicação Prevista | Doença pulmonar obstrutiva (Obstructive Lung Disease) |
| Pontuação de Previsão TxGNN | 0,9971 |
| Nível de Evidência | L5 |
| Situação no Mercado Brasileiro | Comercializado (registros ativos: 16 de 16) |
| Número de Registros | 16 (ativos: 16) |
| Decisão Recomendada | Proceed with Guardrails |

## Por que Esta Previsão é Razoável?

Segundo a seção “Mechanism of Action” da bula aprovada pela FDA dos EUA (Prescribing Information) para Epinephrine (tradução não oficial): “A epinefrina atua tanto nos receptores alfa-adrenérgicos quanto nos beta-adrenérgicos. Por meio de sua ação nos receptores alfa-adrenérgicos, a epinefrina atenua a vasodilatação e o aumento da permeabilidade vascular que ocorrem durante a anafilaxia, os quais podem levar à perda de volume de líquido intravascular e à hipotensão.” Texto original em inglês: "Epinephrine acts on both alpha and beta-adrenergic receptors. Through its action on alpha-adrenergic receptors, epinephrine lessens the vasodilation and increased vascular permeability that occurs during anaphylaxis, which can lead to loss of intravascular fluid volume and hypotension." ([DailyMed: Auvi-Q (epinephrine) prescribing information, Sportpharm LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=5f40988b-8365-4f7b-84d1-b88e053725cf), versão de 2026-09-18; acessado em 2026-11-19). Segundo informações conhecidas, a epinefrina é um agonista adrenérgico não seletivo (alfa e beta). A estimulação dos receptores beta-2 relaxa a musculatura lisa brônquica e provoca broncodilatação, enquanto o efeito alfa-1 reduz o edema da mucosa das vias aéreas.

A indicação original (ação vasoconstritora e cardíaca) e a nova indicação compartilham a mesma base farmacológica: a ativação de receptores adrenérgicos. Isso torna a aplicação em doenças obstrutivas reversíveis das vias aéreas, como asma e bronquiolite, mecanisticamente direta.

Ressalva importante: a epinefrina inalatória para asma (Primatene Mist, E004) já é um uso estabelecido. Para bronquiolite, as evidências são mistas: revisões Cochrane e metanálises em rede indicam benefício limitado ou inconsistente, principalmente em desfechos de curto prazo.

## Evidências de Ensaios Clínicos

Foram listados os 10 ensaios mais relevantes, priorizando os de maior grau de relevância.

| Número do Ensaio | Fase | Status | Participantes | Principais Achados |
|---------|------|------|------|---------|
| [NCT01357642](https://clinicaltrials.gov/study/NCT01357642) | Phase 3 | Concluído | 373 | Eficácia e segurança de 12 semanas da epinefrina inalatória HFA-MDI vs. placebo e Primatene Mist em adolescentes e adultos com asma |
| [NCT01476904](https://clinicaltrials.gov/study/NCT01476904) | Phase 3 | Concluído | 208 | Extensão de segurança de 3 meses (duplo-cego) da epinefrina inalatória E004 em asma |
| [NCT01460511](https://clinicaltrials.gov/study/NCT01460511) | Phase 3 | Concluído | 70 | E004 vs. placebo por 4 semanas em crianças de 4 a 11 anos com asma |
| [NCT01737905](https://clinicaltrials.gov/study/NCT01737905) | Phase 3 | Concluído | 28 | Dose única de E004 em crianças com asma (cruzado, duplo-cego); amostra pequena |
| [NCT01705964](https://clinicaltrials.gov/study/NCT01705964) | Phase 4 | Concluído | 49 | Epinefrina intramuscular como adjuvante de broncodilatadores β2 em exacerbação grave de asma pediátrica |
| [NCT01834820](https://clinicaltrials.gov/study/NCT01834820) | Phase 4 | Concluído | 120 | Epinefrina, dexametasona e solução salina hipertônica em bronquiolite; o desenho combinado dificulta atribuir o efeito à epinefrina |
| [NCT00817466](https://clinicaltrials.gov/study/NCT00817466) | Phase 4 | Desconhecido | 500 | Comparação de tratamentos inalatórios em lactentes com bronquiolite aguda |
| [NCT01255709](https://clinicaltrials.gov/study/NCT01255709) | Phase 2 | Concluído | 24 | Estudo farmacocinético do inalador de epinefrina em voluntários saudáveis (não é estudo de eficácia) |
| [NCT04207840](https://clinicaltrials.gov/study/NCT04207840) | Phase 4 | Concluído | 28 | Exposição sistêmica do Primatene Mist vs. epinefrina intramuscular e ProAir em adultos saudáveis |
| [NCT00114478](https://clinicaltrials.gov/study/NCT00114478) | N/A | Desconhecido | 600 | Epinefrina vs. albuterol em bronquiolite |

## Evidências da Literatura

Foram priorizados ensaios randomizados e revisões sistemáticas.

| PMID | Ano | Tipo | Periódico | Principais Achados |
|------|-----|------|------|---------|
| [35093318](https://pubmed.ncbi.nlm.nih.gov/35093318/) | 2022 | RCT | The Journal of Pediatrics | Corticosteroides sistêmicos associados a epinefrina nebulizada vs. cuidado padrão, quanto à duração do suporte de pressão positiva em bronquiolite na terapia intensiva pediátrica |
| [33893229](https://pubmed.ncbi.nlm.nih.gov/33893229/) | 2021 | Metanálise em rede | Pediatrics | Comparação da eficácia de intervenções para bronquiolite em atendimento agudo |
| [21678340](https://pubmed.ncbi.nlm.nih.gov/21678340/) | 2011 | Revisão sistemática (Cochrane) | Cochrane Database Syst Rev | Epinefrina para bronquiolite; broncodilatadores têm eficácia incerta |
| [14974006](https://pubmed.ncbi.nlm.nih.gov/14974006/) | 2004 | Revisão sistemática (Cochrane) | Cochrane Database Syst Rev | Versão anterior da revisão sobre epinefrina em bronquiolite |
| [35953216](https://pubmed.ncbi.nlm.nih.gov/35953216/) | 2022 | Revisão | Emerg Med Clin North Am | Avaliação e manejo de exacerbações de asma e DPOC no pronto-socorro |
| [30488718](https://pubmed.ncbi.nlm.nih.gov/30488718/) | 2019 | Revisão | Expert Rev Respir Med | Papel da epinefrina racêmica, corticosteroides, salina hipertônica e oxigenoterapia de alto fluxo na bronquiolite |
| [23393929](https://pubmed.ncbi.nlm.nih.gov/23393929/) | 2012 | Revisão | Duodecim | Bronquiolite em lactentes; inalações de epinefrina racêmica quando necessário |
| [21157348](https://pubmed.ncbi.nlm.nih.gov/21157348/) | 2011 | Revisão | Curr Opin Pediatr | Nenhuma terapia mostrou alterar de forma conclusiva o curso da bronquiolite |
| [20876171](https://pubmed.ncbi.nlm.nih.gov/20876171/) | 2010 | Análise de custo-efetividade | Pediatrics | Custo-efetividade de epinefrina e dexametasona em bronquiolite |
| [11940264](https://pubmed.ncbi.nlm.nih.gov/11940264/) | 2002 | Revisão clínica | Critical Care | Asma grave e estado de mal asmático |

<!-- review:begin br-lt-20261225-epinephrine-1 -->

## Ensaios clínicos registrados no Brasil

Esta tabela lista os ensaios clínicos intervencionais registrados no ClinicalTrials.gov que indicam Epinephrine como intervenção estudada e que têm pelo menos um centro de pesquisa no Brasil. Ela não é a mesma coisa que a seção “Evidências de Ensaios Clínicos” desta página: aquela seção trata dos ensaios das indicações previstas pelo modelo, sem filtro de país, enquanto esta tabela responde se o medicamento tem ensaios registrados no Brasil. Os títulos dos ensaios e os nomes dos centros são transcritos do registro e não foram traduzidos. O registro de um ensaio não é evidência de que o medicamento funcione para aquela indicação e não altera o nível de evidência nem a recomendação desta página.

| Número de registro | Título do ensaio | Fase | Situação | Participantes | Centro de pesquisa no Brasil | Período |
|------|------|------|------|------|------|------|
| [NCT02238288](https://clinicaltrials.gov/study/NCT02238288) | Randomized Clinical Trial With Aminocaproic Acid in the Prevention of Exodontic Bleeding in Anticoagulants Patients | Phase 4 | Unknown | 154 | Clementino Fraga Filho University Hospital | 2013-12 – 2015-07 |
| [NCT01616069](https://clinicaltrials.gov/study/NCT01616069) | Assessment of Hemodynamic Response in Cardiopulmonary Bypass Graft After Cardiopulmonary Bypass Using Transesophegeal Echocardiography | Phase 4 | Completed | 81 | National Institute of Cardiology / Ministry of Health | 2012-02 – 2013-12 |
| [NCT01912755](https://clinicaltrials.gov/study/NCT01912755) | Anesthetic Efficacy of Articaine and Lidocaine in Lower Molars With Irreversible Pulpits | Phase 4 | Completed | 50 | Piracicaba Dental School - UNICAMP | 2010-02 – 2011-01 |
| [NCT01719978](https://clinicaltrials.gov/study/NCT01719978) | Hemodynamic and Electrocardiographic Effects of Hyaluronidase Associated With Local Anaesthetics | Phase 4 | Completed | 20 | Stomatology Department, FOUSP | 2007-10 – 2011-12 |
| [NCT02422823](https://clinicaltrials.gov/study/NCT02422823) | Anesthetic Efficacy of 1,8mL and 3,6mL of Articaine in Inferior Alveolar Nerve Block in Irreversible Pulpitis | N/A | Completed | 90 | Faculdade de Odontologia da USP | 2015-04 – 2016-06 |
| [NCT02228083](https://clinicaltrials.gov/study/NCT02228083) | Dental Anesthesia in Heart Failure Patients | N/A | Unknown | 70 | Instituto do Coração HCFMUSP | 2014-09 – 2017-09 |
| [NCT06128590](https://clinicaltrials.gov/study/NCT06128590) | Photobiomodulation for Controlling Pre-Local Anesthetic Injection Pain | N/A | Completed | 50 | Anna Carolina R.T. Horliana | 2023-02-15 – 2024-02-20 |
| [NCT02603198](https://clinicaltrials.gov/study/NCT02603198) | 2%-Mepivacaine With Two Different Vasoconstrictors Solutions in Third Molar Surgery a Comparative Study | N/A | Unknown | 30 | Maria Cristina Zindel Deboni | 2014-08 – 2016-07 |
| [NCT04153123](https://clinicaltrials.gov/study/NCT04153123) | Ophthalmic Artery Resistance Index After Peribulbar Block in the Presence of Epinephrine | N/A | Completed | 26 | Universidade Federal de Minas Gerais, Faculdade de Medicina, Departamento de Cirurgia. | 2013-12-01 – 2014-05-31 |

Fonte: ClinicalTrials.gov (filtro AREA[LocationCountry]Brazil AND AREA[StudyType]INTERVENTIONAL); 9 registros encontrados, 9 exibidos, em ordem de fase e número de participantes. Consultado em 2026-12-25.

<!-- review:end br-lt-20261225-epinephrine-1 -->

## Informações de Comercialização no Brasil

<!-- licenses:begin -->

| Registro | Produto | Situação |
|------|------|------|
| 101770016 | ALPHACAINE | Ativo |
| 101770022 | MEPIADRE | Ativo |
| 101770025 | ARTICAINE | Ativo |
| 102980072 | XYLESTESIN | Ativo |
| 102980160 | NOVABUPI | Ativo |
| 102980350 | NEOCAÍNA COM VASOCONSTRITOR | Ativo |
| 103870039 | HYPOCAÍNA | Ativo |
| 103870078 | EPINEFRINA | Ativo |
| 103870082 | HYFREN | Ativo |
| 104970207 | BUPSTESIC COM VASO | Ativo |
| 109930001 | MEPIVALEM AD | Ativo |
| 109930014 | LIDOSTESIM AD | Ativo |
| 109930015 | SEPTANEST | Ativo |
| 113430001 | ADREN | Ativo |
| 113430220 | ADREN PED | Ativo |
| 116370081 | EFRINALIN | Ativo |

<!-- licenses:end -->

<!-- review:begin br-lic-20261124b-epinephrine-1 -->

> **Correção de verificação (2026-11-24)**: Texto original: “; abaixo, os 5 principais” Removido: a frase descrevia quantos registros a tabela antiga mostrava; a tabela de registros desta seção agora é gerada por programa a partir dos dados abertos de medicamentos da ANVISA (os ativos primeiro), e os números atualizados estão no resumo rápido. Fonte: [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv).

<!-- review:end br-lic-20261124b-epinephrine-1 -->

<!-- review:begin br-lic-20261201s-epinephrine-1 -->

> **Correção de verificação (2026-12-01)**: Texto original: “Todos os 16 registros encontrados estão válidos.” Removidos números ou situação fixos dos registros (revisão de 2026-12-01): mudam com os dados semanais da ANVISA; os números e a situação atualizados estão no resumo rápido e na tabela de registros da seção de comercialização. Fonte: [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv).

<!-- review:end br-lic-20261201s-epinephrine-1 -->

<!-- review:begin br-lf-20261225-epinephrine-1 -->

## Resumo dos fatos dos registros no Brasil

Esta tabela é gerada pelo programa a partir dos dados abertos de medicamentos da ANVISA usados neste relatório. Os dados de Epinephrine têm 16 registros: 16 vigente(s) e 0 cancelado(s). Os números da tabela contam apenas os registros vigentes, e o texto da coluna de itens é transcrito da ANVISA, sem tradução.

| Categoria | Item (como consta na ANVISA) | Registros vigentes |
|------|------|------|
| Classe terapêutica | ANESTESICOS LOCAIS | 10 |
| Classe terapêutica | MEDICAMENTOS C/ ACAO NO MIOCARDIO | 3 |
| Classe terapêutica | VASOCONSTRITORES E HIPERTENSORES | 1 |

Fonte: dados abertos de medicamentos da ANVISA, conforme os dados usados neste relatório; contagem sobre 16 registros vigentes. O programa recalcula esta tabela sempre que os dados de registro mudam. Consultado em 2026-12-25.

<!-- review:end br-lf-20261225-epinephrine-1 -->

## Considerações de Segurança

- **Contraindicações (com base no grafo de conhecimento, não em texto de bula)**: o grafo de conhecimento do TxGNN associa a epinefrina a contraindicações em diversas condições, entre elas: hipertensão, doença arterial coronariana, infarto do miocárdio, fibrilação atrial, doença cardiovascular, hipertireoidismo, diabetes mellitus e cetoacidose diabética, glaucoma de ângulo fechado, epilepsia, doença hepática e renal, hiperplasia prostática benigna, miastenia gravis e insuficiência respiratória.
- **Interações Medicamentosas**: foram identificadas 385 interações. Entre as de gravidade **maior** estão amitriptilina e amoxapina (antidepressivos tricíclicos). Interações de gravidade moderada incluem betabloqueadores (acebutolol, atenolol, betaxolol), agonistas beta-2 (formoterol, salbutamol, arformoterol), estimulantes (anfetamina, metilfenidato, atomoxetina), antidiabéticos (acarbose, acetoexamida, albiglutida, alogliptina) e antipsicóticos (amissulprida, aripiprazol, asenapina).

Consulte a bula para advertências e contraindicações oficiais, pois os textos de bula da ANVISA não estavam disponíveis.

## Conclusão e Próximos Passos

**Decisão: Proceed with Guardrails**

**Justificativa:**
Há vários ensaios de Phase 3 concluídos com epinefrina inalatória em asma, o que sustenta o nível de evidência L1, e o mecanismo adrenérgico é diretamente plausível. Contudo, o medicamento já tem registros na ANVISA (situação e números atualizados no resumo rápido e na tabela de registros), as evidências em bronquiolite são inconsistentes e os dados de segurança de bula não estão disponíveis.

<!-- review:begin br-lic-20261201s-epinephrine-2 -->

> **Correção de verificação (2026-12-01)**: Texto original: “Contudo, os 16 registros brasileiros estão válidos e o medicamento é comercializado, as evidências” Removidos números ou situação fixos dos registros (revisão de 2026-12-01): mudam com os dados semanais da ANVISA; os números e a situação atualizados estão no resumo rápido e na tabela de registros da seção de comercialização. Fonte: [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv).

<!-- review:end br-lic-20261201s-epinephrine-2 -->

**Para prosseguir, é necessário:**
- Obter e analisar as bulas da ANVISA (advertências e contraindicações), etapa que bloqueia a triagem de segurança.
- Confirmar o mecanismo de ação em fonte consolidada (DrugBank).
- Estabelecer plano de monitoramento cardiovascular e de interações, em especial com antidepressivos tricíclicos e betabloqueadores.
- Distinguir o uso inalatório (asma) do uso em bronquiolite, cuja evidência é mista.

<!-- review:begin br-lic-20261106-epinephrine-1 -->

> **Correção de verificação (2026-11-06)**: Texto original: “Confirmar o mecanismo de ação em fonte consolidada (DrugBank). / Definir a situação regulatória: não há registro vigente no Brasil, e seria preciso verificar a via para uma formulação inalatória.” Removido: a afirmação de que os registros estariam cancelados, vencidos ou inválidos não correspondia aos dados de registro (dados abertos de medicamentos da ANVISA, em 2026-11-06). Os números atualizados de registros estão no resumo rápido e nas informações de comercialização. Fonte: [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv).

<!-- review:end br-lic-20261106-epinephrine-1 -->

<!-- review:begin log -->

## Registro de verificação

Abaixo está o registro de verificação desta página: afirmações conferidas com os dados oficiais de registro (dados abertos de medicamentos da ANVISA). As correções se limitam a fatos básicos; as previsões do modelo, os níveis de evidência e as conclusões não foram reescritos. A frase que dizia não haver dados sobre o mecanismo de ação foi substituída por um trecho da bula oficial ou da base de dados citada (com tradução não oficial).

| Data da verificação | Item | Ação | Fonte |
|------|------|------|------|
| 2026-11-06 | Removido: “Definir a situação regulatória: não há registro vigente no Brasil, e seria preciso verificar a via para uma formulação inalatória” | Corrigido (revisado em 2026-11-24; versão anterior guardada no registro) | [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-11-19 | Frase “não há dados sobre o mecanismo de ação” substituída por trecho da bula dos EUA | Frase sobre a falta de dados do mecanismo de ação substituída por um trecho com fonte | [DailyMed: Auvi-Q (epinephrine) prescribing information, Sportpharm LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=5f40988b-8365-4f7b-84d1-b88e053725cf) |
| 2026-11-24 | Removido: “; abaixo, os 5 principais” | Corrigido | [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-12-01 | „Todos os 16 registros encontrados estão válidos.“ → removido | Corrigido | [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-12-01 | „Contudo, os 16 registros brasileiros estão válidos e o medicamento é comercializado, as ev“ → „Contudo, o medicamento já tem registros na ANVISA (situação e números atualizados no resum“ | Corrigido | [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-12-25 | Resumo dos fatos dos registros da ANVISA no Brasil (contagem sobre 16 registros vigentes) | Seção com fontes acrescentada | [ANVISA — dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-12-25 | Ensaios registrados no Brasil: 9 (selecionados no ClinicalTrials.gov pelo país do centro de pesquisa) | Seção com fontes acrescentada | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Aviso de isenção de responsabilidade

Este conteúdo é apenas para fins de pesquisa e não constitui aconselhamento médico.
É necessária validação clínica antes de qualquer aplicação clínica.

---


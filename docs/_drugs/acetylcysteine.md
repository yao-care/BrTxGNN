---
layout: default
title: Acetylcysteine
parent: Evidência Alta (L1-L2)
nav_order: 22
evidence_level: L2
indication_count: 10
last_modified_at: 2026-11-24
description: "Acetylcysteine: nova indicação prevista, Doença trombótica (thrombotic disease) (nível de evidência L2). Indicação original: Expectorantes balsâmicos e mucolítico"
monitor_inn: "Acetylcysteine"
predicted_indications: ["thrombotic disease", "closed-angle glaucoma", "nasal cavity disease", "dry eye syndrome", "pharyngitis", "acute laryngopharyngitis", "tracheal disease", "transient ischemic attack (disease)", "laryngotracheitis", "angle-closure glaucoma"]
---

# Acetylcysteine
{: .fs-9 }

Nível de evidência: **L2** | Indicações previstas: **10** 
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

## Acetilcisteína: Do mucolítico à doença trombótica
{: .text-alpha }

## Resumo em Uma Frase

A acetilcisteína (N-acetilcisteína, NAC) foi originalmente registrada no Brasil como expectorante e mucolítico.
O modelo TxGNN prevê que ela pode ser eficaz para **doença trombótica (thrombotic disease)**,
atualmente com **7 ensaios clínicos** e **20 publicações** apoiando esta direção, com destaque para a microangiopatia trombótica associada a transplante e a púrpura trombocitopênica trombótica (PTT).

## Visão Geral Rápida

| Item | Conteúdo |
|------|------|
| Indicação Original | Expectorantes balsâmicos e mucolítico |
| Nova Indicação Prevista | Doença trombótica (thrombotic disease) |
| Pontuação de Previsão TxGNN | 0,9996 |
| Nível de Evidência | L2 |
| Situação no Mercado Brasileiro | Comercializado (registros ativos: 32 de 68) |
| Número de Registros | 68 (ativos: 32) |
| Decisão Recomendada | Proceed with Guardrails |

## Por que Esta Previsão é Razoável?

Segundo a seção “Mechanism of Action” da bula aprovada pela FDA dos EUA (Prescribing Information) para Acetylcysteine (tradução não oficial): “Demonstrou-se que a acetilcisteína reduz a extensão da lesão hepática após superdosagem de paracetamol. Doses de paracetamol de 150 mg/kg ou mais foram associadas a hepatotoxicidade. A acetilcisteína provavelmente protege o fígado mantendo ou restaurando os níveis de glutationa, ou atuando como substrato alternativo para a conjugação com o metabólito reativo do paracetamol e, assim, para sua destoxificação.” Texto original em inglês: "Acetylcysteine has been shown to reduce the extent of liver injury following acetaminophen overdose. Acetaminophen doses of 150 mg/kg or greater have been associated with hepatotoxicity. Acetylcysteine probably protects the liver by maintaining or restoring the glutathione levels, or by acting as an alternate substrate for conjugation with, and thus detoxification of, the reactive metabolite of acetaminophen." ([DailyMed: Acetadote (acetylcysteine) prescribing information, Cumberland Pharmaceuticals Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=472f158a-5ab9-4308-8e49-1116e6ea3d39), versão de 2025-04-30; acessado em 2026-11-19). Segundo informações conhecidas, a acetilcisteína é um composto com grupo tiol e agente redutor, e sua eficácia como mucolítico está estabelecida. Ela rompe pontes dissulfeto nas mucinas, o que explica a ação sobre o muco.

Essa mesma capacidade de reduzir pontes dissulfeto é a base da hipótese para doenças trombóticas. A NAC pode reduzir as pontes dissulfeto dos multímeros do fator de von Willebrand (VWF), diminuindo seu tamanho e sua capacidade de ligação às plaquetas. Além disso, atua como antioxidante, podendo reduzir a ativação plaquetária e a disfunção endotelial causadas pelo estresse oxidativo.

Esse mecanismo é mais relevante para microangiopatias mediadas por VWF, como a PTT e a microangiopatia trombótica associada a transplante (TA-TMA). Modelos pré-clínicos em camundongos e babuínos com PTT (PMID 28011677) sustentam essa lógica. A relação com a indicação original é, portanto, química e funcional (ação sobre dissulfetos), e não uma semelhança entre as doenças.

## Evidências de Ensaios Clínicos

| Número do Ensaio | Fase | Status | Participantes | Principais Achados |
|---------|------|------|------|---------|
| [NCT03252925](https://clinicaltrials.gov/study/NCT03252925) | Phase 3 | Concluído | 170 | Segurança e eficácia da NAC na TA-TMA pós-transplante de células-tronco hematopoéticas; resultados não disponibilizados nos dados compilados |
| [NCT07279610](https://clinicaltrials.gov/study/NCT07279610) | Phase 2/3 | Ativo, sem recrutamento | 44 | Estudo multicêntrico de braço único da NAC na TA-TMA; resultados pendentes |
| [NCT03636932](https://clinicaltrials.gov/study/NCT03636932) | Phase 2 | Concluído | 40 | RENACTIF: NAC para reduzir o fenótipo trombótico na insuficiência renal (ensaio randomizado, duplo-cego, cruzado); população substituta, provavelmente com desfechos de biomarcadores |
| [NCT01808521](https://clinicaltrials.gov/study/NCT01808521) | Early Phase 1 | Concluído | 3 | Estudo piloto de NAC intravenosa em suspeita de PTT; amostra pequena demais para conclusões de eficácia |
| [NCT04368598](https://clinicaltrials.gov/study/NCT04368598) | Phase 2 | Desconhecido | 44 | Dexametasona em altas doses + NAC em trombocitopenia imune (PTI) recém-diagnosticada; relevância indireta |
| [NCT03460808](https://clinicaltrials.gov/study/NCT03460808) | Phase 1/2 | Desconhecido | 200 | Atorvastatina + NAC + danazol em PTI refratária/recidivante; combinação dificulta atribuir efeito à NAC |
| [NCT05551624](https://clinicaltrials.gov/study/NCT05551624) | Early Phase 1 | Concluído | 15 | Atorvastatina + NAC sobre a contagem de plaquetas em PTI; relevância indireta |

## Evidências da Literatura

| PMID | Ano | Tipo | Periódico | Principais Achados |
|------|-----|------|------|---------|
| [41977015](https://pubmed.ncbi.nlm.nih.gov/41977015/) | 2026 | Revisão sistemática | J Clin Med | Terapia com NAC na PTT: revisão sistemática e avaliação crítica |
| [42338865](https://pubmed.ncbi.nlm.nih.gov/42338865/) | 2026 | Revisão sistemática | Cureus | NAC como terapia adjuvante na PTT refratária ou recidivante |
| [37311880](https://pubmed.ncbi.nlm.nih.gov/37311880/) | 2023 | Estudo de coorte | Ann Hematol | Associação entre NAC e mortalidade hospitalar na PTT adquirida; uso ainda controverso |
| [28011677](https://pubmed.ncbi.nlm.nih.gov/28011677/) | 2017 | Pré-clínico | Blood | NAC em modelos de PTT em camundongos e babuínos |
| [32243196](https://pubmed.ncbi.nlm.nih.gov/32243196/) | 2020 | Revisão | Expert Rev Hematol | Fármacos reposicionados e novos agentes na PTT, incluindo a NAC |
| [28416507](https://pubmed.ncbi.nlm.nih.gov/28416507/) | 2017 | Revisão | Blood | Panorama da PTT: fisiopatologia e tratamento |
| [33540569](https://pubmed.ncbi.nlm.nih.gov/33540569/) | 2021 | Revisão | J Clin Med | Fisiopatologia, diagnóstico e manejo da PTT |
| [28645643](https://pubmed.ncbi.nlm.nih.gov/28645643/) | 2017 | Revisão | Transfus Clin Biol | Manejo da PTT (troca plasmática e rituximabe) |
| [32614622](https://pubmed.ncbi.nlm.nih.gov/32614622/) | 2021 | Revisão | Platelets | Novas estratégias antiplaquetárias dirigidas a VWF e GPIb |
| [36410267](https://pubmed.ncbi.nlm.nih.gov/36410267/) | 2022 | Revisão | J Infect Public Health | NAC na COVID-19, incluindo o estado pró-trombótico |

<!-- review:begin br-lt-20261225-acetylcysteine-1 -->

## Ensaios clínicos registrados no Brasil

Esta tabela lista os ensaios clínicos intervencionais registrados no ClinicalTrials.gov que indicam Acetylcysteine como intervenção estudada e que têm pelo menos um centro de pesquisa no Brasil. Ela não é a mesma coisa que a seção “Evidências de Ensaios Clínicos” desta página: aquela seção trata dos ensaios das indicações previstas pelo modelo, sem filtro de país, enquanto esta tabela responde se o medicamento tem ensaios registrados no Brasil. Os títulos dos ensaios e os nomes dos centros são transcritos do registro e não foram traduzidos. O registro de um ensaio não é evidência de que o medicamento funcione para aquela indicação e não altera o nível de evidência nem a recomendação desta página.

| Número de registro | Título do ensaio | Fase | Situação | Participantes | Centro de pesquisa no Brasil | Período |
|------|------|------|------|------|------|------|
| [NCT03018236](https://clinicaltrials.gov/study/NCT03018236) | Effect of N-acetylcysteine on Alcohol and Cocaine Use Disorders: A Double-Blind Randomized Controlled Trial. | Phase 4 | Unknown | 100 | Hospital de Clinicas de Porto Alegre - Unidade Alvaro Alvim | 2017-01 – 2018-12 |
| [NCT01501110](https://clinicaltrials.gov/study/NCT01501110) | Effects of N-acetylcysteine on Low T3 Syndrome | Phase 4 | Completed | 83 | Hospital de Clínicas de Porto Alegre · Instituto de Cardiologia | 2011-11 – 2013-11 |
| [NCT02241876](https://clinicaltrials.gov/study/NCT02241876) | THE USE OF N-ACETYLCYSTEINE ATTENUATING CISPLATIN-INDUCED TOXICITIES BY OXIDATIVE STRESS | Phase 4 | Unknown | 60 | State University of Campinas - UNICAMP, Hospital das Clinicas | 2014-10 |
| [NCT07543458](https://clinicaltrials.gov/study/NCT07543458) | Treatments for Moderate and Severe Dengue | Phase 3 | Not Yet Recruiting | 8800 | Fundação de Medicina Tropical Doutor Heitor Vieira Dourado (FMT-HVD) · Centro de Pesquisa em Medicina Tropical de Rondônia (CEPEM) / SESAU RO and Hospital de Doenças Tropicais de Rondônia (CEMETRON) · National Institute of Infectious Diseases (INI), Oswaldo Cruz Foundation (FIOCRUZ) e mais 2 | 2027-03-01 – 2031-07-31 |
| [NCT00736866](https://clinicaltrials.gov/study/NCT00736866) | The Acetylcysteine for Contrast-Induced Nephropathy Trial | Phase 3 | Completed | 2300 | Hospital do Coração | 2008-08 – 2010-07 |
| [NCT04928495](https://clinicaltrials.gov/study/NCT04928495) | Clinical Trial With N-acetylcysteine and Bromhexine for COVID-19 | Phase 3 | Unknown | 219 | Núcleo de Biomedicina - NUBIMED | 2021-07-15 – 2022-06-09 |
| [NCT02124525](https://clinicaltrials.gov/study/NCT02124525) | N-acetylcysteine for Tobacco Smoking | Phase 3 | Unknown | 32 | Hospital das Clínicas da Universidade Estadual de Londrina (Londrina State University Clinical Hospital) | 2013-02 – 2014-05 |
| [NCT00870883](https://clinicaltrials.gov/study/NCT00870883) | N-acetylcysteine Plus Deferoxamine for Patients With Hypotension | Phase 2 | Completed | 81 | São José Hospital | 2009-03 – 2015-05 |
| [NCT04712435](https://clinicaltrials.gov/study/NCT04712435) | Efficacy of N-acetylcysteine Versus Placebo as Prophylaxis of Sinusoidal Obstruction Syndrome in Patients Undergoing Hematopoietic Stem Cell Transplan… | Phase 2 | Unknown | 80 | Jamilla Neves Cavalcante | 2021-04 – 2023-03-31 |
| [NCT01555970](https://clinicaltrials.gov/study/NCT01555970) | Efficacy Study of add-on Therapy With N-Acetylcysteine in Resistant Obsessive-compulsive Disorder | Phase 2 | Completed | 40 | Instituto de Psiquiatria do Hospital das Clínicas da Faculdade de Medicina da Universidade de São Paulo | 2012-03 – 2014-10 |
| [NCT04015557](https://clinicaltrials.gov/study/NCT04015557) | Effect of Acetaminophen and N-Acetylcysteine on Liver Metabolism on Homocystinuria | Phase 1/2 | Suspended | 10 | Hospital de Clínicas de Porto Alegre | 2022-02-11 – 2022-12-01 |
| [NCT00994305](https://clinicaltrials.gov/study/NCT00994305) | Protective Effect of N-acetylcysteine on Early Outcomes of Deceased Renal Transplant | N/A | Unknown | 74 | University of Sao Paulo General Hospital Kidney Transplant Unit | 2005-04 – 2009-12 |

Fonte: ClinicalTrials.gov (filtro AREA[LocationCountry]Brazil AND AREA[StudyType]INTERVENTIONAL); 17 registros encontrados, 12 exibidos, em ordem de fase e número de participantes. Consultado em 2026-12-25.

<!-- review:end br-lt-20261225-acetylcysteine-1 -->

## Informações de Comercialização no Brasil

O medicamento está comercializado. Principais registros:

<!-- review:begin br-lic-20261106-acetylcysteine-1 -->

> **Correção de verificação (2026-11-06)**: Texto original: “Foram encontrados 20 registros válidos; o medicamento está comercializado.” Removido: o número ou a situação dos registros informado não correspondia aos dados de registro (dados abertos de medicamentos da ANVISA, em 2026-11-06). Os números atualizados de registros estão no resumo rápido e nas informações de comercialização. Fonte: [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv).

<!-- review:end br-lic-20261106-acetylcysteine-1 -->

<!-- licenses:begin -->

| Registro | Produto | Empresa detentora | Situação |
|------|------|------|------|
| 100410133 | AMINOSTERIL N-HEPA 8% | FRESENIUS KABI BRASIL LTDA | Ativo |
| 100410159 | AMINOVEN 10% INFANT | FRESENIUS KABI BRASIL LTDA | Ativo |
| 100430771 | ACETILCISTEÍNA | EUROFARMA LABORATORIOS S.A. | Ativo |
| 100430772 | ACETILCISTEINA | EUROFARMA LABORATORIOS S.A. | Ativo |
| 100431294 | ACETILCISTEÍNA | EUROFARMA LABORATORIOS S.A. | Ativo |
| 100431371 | AIRES | EUROFARMA LABORATORIOS S.A. | Ativo |
| 100431437 | AIRES | EUROFARMA LABORATORIOS S.A. | Ativo |
| 100840075 | FLUIMUCIL | ZAMBON LABORATÓRIOS FARMACÊUTICOS LTDA. | Ativo |
| 102351286 | FLUITEÍNA | EMS S/A | Ativo |
| 102351342 | ACETILCISTEÍNA | EMS S/A | Ativo |
| 103700578 | PNEUMUCIL | LABORATÓRIO TEUTO BRASILEIRO S/A | Ativo |
| 103700580 | ACETILCISTEÍNA | LABORATÓRIO TEUTO BRASILEIRO S/A | Ativo |
| 104970006 | ACETILCISTEÍNA | UNIÃO QUÍMICA FARMACÊUTICA NACIONAL S/A | Ativo |
| 104971149 | FLUCISTEIN | UNIÃO QUÍMICA FARMACÊUTICA NACIONAL S/A | Ativo |
| 104971317 | ACETILCISTEINA | UNIÃO QUÍMICA FARMACÊUTICA NACIONAL S/A | Ativo |
| 104971505 | FLUCISTEIN | UNIÃO QUÍMICA FARMACÊUTICA NACIONAL S/A | Ativo |
| 105730648 | ACETILCISTEINA | ACHÉ LABORATÓRIOS FARMACÊUTICOS S.A | Ativo |
| 105830972 | ACETILCISTEÍNA | GERMED FARMACEUTICA LTDA | Ativo |
| 115600206 | PULMONARE | CIFARMA CIENTÍFICA FARMACÊUTICA LTDA | Ativo |
| 115600232 | ACETILCISTEÍNA | CIFARMA CIENTÍFICA FARMACÊUTICA LTDA | Ativo |
| 116370122 | BROMUC | BLAU FARMACÊUTICA S.A. | Ativo |
| 125680100 | ACETILCISTEÍNA | PRATI DONADUZZI & CIA LTDA | Ativo |
| 125680127 | ACETILCISTEÍNA | PRATI DONADUZZI & CIA LTDA | Ativo |
| 125680383 | ANCYPE | PRATI DONADUZZI & CIA LTDA | Ativo |
| 135690281 | NAC | EMS SIGMA PHARMA LTDA | Ativo |
| 154230108 | ACETILCISTEÍNA | GEOLAB INDÚSTRIA FARMACÊUTICA S/A | Ativo |
| 154230140 | CISTEIL | GEOLAB INDÚSTRIA FARMACÊUTICA S/A | Ativo |
| 154230289 | ACETILCISTEÍNA | GEOLAB INDÚSTRIA FARMACÊUTICA S/A | Ativo |
| 155840185 | CETILPLEX | BRAINFARMA INDÚSTRIA QUÍMICA E FARMACÊUTICA S.A | Ativo |
| 155840519 | ACETILCISTEÍNA | BRAINFARMA INDÚSTRIA QUÍMICA E FARMACÊUTICA S.A | Ativo |

A tabela mostra até 30 registros (os ativos primeiro), de 68 registros nos dados. A lista completa está na consulta de medicamentos da ANVISA (https://consultas.anvisa.gov.br/#/medicamentos/).

<!-- licenses:end -->

<!-- review:begin br-lf-20261225-acetylcysteine-1 -->

## Resumo dos fatos dos registros no Brasil

Esta tabela é gerada pelo programa a partir dos dados abertos de medicamentos da ANVISA usados neste relatório. Os dados de Acetylcysteine têm 68 registros: 32 vigente(s) e 36 cancelado(s). Os números da tabela contam apenas os registros vigentes, e o texto da coluna de itens é transcrito da ANVISA, sem tradução.

| Categoria | Item (como consta na ANVISA) | Registros vigentes |
|------|------|------|
| Classe terapêutica | EXPECTORANTES BALSAMICOS E MUCOLITICO | 30 |
| Classe terapêutica | NUTRIENTES PARENTERAIS | 2 |
| Categoria regulatória | Genérico | 16 |
| Categoria regulatória | Similar | 13 |
| Categoria regulatória | Específico | 2 |
| Categoria regulatória | Novo | 1 |
| Composição | Monofármaco | 30 |
| Composição | Associação | 2 |
| Empresa detentora | 61190096000192 - EUROFARMA LABORATORIOS S.A. | 5 |
| Empresa detentora | 60665981000118 - UNIÃO QUÍMICA FARMACÊUTICA NACIONAL S/A | 4 |
| Empresa detentora | 73856593000166 - PRATI DONADUZZI & CIA LTDA | 3 |
| Empresa detentora | 03485572000104 - GEOLAB INDÚSTRIA FARMACÊUTICA S/A | 3 |
| Empresa detentora | 49324221000104 - FRESENIUS KABI BRASIL LTDA | 2 |
| Empresa detentora | mais 10 itens | 15 |

Fonte: dados abertos de medicamentos da ANVISA, conforme os dados usados neste relatório; contagem sobre 32 registros vigentes. O programa recalcula esta tabela sempre que os dados de registro mudam. Consultado em 2026-12-25.

<!-- review:end br-lf-20261225-acetylcysteine-1 -->

## Considerações de Segurança

- **Contraindicações sugeridas pelo grafo de conhecimento (não extraídas de bula)**: doença ulcerosa péptica, distúrbio hipotensivo, insuficiência respiratória, asma, doença brônquica e varizes esofágicas. Essas associações vêm das relações fármaco-doença do grafo de conhecimento e precisam ser confirmadas na bula.
- **Interações medicamentosas**: foram identificadas 100 interações no total. Entre as listadas, a de nível **moderado** é com insulina humana inalada (ação rápida); a de nível **leve** é com carvão ativado. As demais (por exemplo, bupropiona, metformina, omeprazol, pantoprazol, morfina, doxiciclina, vancomicina, prednisona) têm gravidade não classificada e devem ser revisadas.

As advertências e contraindicações da bula aprovada pela ANVISA não estavam disponíveis; consulte a bula.

## Conclusão e Próximos Passos

**Decisão: Proceed with Guardrails**

**Justificativa:**
- Há um ensaio de Phase 3 concluído (NCT03252925) e um de Phase 2/3 em andamento na TA-TMA, mais revisões sistemáticas e coorte na PTT, o que corresponde ao nível L2. Faltam resultados publicados dos ensaios, e o único Phase 3 não atinge o critério de dois ensaios para L1.

<!-- review:begin br-lic-20261106-acetylcysteine-2 -->

> **Correção de verificação (2026-11-06)**: Texto original: “Faltam resultados publicados dos ensaios, e o único Phase 3 não atinge o critério de dois ensaios para L1. / O produto não tem registro válido no Brasil, o que exige regularização regulatória antes de qualquer uso na nova indicação.” Removido: a afirmação de que os registros estariam cancelados, vencidos ou inválidos não correspondia aos dados de registro (dados abertos de medicamentos da ANVISA, em 2026-11-06). Os números atualizados de registros estão no resumo rápido e nas informações de comercialização. Fonte: [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv).

<!-- review:end br-lic-20261106-acetylcysteine-2 -->

**Para prosseguir, é necessário:**
- Obter e analisar os resultados do NCT03252925 e acompanhar o NCT07279610
- Obter a bula da ANVISA (advertências e contraindicações) e dados do mecanismo de ação no DrugBank
- O medicamento está comercializado
- Definir via de administração, dose e formulação (intravenosa vs. oral) para a nova indicação
- Revisar as interações medicamentosas e as contraindicações sugeridas (asma, úlcera péptica, hipotensão, varizes esofágicas)
- Esclarecer o benefício da NAC isolada, já que vários ensaios usam combinações (atorvastatina, danazol, dexametasona)

<!-- review:begin br-lic-20261106-acetylcysteine-3 -->

> **Correção de verificação (2026-11-06)**: Texto original: “Avaliar a situação regulatória: há 20 registros válidos e o medicamento está comercializado” Removido: o número ou a situação dos registros informado não correspondia aos dados de registro (dados abertos de medicamentos da ANVISA, em 2026-11-06). Os números atualizados de registros estão no resumo rápido e nas informações de comercialização. Fonte: [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv).

<!-- review:end br-lic-20261106-acetylcysteine-3 -->

### Outras indicações previstas (resumo)

- **Síndrome do olho seco** (TxGNN 0,9987, L2, Proceed with Guardrails): ensaios de Phase 2 concluídos com colírio de quitosana-NAC (NCT01753752) e ensaio randomizado em sintomas de secura da síndrome de Sjögren (NCT04793646), além de ECRs publicados (PMID 28441068, 39360368). É uma alternativa com boa sustentação e coerente com a ação mucolítica.
- **Doença da cavidade nasal, faringite, doença traqueal**: evidências indiretas ou pré-clínicas (L4); recomendação Hold ou questão de pesquisa.
- **Glaucoma de ângulo fechado (duas entradas duplicadas), laringofaringite aguda e laringotraqueíte**: apenas previsão do modelo (L5), sem estudos; Hold. Para o glaucoma, não há base mecanística plausível.
- **Ataque isquêmico transitório**: somente estudos pré-clínicos de AVC (L4); Hold.

<!-- review:begin log -->

## Registro de verificação

Abaixo está o registro de verificação desta página: afirmações conferidas com os dados oficiais de registro (dados abertos de medicamentos da ANVISA). As correções se limitam a fatos básicos; as previsões do modelo, os níveis de evidência e as conclusões não foram reescritos. A frase que dizia não haver dados sobre o mecanismo de ação foi substituída por um trecho da bula oficial ou da base de dados citada (com tradução não oficial).

| Data da verificação | Item | Ação | Fonte |
|------|------|------|------|
| 2026-11-06 | Removido: “Foram encontrados 20 registros válidos; o” | Corrigido (revisado em 2026-11-24; versão anterior guardada no registro) | [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-11-06 | Removido: “O produto não tem registro válido no Brasil, o que exige regularização regulatória antes de qualquer uso na nova indicação” | Corrigido (revisado em 2026-11-24; versão anterior guardada no registro) | [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-11-06 | Removido: “Avaliar a situação regulatória: há 20 registros válidos e o” | Corrigido (revisado em 2026-11-24; versão anterior guardada no registro) | [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-11-19 | Frase “não há dados sobre o mecanismo de ação” substituída por trecho da bula dos EUA | Frase sobre a falta de dados do mecanismo de ação substituída por um trecho com fonte | [DailyMed: Acetadote (acetylcysteine) prescribing information, Cumberland Pharmaceuticals Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=472f158a-5ab9-4308-8e49-1116e6ea3d39) |
| 2026-12-25 | Resumo dos fatos dos registros da ANVISA no Brasil (contagem sobre 32 registros vigentes) | Seção com fontes acrescentada | [ANVISA — dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-12-25 | Ensaios registrados no Brasil: 12 (selecionados no ClinicalTrials.gov pelo país do centro de pesquisa) | Seção com fontes acrescentada | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Aviso de isenção de responsabilidade

Este conteúdo é apenas para fins de pesquisa e não constitui aconselhamento médico.
É necessária validação clínica antes de qualquer aplicação clínica.

---


---
layout: default
title: Metoclopramide
parent: Apenas Predição do Modelo (L5)
nav_order: 453
drugbank_id: DB01233
evidence_level: L5
indication_count: 2
last_modified_at: 2026-11-24
description: "Metoclopramide: nova indicação prevista, Gastroduodenite (nível de evidência L5). Indicação original: Antieméticos e antinauseantes"
monitor_inn: "METOCLOPRAMIDE"
predicted_indications: ["gastroduodenitis", "peptic ulcer perforation"]
---

# Metoclopramide
{: .fs-9 }

Nível de evidência: **L5** | Indicações previstas: **2** 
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

## Metoclopramida: Do uso antiemético à gastroduodenite
{: .text-alpha }

## Resumo em Uma Frase

A metoclopramida é um antiemético e antinauseante, originalmente usado para controlar náuseas e vômitos.
O modelo TxGNN prevê que pode ser eficaz para **úlcera gástrica (gastric ulcer)**,
atualmente com **1 ensaio clínico** (de uso procedimental) e **cerca de 20 publicações** associadas a esta direção, em sua maioria revisões gerais de motilidade gástrica, dispepsia e refluxo, sem evidência direta de cicatrização de úlcera.

---

## Visão Geral Rápida

| Item | Conteúdo |
|------|------|
| Indicação Original | Antieméticos e antinauseantes |
| Nova Indicação Prevista | Úlcera gástrica (gastric ulcer) |
| Pontuação de Previsão TxGNN | 0,9990 |
| Nível de Evidência | L5 |
| Situação no Mercado Brasileiro | Comercializado (registros ativos: 20 de 83) |
| Número de Registros | 83 (ativos: 20) |
| Decisão Recomendada | Hold |

---

## Por que Esta Previsão é Razoável?

Segundo a seção “Mechanism of Action” da bula aprovada pela FDA dos EUA (Prescribing Information) para Metoclopramide (tradução não oficial): “A metoclopramida estimula a motilidade do trato gastrointestinal superior sem estimular as secreções gástricas, biliares ou pancreáticas. O mecanismo de ação exato da metoclopramida no tratamento do refluxo gastroesofágico e da gastroparesia diabética aguda e recorrente não foi totalmente estabelecido.” Texto original em inglês: "Metoclopramide stimulates motility of the upper gastrointestinal tract without stimulating gastric, biliary, or pancreatic secretions. The exact mechanism of action of metoclopramide in the treatment of gastroesophageal reflux and acute and recurrent diabetic gastroparesis has not been fully established." ([DailyMed: Reglan (metoclopramide hydrochloride) prescribing information, ANI Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=de55c133-eb08-4a35-91a2-5dc093027397), versão de 2026-02-09; acessado em 2026-11-19). Segundo informações conhecidas na literatura recuperada, a metoclopramida é um antagonista dopaminérgico D2 e agonista de 5-HT4, com efeito procinético: acelera o esvaziamento gástrico e estimula a motilidade do trato digestivo superior, além de atuar na zona de gatilho quimiorreceptora para o efeito antiemético.

A relação com a úlcera gástrica é **indireta**. A ação procinética pode aliviar a dispepsia e o esvaziamento gástrico retardado que acompanham algumas úlceras. No entanto, o fármaco **não** possui ação antissecretora, cicatrizante ou de proteção da mucosa, e não substitui o tratamento padrão (inibidores da bomba de prótons e erradicação do *H. pylori*). Um estudo antigo em ratos (PMID 2730234) sugeriu efeito protetor contra úlceras induzidas, mas é pré-clínico e isolado.

A pontuação muito alta do TxGNN (0,9990) é uma previsão computacional do modelo TxGNN (deep learning) e não deve ser lida como prova de eficácia. Para a **perfuração de úlcera péptica**, não há vínculo mecanístico plausível, e a estimulação da motilidade é, em princípio, indesejável com víscera perfurada.

---

## Evidências de Ensaios Clínicos

| Número do Ensaio | Fase | Status | Participantes | Principais Achados |
|---------|------|------|------|---------|
| [NCT05746377](https://clinicaltrials.gov/study/NCT05746377) | Phase 4 | Desconhecido | 60 | Duplo-cego, centro único. Testa metoclopramida como pré-medicação em hemorragia digestiva alta para melhorar a visualização endoscópica e reduzir a necessidade de nova endoscopia, radiologia intervencionista ou cirurgia. É uso procedimental, não avalia cicatrização da úlcera. |

---

## Evidências da Literatura

| PMID | Ano | Tipo | Periódico | Principais Achados |
|------|-----|------|------|---------|
| [42259699](https://pubmed.ncbi.nlm.nih.gov/42259699/) | 2026 | RCT (triplo-cego, placebo) | Rev Gastroenterol Mex | Metoclopramida 20 mg IV para visualização endoscópica em hemorragia digestiva alta aguda; benefício considerado controverso. Uso procedimental. |
| [38059896](https://pubmed.ncbi.nlm.nih.gov/38059896/) | 2024 | Estudo clínico (relatado como RCT duplo-cego) | Am J Gastroenterol | Eficácia da metoclopramida na visualização gástrica em hemorragia digestiva alta ativa. Uso procedimental. |
| [7886398](https://pubmed.ncbi.nlm.nih.gov/7886398/) | 1994 | Estudo de fisiologia clínica | Scand J Gastroenterol | Efeitos de cisaprida e metoclopramida na motilidade antroduodenal humana. |
| [786607](https://pubmed.ncbi.nlm.nih.gov/786607/) | 1976 | Revisão | Drugs | Propriedades farmacológicas e uso clínico da metoclopramida, incluindo auxílio à endoscopia de emergência em hemorragia digestiva alta. |
| [6336644](https://pubmed.ncbi.nlm.nih.gov/6336644/) | 1983 | Revisão | Ann Intern Med | Farmacologia e aplicação clínica; efeito antiemético e estimulante da musculatura lisa gastrointestinal. |
| [1441547](https://pubmed.ncbi.nlm.nih.gov/1441547/) | 1992 | Revisão | Wiad Lek | Dispepsia não ulcerosa, com preferência por procinéticos como a metoclopramida. |
| [8095331](https://pubmed.ncbi.nlm.nih.gov/8095331/) | 1993 | Revisão | Postgrad Med | Estratégias para lesões pépticas refratárias ao tratamento padrão. |
| [2730234](https://pubmed.ncbi.nlm.nih.gov/2730234/) | 1989 | Pré-clínico (ratos) | Arch Int Pharmacodyn Ther | Efeito protetor contra úlceras induzidas por aspirina e por ligadura do piloro em ratos. |
| [6782467](https://pubmed.ncbi.nlm.nih.gov/6782467/) | 1981 | Estudo cruzado, duplo-cego | MMW Munch Med Wochenschr | Em 12 voluntários saudáveis, sem alteração significativa de gastrina ou secreção ácida com domperidona ou metoclopramida. |
| [42127996](https://pubmed.ncbi.nlm.nih.gov/42127996/) | 2026 | Diretriz | Endoscopy | Diretriz ESGE 2026 sobre sangramento por úlcera péptica. Não foi possível confirmar o que diz sobre metoclopramida; não é considerada evidência de apoio. |

---

<!-- review:begin br-lt-20261225-metoclopramide-1 -->

## Ensaios clínicos registrados no Brasil

Esta tabela lista os ensaios clínicos intervencionais registrados no ClinicalTrials.gov que indicam Metoclopramide como intervenção estudada e que têm pelo menos um centro de pesquisa no Brasil. Ela não é a mesma coisa que a seção “Evidências de Ensaios Clínicos” desta página: aquela seção trata dos ensaios das indicações previstas pelo modelo, sem filtro de país, enquanto esta tabela responde se o medicamento tem ensaios registrados no Brasil. Os títulos dos ensaios e os nomes dos centros são transcritos do registro e não foram traduzidos. O registro de um ensaio não é evidência de que o medicamento funcione para aquela indicação e não altera o nível de evidência nem a recomendação desta página.

| Número de registro | Título do ensaio | Fase | Situação | Participantes | Centro de pesquisa no Brasil | Período |
|------|------|------|------|------|------|------|
| [NCT02582996](https://clinicaltrials.gov/study/NCT02582996) | Cefalium® Compared to Tylenol® in the Treatment of Migraine Attacks | Phase 3 | Suspended | 336 | Centro de Pesquisa Clínica - CPEC / Associação Obras Sociais Irmã Dulce · Centro de Pesquisa Clínica Hospital São Lucas da PUCRS · Centro de Desenvolvimento em Estudos Clínicos Brasil - CDEC Brasil e mais 3 | 2020-04 – 2021-06 |

Fonte: ClinicalTrials.gov (filtro AREA[LocationCountry]Brazil AND AREA[StudyType]INTERVENTIONAL); 1 registro encontrado, 1 exibido, em ordem de fase e número de participantes. Consultado em 2026-12-25.

<!-- review:end br-lt-20261225-metoclopramide-1 -->

## Informações de Comercialização no Brasil

Há registros **válidos** e cancelados (números atualizados no resumo rápido); o medicamento é comercializado. Principais registros:

<!-- review:begin br-lic-20261124b-metoclopramide-1 -->

> **Correção de verificação (2026-11-24)**: Texto original: “Os 20 registros encontrados estão **válidos**” Corrigido conforme os dados abertos de medicamentos da ANVISA: o número ou a situação dos registros informado não correspondia aos dados; o texto não traz mais números fixos, e os números atualizados estão no resumo rápido e na tabela de registros desta página. Fonte: [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv).

<!-- review:end br-lic-20261124b-metoclopramide-1 -->

<!-- licenses:begin -->

| Registro | Produto | Empresa detentora | Situação |
|------|------|------|------|
| 101860003 | METOCLOSANTISA | SANTISA LABORATÓRIO FARMACÊUTICO S/A | Ativo |
| 103110166 | NOPROSIL | HALEX ISTAR INDÚSTRIA FARMACÊUTICA SA | Ativo |
| 103700217 | PLAGEX | LABORATÓRIO TEUTO BRASILEIRO S/A | Ativo |
| 103700281 | CLORIDRATO DE METOCLOPRAMIDA | LABORATÓRIO TEUTO BRASILEIRO S/A | Ativo |
| 103870022 | HYPOSIL | HYPOFARMA - INSTITUTO DE HYPODERMIA E FARMÁCIA LTD | Ativo |
| 103920247 | VOUMEDI | VITAMEDIC INDUSTRIA FARMACEUTICA LTDA | Ativo |
| 103920248 | CLORIDRATO DE METOCLOPRAMIDA | VITAMEDIC INDUSTRIA FARMACEUTICA LTDA | Ativo |
| 105710086 | PLABEL | BELFAR LTDA | Ativo |
| 105710165 | CLORIDRATO DE METOCLOPRAMIDA | BELFAR LTDA | Ativo |
| 105730365 | DIGEPLUS | ACHÉ LABORATÓRIOS FARMACÊUTICOS S.A | Ativo |
| 109170016 | VOMISTOP | MEDQUIMICA INDUSTRIA FARMACEUTICA LTDA. | Ativo |
| 109170151 | PLASIL | MEDQUIMICA INDUSTRIA FARMACEUTICA LTDA. | Ativo |
| 110390063 | FURP - METOCLOPRAMIDA | FUNDAÇÃO PARA O REMÉDIO POPULAR - FURP | Ativo |
| 110850021 | METROFARMA | FARMACE INDÚSTRIA QUÍMICO-FARMACÊUTICA CEARENSE LT | Ativo |
| 113430052 | NOVOSIL | HIPOLABOR FARMACEUTICA LTDA | Ativo |
| 113430149 | CLORIDRATO DE METOCLOPRAMIDA | HIPOLABOR FARMACEUTICA LTDA | Ativo |
| 116370121 | ARISTOPRAMIDA | BLAU FARMACÊUTICA S.A. | Ativo |
| 143810154 | PLAVOM | CIMED INDUSTRIA S.A | Ativo |
| 143810162 | CLORIDRATO DE METOCLOPRAMIDA | CIMED INDUSTRIA S.A | Ativo |
| 144930067 | CLORIDRATO DE METOCLOPRAMIDA | AIRELA INDÚSTRIA FARMACÊUTICA LTDA. | Ativo |
| 100490087 | METOCLOPRAMIL | LABORATÓRIO SAÚDE LTDA | Cancelado |
| 101810427 | CLORIDRATO DE METOCLOPRAMIDA | MEDLEY INDÚSTRIA FARMACÊUTICA LTDA | Cancelado |
| 101810558 | CITROPLUS | MEDLEY INDÚSTRIA FARMACÊUTICA LTDA | Cancelado |
| 102350447 | CLORIDRATO DE METOCLOPRAMIDA | EMS S/A | Cancelado |
| 102350707 | CLORIDRATO DE METOCLOPRAMIDA | EMS S/A | Cancelado |
| 102350826 | CLORIDRATO DE METOCLOPRAMIDA | EMS S/A | Cancelado |
| 102680030 | CLORIDRATO DE METOCLOPRAMIDA | LABORSIL IND FTCA LTDA | Cancelado |
| 102700037 | ARISTOPRAMIDA | ARISTON INDS QUIMS FTCAS LTDA | Cancelado |
| 102940116 | FLUCCIL | NEOLATINA COMÉRCIO E INDÚSTRIA FARMACEUTICA S.A | Cancelado |
| 103110043 | ISTASIL | HALEX ISTAR INDÚSTRIA FARMACÊUTICA SA | Cancelado |

A tabela mostra até 30 registros (os ativos primeiro), de 83 registros nos dados. A lista completa está na consulta de medicamentos da ANVISA (https://consultas.anvisa.gov.br/#/medicamentos/).

<!-- licenses:end -->

---

<!-- review:begin br-lf-20261225-metoclopramide-1 -->

## Resumo dos fatos dos registros no Brasil

Esta tabela é gerada pelo programa a partir dos dados abertos de medicamentos da ANVISA usados neste relatório. Os dados de Metoclopramide têm 83 registros: 20 vigente(s) e 63 cancelado(s). Os números da tabela contam apenas os registros vigentes, e o texto da coluna de itens é transcrito da ANVISA, sem tradução.

| Categoria | Item (como consta na ANVISA) | Registros vigentes |
|------|------|------|
| Classe terapêutica | ANTIEMETICOS E ANTINAUSEANTES | 19 |
| Classe terapêutica | OUTROS DIGESTIVOS | 1 |
| Categoria regulatória | Similar | 12 |
| Categoria regulatória | Genérico | 6 |
| Categoria regulatória | Novo | 2 |
| Composição | Monofármaco | 18 |
| Composição | Associação | 2 |
| Empresa detentora | 17159229000176 - LABORATÓRIO TEUTO BRASILEIRO S/A | 2 |
| Empresa detentora | 30222814000131 - VITAMEDIC INDUSTRIA FARMACEUTICA LTDA | 2 |
| Empresa detentora | 18324343000177 - BELFAR LTDA | 2 |
| Empresa detentora | 17875154000120 - MEDQUIMICA INDUSTRIA FARMACEUTICA LTDA. | 2 |
| Empresa detentora | 19570720000110 - HIPOLABOR FARMACEUTICA LTDA | 2 |
| Empresa detentora | mais 9 itens | 10 |

Fonte: dados abertos de medicamentos da ANVISA, conforme os dados usados neste relatório; contagem sobre 20 registros vigentes. O programa recalcula esta tabela sempre que os dados de registro mudam. Consultado em 2026-12-25.

<!-- review:end br-lf-20261225-metoclopramide-1 -->

## Considerações de Segurança

- **Contraindicações possíveis (grafo de conhecimento, não texto de bula):** hipertensão, epilepsia, transtornos de ansiedade e neuróticos, distimia, porfirias, cirrose hepática, insuficiência renal, feocromocitoma e paraganglioma, doença ulcerosa péptica ativa, síndrome neuroléptica maligna, discinesia tardia, doença de Parkinson e outros distúrbios parkinsonianos, distonia de torção, deficiência de metemoglobina redutase e certos cânceres (duodeno, intestino delgado, coração, adrenal).
- **Interações medicamentosas (100 registradas; principais):**
  - **Graves:** tramadol e amissulprida.
  - **Moderadas:** opioides (fentanil, alfentanil, codeína, di-hidrocodeína), anti-histamínicos (clorfeniramina, cetirizina), alprazolam, amitriptilina, amobarbital, amantadina, etanol, abiraterona, entre outros.
  - **Leve:** paracetamol.
- **Alerta específico:** a doença ulcerosa péptica ativa consta entre as contraindicações do grafo, o que merece atenção em uma proposta voltada a úlceras. Na perfuração, a estimulação da motilidade é um risco potencial.

As advertências e contraindicações da bula não estavam disponíveis; consulte a bula para informações de segurança completas.

---

## Conclusão e Próximos Passos

**Decisão: Hold**

**Justificativa:**
- A única evidência clínica é um ensaio de fase 4 pequeno, de status desconhecido, sobre visualização endoscópica, que não avalia tratamento da úlcera. A literatura é indireta, o fármaco não tem ação cicatrizante ou antissecretora.

<!-- review:begin br-lic-20261106-metoclopramide-1 -->

> **Correção de verificação (2026-11-06)**: Texto original: “A literatura é indireta, o fármaco não tem ação cicatrizante ou antissecretora, e não há registro válido no Brasil.” Removido: a afirmação de que os registros estariam cancelados, vencidos ou inválidos não correspondia aos dados de registro (dados abertos de medicamentos da ANVISA, em 2026-11-06). Os números atualizados de registros estão no resumo rápido e nas informações de comercialização. Fonte: [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv).

<!-- review:end br-lic-20261106-metoclopramide-1 -->

**Para prosseguir, é necessário:**
- Obter e analisar a bula da ANVISA (advertências e contraindicações), hoje indisponível.
- Obter dados formais de mecanismo de ação (por exemplo, via DrugBank).
- Esclarecer a aparente contradição entre a contraindicação em úlcera péptica ativa e a nova indicação proposta.
- Definir se o objetivo é tratar a úlcera ou apenas sintomas associados, como dispepsia e esvaziamento retardado.
- Realizar estudos controlados com desfechos de cicatrização de úlcera, se a hipótese for mantida.
- Verificar a situação regulatória atual, já que há 20 registros válidos e o medicamento é comercializado.

<!-- review:begin log -->

## Registro de verificação

Abaixo está o registro de verificação desta página: afirmações conferidas com os dados oficiais de registro (dados abertos de medicamentos da ANVISA). As correções se limitam a fatos básicos; as previsões do modelo, os níveis de evidência e as conclusões não foram reescritos. A frase que dizia não haver dados sobre o mecanismo de ação foi substituída por um trecho da bula oficial ou da base de dados citada (com tradução não oficial).

| Data da verificação | Item | Ação | Fonte |
|------|------|------|------|
| 2026-11-06 | Removido: “e não há registro válido no Brasil” | Corrigido (revisado em 2026-11-24; versão anterior guardada no registro) | [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-11-19 | Frase “não há dados sobre o mecanismo de ação” substituída por trecho da bula dos EUA | Frase sobre a falta de dados do mecanismo de ação substituída por um trecho com fonte | [DailyMed: Reglan (metoclopramide hydrochloride) prescribing information, ANI Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=de55c133-eb08-4a35-91a2-5dc093027397) |
| 2026-11-24 | “Os 20 registros encontrados estão **válidos**” → “Há registros **válidos** e cancelados (números atualizados no resumo rápido)” | Corrigido | [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-12-25 | Resumo dos fatos dos registros da ANVISA no Brasil (contagem sobre 20 registros vigentes) | Seção com fontes acrescentada | [ANVISA — dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-12-25 | Ensaios registrados no Brasil: 1 (selecionados no ClinicalTrials.gov pelo país do centro de pesquisa) | Seção com fontes acrescentada | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Aviso de isenção de responsabilidade

Este conteúdo é apenas para fins de pesquisa e não constitui aconselhamento médico.
É necessária validação clínica antes de qualquer aplicação clínica.

---


---
layout: default
title: Ketorolac Tromethamine
parent: Evidência Alta (L1-L2)
nav_order: 515
evidence_level: L1
indication_count: 3
drugbank_id: DB00465
monitor_inn: "Ketorolac"
predicted_indications: ["headache disorder", "rosacea conjunctivitis", "trigeminal autonomic cephalalgia"]
last_modified_at: 2026-12-22
description: "Ketorolac Tromethamine: nova indicação prevista, Transtorno de cefaleia (headache disorder) (nível de evidência L1). No Brasil, registros na ANVISA: 6 (ativos: 3)"
---

# Ketorolac Tromethamine
{: .fs-9 }

Nível de evidência: **L1** | Indicações previstas: **3** 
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

## Ketorolac Tromethamine: Transtorno de cefaleia (headache disorder)
{: .text-alpha }

## Resumo em Uma Frase

Cetorolaco trometamina é um anti-inflamatório não esteroidal (AINE) com registros ativos no Brasil. O modelo TxGNN prevê que pode ser eficaz para **transtorno de cefaleia (headache disorder)**, atualmente com **18 ensaios clínicos** e **19 publicações** apoiando esta direção, incluindo estudos específicos em enxaqueca e cefaleia tensional.

## Visão Geral Rápida

| Item | Conteúdo |
|------|------|
| Indicação Original | Não consta nos dados locais |
| Nova Indicação Prevista | Transtorno de cefaleia (headache disorder) |
| Pontuação de Previsão TxGNN | 0.9943 |
| Nível de Evidência | L1 |
| Situação no Mercado Brasileiro | Comercializado (registros ativos: 3 de 6) |
| Número de Registros | 6 (ativos: 3) |
| Decisão Recomendada | Proceed with Guardrails |

## Por que Esta Previsão é Razoável?

Segundo a seção “Clinical Pharmacology” da bula aprovada pela FDA dos EUA (Prescribing Information) para Ketorolac Tromethamine (tradução não oficial): “O cetorolaco de trometamol é um anti-inflamatório não esteroidal (AINE) que exibe atividade analgésica em modelos animais. O mecanismo de ação do cetorolaco, assim como o de outros AINEs, não está completamente compreendido, mas pode estar relacionado à inibição da prostaglandina sintetase.” Texto original em inglês: "Ketorolac tromethamine is a nonsteroidal anti-inflammatory drug (NSAID) that exhibits analgesic activity in animal models. The mechanism of action of ketorolac, like that of other NSAIDs, is not completely understood but may be related to prostaglandin synthetase inhibition." ([DailyMed: Toronova Ii Suik (ketorolac tromethamine) prescribing information, Advanced Rx of Tennessee, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=49dd153c-10e8-505b-e063-6394a90a595f), versão de 2026-11-13; acessado em 2026-12-21). Segundo o conhecimento farmacológico estabelecido, o cetorolaco é um inibidor não seletivo das ciclo-oxigenases (COX-1 e COX-2), o que reduz a síntese de prostaglandinas. Essa ação diminui a sensibilização periférica e central e a inflamação neurogênica, processos que contribuem para a dor na enxaqueca e na cefaleia tensional.

Do ponto de vista clínico, o cetorolaco parenteral já é usado como analgésico potente de curta duração, e vários ensaios avaliam seu uso em cefaleias agudas atendidas em serviços de emergência. Isso torna a previsão do modelo mecanisticamente coerente com o uso conhecido do fármaco.

## Evidências de Ensaios Clínicos

Foram registrados 18 ensaios. Abaixo estão os 10 mais relevantes, priorizando estudos concluídos e com o cetorolaco como braço direto ou comparador em cefaleia.

| Número do Ensaio | Fase | Status | Participantes | Principais Achados |
|---------|------|------|------|---------|
| [NCT01267864](https://clinicaltrials.gov/study/NCT01267864) | Phase 4 | Concluído | 330 | Valproato IV vs metoclopramida IV vs cetorolaco IV em enxaqueca aguda |
| [NCT01011673](https://clinicaltrials.gov/study/NCT01011673) | Phase 4 | Concluído | 123 | Metoclopramida/difenidramina vs cetorolaco isolado em cefaleia tensional episódica no pronto-socorro |
| [NCT02358681](https://clinicaltrials.gov/study/NCT02358681) | Phase 3 | Concluído | 59 | Cetorolaco intranasal vs intravenoso (não inferioridade) em enxaqueca pediátrica |
| [NCT01807234](https://clinicaltrials.gov/study/NCT01807234) | Phase 4 | Concluído | 72 | Spray nasal de cetorolaco vs spray nasal de sumatriptana vs placebo em enxaqueca aguda |
| [NCT00483717](https://clinicaltrials.gov/study/NCT00483717) | Phase 2 | Concluído | 173 | Cetorolaco intranasal vs placebo (duplo-cego) no tratamento agudo da enxaqueca |
| [NCT01596166](https://clinicaltrials.gov/study/NCT01596166) | Phase 4 | Concluído | 56 | Cetorolaco IV associado a metoclopramida em enxaqueca pediátrica no pronto-socorro |
| [NCT05641363](https://clinicaltrials.gov/study/NCT05641363) | Phase 3 | Concluído | 171 | Três doses de cetorolaco em crianças com dor aguda (indireto para cefaleia) |
| [NCT03221569](https://clinicaltrials.gov/study/NCT03221569) | Phase 4 | Desconhecido | 60 | Cetamina vs cetorolaco em cefaleia tensional |
| [NCT06083571](https://clinicaltrials.gov/study/NCT06083571) | Phase 2 | Encerrado precocemente | 41 | Cetorolaco intranasal com adjuvantes orais vs cetorolaco IV em enxaqueca pediátrica |
| [NCT02681211](https://clinicaltrials.gov/study/NCT02681211) | Não se aplica | Desconhecido | 80 | Acupuntura auricular vs medicações IV em estado de mal migranoso pediátrico |

Observação: outros ensaios (por exemplo, NCT03081416, NCT05102591 e NCT06729047) incluem o cetorolaco como comparador ou tratamento padrão, e alguns estudos foram retirados antes de incluir participantes (por exemplo, NCT04353505, NCT01534806 e NCT05983354), não gerando dados.

## Evidências da Literatura

| PMID | Ano | Tipo | Periódico | Principais Achados |
|------|-----|------|------|---------|
| [23298250](https://pubmed.ncbi.nlm.nih.gov/23298250/) | 2013 | Revisão sistemática | Headache | Avalia a eficácia do cetorolaco parenteral na enxaqueca aguda, com evidências conflitantes na literatura |
| [32464520](https://pubmed.ncbi.nlm.nih.gov/32464520/) | 2020 | Metanálise em rede | Clin Neurol Neurosurg | Compara medicamentos para crise aguda de enxaqueca pediátrica em ensaios randomizados |
| [41321235](https://pubmed.ncbi.nlm.nih.gov/41321235/) | 2026 | Diretriz | Headache | Atualização da diretriz da Sociedade Americana de Cefaleia sobre farmacoterapia parenteral da enxaqueca no pronto-socorro |
| [25600718](https://pubmed.ncbi.nlm.nih.gov/25600718/) | 2015 | Diretriz / avaliação de evidências | Headache | Avaliação atualizada das evidências para terapias farmacológicas da enxaqueca aguda |
| [24433525](https://pubmed.ncbi.nlm.nih.gov/24433525/) | 2014 | Revisão sistemática | Headache | Tratamento parenteral da cefaleia tensional episódica |
| [26790849](https://pubmed.ncbi.nlm.nih.gov/26790849/) | 2016 | Revisão sistemática | Headache | Terapias agudas para enxaqueca pediátrica em pronto-socorro |
| [41100185](https://pubmed.ncbi.nlm.nih.gov/41100185/) | 2025 | RCT | Cephalalgia | Bloqueio do nervo occipital maior associado à terapia tripla vs terapia tripla isolada na enxaqueca aguda |
| [33493999](https://pubmed.ncbi.nlm.nih.gov/33493999/) | 2021 | Coorte | Pediatr Neurol | Efetividade de terapia combinada padrão (incluindo cetorolaco IV) em enxaqueca pediátrica |
| [32162976](https://pubmed.ncbi.nlm.nih.gov/32162976/) | 2020 | Observacional | Cephalalgia | Desafios no tratamento do estado de mal migranoso em clínica terciária |
| [8240554](https://pubmed.ncbi.nlm.nih.gov/8240554/) | 1993 | Estudo clínico | Am J Emerg Med | Avaliação pelos pacientes da rapidez e eficácia do cetorolaco na enxaqueca (23 pacientes) |

<!-- review:begin br-lt-20261225-ketorolac_tromethamine-1 -->

## Ensaios clínicos registrados no Brasil

Esta tabela lista os ensaios clínicos intervencionais registrados no ClinicalTrials.gov que indicam Ketorolac Tromethamine como intervenção estudada e que têm pelo menos um centro de pesquisa no Brasil. Ela não é a mesma coisa que a seção “Evidências de Ensaios Clínicos” desta página: aquela seção trata dos ensaios das indicações previstas pelo modelo, sem filtro de país, enquanto esta tabela responde se o medicamento tem ensaios registrados no Brasil. Os títulos dos ensaios e os nomes dos centros são transcritos do registro e não foram traduzidos. O registro de um ensaio não é evidência de que o medicamento funcione para aquela indicação e não altera o nível de evidência nem a recomendação desta página.

| Número de registro | Título do ensaio | Fase | Situação | Participantes | Centro de pesquisa no Brasil | Período |
|------|------|------|------|------|------|------|
| [NCT01542190](https://clinicaltrials.gov/study/NCT01542190) | Comparison of Topical Ketorolac 0,4% Versus Placebo in Cataract Surgery | Phase 4 | Completed | 80 | Unicamp | 2011-02 – 2013-08 |
| [NCT02508857](https://clinicaltrials.gov/study/NCT02508857) | Magnesium Sulfate Improves Postoperative Analgesia in Laparoscopic Gynecologic Surgeries | Phase 4 | Completed | 60 | Angela Maria Sousa | 2010-01 – 2014-01 |
| [NCT02084576](https://clinicaltrials.gov/study/NCT02084576) | Anti-inflammatory Efficacy for Prophylaxis of Cystoid Macular Edema (CME) After Phacoemulsification | Phase 4 | Completed | 40 | Hospital Oftalmologico de Brasília | 2013-08 – 2014-02 |
| [NCT02953210](https://clinicaltrials.gov/study/NCT02953210) | Laparoscopic Cholecystectomy: General Anesthesia With Opioid Versus General Opioid Free Anesthesia | Phase 4 | Unknown | 40 | Faculdade de Ciências Médicas da Santa Casa de São Paulo | 2016-11 – 2017-03 |
| [NCT00865540](https://clinicaltrials.gov/study/NCT00865540) | Effect of Anti-inflammatory Topical Prednisolone, Nepafenac and Ketorolac in Intra-operative Mydriasis in Facetectomies | Phase 4 | Unknown | 30 | Clínica Oftalmológica Zona Sul | 2009-03 – 2011-08 |
| [NCT01471886](https://clinicaltrials.gov/study/NCT01471886) | Comparison Of Ketorolac Tromethamine Versus Naproxen For Moderate to Severe Back Pain Treatment | Phase 3 | Completed | 83 | IOT - Instituto de Ortopedia e Traumatologia | 2013-03 – 2013-11-11 |
| [NCT01799863](https://clinicaltrials.gov/study/NCT01799863) | Artificial Tears Versus Preservative Free Ketorolac Trometamol 0.45% for Acute Viral Conjunctivitis | Phase 2/3 | Completed | 50 | Fundação Altino Ventura | 2012-06 – 2013-03 |

Fonte: ClinicalTrials.gov (filtro AREA[LocationCountry]Brazil AND AREA[StudyType]INTERVENTIONAL); 7 registros encontrados, 7 exibidos, em ordem de fase e número de participantes. Consultado em 2026-12-25.

<!-- review:end br-lt-20261225-ketorolac_tromethamine-1 -->

## Informações de Comercialização no Brasil

<!-- licenses:begin -->

| Registro | Produto | Empresa detentora | Situação |
|------|------|------|------|
| 104300032 | DEOCIL | DIFFUCAP - CHEMOBRÁS QUÍMICA E FARMACÊUTICA LTDA | Ativo |
| 104300047 | TROMETAMOL CETOROLACO | DIFFUCAP - CHEMOBRÁS QUÍMICA E FARMACÊUTICA LTDA | Ativo |
| 104971286 | CETROLAC | UNIÃO QUÍMICA FARMACÊUTICA NACIONAL S/A | Ativo |
| 101000587 | TORADOL | PRODUTOS ROCHE QUÍMICOS E FARMACÊUTICOS S.A. | Cancelado |
| 104400234 | VERNARA | CELLERA FARMACEUTICA S.A. | Cancelado |
| 148690012 | CETROLAC | FORMIL FARMACÊUTICA LTDA | Cancelado |

<!-- licenses:end -->

<!-- review:begin br-lf-20261225-ketorolac_tromethamine-1 -->

## Resumo dos fatos dos registros no Brasil

Esta tabela é gerada pelo programa a partir dos dados abertos de medicamentos da ANVISA usados neste relatório. Os dados de Ketorolac Tromethamine têm 6 registros: 3 vigente(s) e 3 cancelado(s). Os números da tabela contam apenas os registros vigentes, e o texto da coluna de itens é transcrito da ANVISA, sem tradução.

| Categoria | Item (como consta na ANVISA) | Registros vigentes |
|------|------|------|
| Classe terapêutica | ANTINFLAMATORIOS | 3 |
| Categoria regulatória | Similar | 2 |
| Categoria regulatória | Genérico | 1 |
| Composição | Monofármaco | 2 |
| Composição | Associação | 1 |
| Empresa detentora | 42457796000156 - DIFFUCAP - CHEMOBRÁS QUÍMICA E FARMACÊUTICA LTDA | 2 |
| Empresa detentora | 60665981000118 - UNIÃO QUÍMICA FARMACÊUTICA NACIONAL S/A | 1 |

Fonte: dados abertos de medicamentos da ANVISA, conforme os dados usados neste relatório; contagem sobre 3 registros vigentes. O programa recalcula esta tabela sempre que os dados de registro mudam. Consultado em 2026-12-25.

<!-- review:end br-lf-20261225-ketorolac_tromethamine-1 -->

## Considerações de Segurança

Consulte a bula para informações de segurança.

Um relato de caso de 1994 descreveu toxicidade por lítio induzida pelo cetorolaco em paciente com cefaleia em salvas, sinalizando cautela na coadministração com lítio.

## Conclusão e Próximos Passos

**Decisão: Proceed with Guardrails**

**Justificativa:**
Há vários ensaios clínicos randomizados concluídos (Fases 2, 3 e 4) que estudam o cetorolaco diretamente em enxaqueca e cefaleia tensional, além de revisões sistemáticas e diretrizes. O uso deve ser restrito a cursos curtos, com atenção ao perfil de segurança dos AINEs.

**Para prosseguir, é necessário:**
- Obter e analisar a bula aprovada pela ANVISA (advertências, contraindicações e indicações registradas)
- Complementar os dados de mecanismo de ação a partir de fonte farmacológica confiável
- Definir limites de duração do tratamento e monitorar sangramento gastrointestinal, função renal e risco hemorrágico
- Evitar o uso em pacientes com insuficiência renal, sangramento gastrointestinal ativo ou hipersensibilidade a AINEs/ácido acetilsalicílico, e usar com cautela com lítio
- Confirmar, nos registros locais, a forma farmacêutica e a via de administração compatíveis com o uso em cefaleia

<!-- review:begin log -->

## Registro de verificação

Abaixo está o registro de verificação desta página: afirmações conferidas com os dados oficiais de registro (dados abertos de medicamentos da ANVISA). As correções se limitam a fatos básicos; as previsões do modelo, os níveis de evidência e as conclusões não foram reescritos. A frase que dizia não haver dados sobre o mecanismo de ação foi substituída por um trecho da bula oficial ou da base de dados citada (com tradução não oficial).

| Data da verificação | Item | Ação | Fonte |
|------|------|------|------|
| 2026-12-21 | Frase “não há dados sobre o mecanismo de ação” substituída por trecho da bula dos EUA | Frase sobre a falta de dados do mecanismo de ação substituída por um trecho com fonte | [DailyMed: Toronova Ii Suik (ketorolac tromethamine) prescribing information, Advanced Rx of Tennessee, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=49dd153c-10e8-505b-e063-6394a90a595f) |
| 2026-12-21 | Frase “não há dados sobre o mecanismo de ação” substituída por trecho da bula dos EUA | Frase sobre a falta de dados do mecanismo de ação substituída por um trecho com fonte | [DailyMed: Toronova Ii Suik (ketorolac tromethamine) prescribing information, Advanced Rx of Tennessee, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=49dd153c-10e8-505b-e063-6394a90a595f) |
| 2026-12-25 | Resumo dos fatos dos registros da ANVISA no Brasil (contagem sobre 3 registros vigentes) | Seção com fontes acrescentada | [ANVISA — dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-12-25 | Ensaios registrados no Brasil: 7 (selecionados no ClinicalTrials.gov pelo país do centro de pesquisa) | Seção com fontes acrescentada | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Aviso de isenção de responsabilidade

Este conteúdo é apenas para fins de pesquisa e não constitui aconselhamento médico.
É necessária validação clínica antes de qualquer aplicação clínica.

---


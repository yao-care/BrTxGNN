---
layout: default
title: Cetrorelix
parent: Apenas Predição do Modelo (L5)
nav_order: 217
evidence_level: L5
indication_count: 10
last_modified_at: 2026-11-24
description: "Cetrorelix: nova indicação prevista, Hipertricose (hypertrichosis) (nível de evidência L5). Indicação original: Hormônios da hipófise"
monitor_inn: "cetrorelix"
predicted_indications: ["hypertrichosis (disease)", "Ambras type hypertrichosis universalis congenita", "malformation syndrome with odontal and/or periodontal component", "syndrome with a Dandy-Walker malformation as major feature", "isolated genetic hair shaft abnormality", "persistent fetal circulation syndrome", "familial isolated trichomegaly", "familial male-limited precocious puberty", "aromatase excess syndrome", "centra precocious puberty 1"]
---

# Cetrorelix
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

## Cetrorelix: Dos hormônios da hipófise à hipertricose (hypertrichosis)
{: .text-alpha }

## Resumo em Uma Frase

Cetrorelix (marca CETROTIDE nos dados da ANVISA) é um antagonista do receptor de GnRH, registrado na ANVISA na categoria "hormônios da hipófise" e usado para inibir picos prematuros de LH em mulheres submetidas à estimulação ovariana controlada em tratamentos de fertilidade.
O modelo TxGNN prevê que pode ser eficaz para **Hipertricose (hypertrichosis)**, mas há **0 ensaios clínicos** e **0 publicações** apoiando esta direção. Trata-se apenas de uma previsão computacional.

<!-- review:begin br-lic-20261201s-cetrorelix-1 -->

> **Correção de verificação (2026-12-01)**: Texto original: “(comercializado como CETROTIDE)” Removidos números ou situação fixos dos registros (revisão de 2026-12-01): mudam com os dados semanais da ANVISA; os números e a situação atualizados estão no resumo rápido e na tabela de registros da seção de comercialização. Fonte: [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv).

<!-- review:end br-lic-20261201s-cetrorelix-1 -->

---

## Visão Geral Rápida

| Item | Conteúdo |
|------|------|
| Indicação Original | Hormônios da hipófise |
| Nova Indicação Prevista | Hipertricose (hypertrichosis) |
| Pontuação de Previsão TxGNN | 0,9998 |
| Nível de Evidência | L5 |
| Situação no Mercado Brasileiro | Comercializado (registros ativos: 1 de 2) |
| Número de Registros | 2 (ativos: 1) |
| Decisão Recomendada | Hold |

---

## Por que Esta Previsão é Razoável?

Segundo a seção “Clinical Pharmacology” da bula aprovada pela FDA dos EUA (Prescribing Information) para Cetrorelix (tradução não oficial): “O GnRH induz a produção e a liberação do hormônio luteinizante (LH) e do hormônio folículo-estimulante (FSH) pelas células gonadotróficas da hipófise anterior. Devido a um feedback positivo do estradiol (E2) no meio do ciclo, a liberação de GnRH é aumentada, resultando em um pico de LH.” Texto original em inglês: "GnRH induces the production and release of luteinizing hormone (LH) and follicle stimulating hormone (FSH) from the gonadotrophic cells of the anterior pituitary. Due to a positive estradiol (E2) feedback at midcycle, GnRH liberation is enhanced resulting in an LH-surge." ([DailyMed: Cetrotide (cetrorelix acetate) prescribing information, EMD Serono, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=aca7768e-28a7-4027-b1d8-e66247665f79), versão de 2025-09-22; acessado em 2026-11-19). Segundo informações conhecidas, cetrorelix é um antagonista do receptor GnRH1 (gene GNRHR), um peptídeo que bloqueia a ação do GnRH na hipófise e suprime a liberação de LH e FSH, reduzindo os androgênios gonadais a jusante.

A relação com a hipertricose é fraca. A supressão de androgênios poderia, em teoria, afetar o crescimento de pelos, mas a hipertricose (principalmente as formas congênitas) geralmente não é dirigida por androgênios. A pontuação muito alta do TxGNN (0.9998) vem do modelo TxGNN (deep learning) e pode refletir similaridades que o modelo aprendeu entre doenças relacionadas, não evidência biológica; não há respaldo clínico ou bibliográfico.

### Outras previsões avaliadas

As demais previsões entre as 10 primeiras também carecem de evidências (todas L5, sem ensaios ou publicações):

| Doença prevista | Pontuação TxGNN | Avaliação mecanística |
|------|------|------|
| Hipertricose universal congênita tipo Ambras | 0,9997 | Distúrbio congênito ligado à regulação de TRPS1, não hormonal; a pontuação do modelo TxGNN (deep learning) pode refletir similaridades aprendidas entre doenças relacionadas, não evidência biológica |
| Síndrome malformativa com componente dentário/periodontal | 0,9997 | Sem conexão mecanística plausível |
| Síndrome com malformação de Dandy-Walker | 0,9996 | Defeito estrutural do desenvolvimento, não corrigível por antagonista de GnRH |
| Anormalidade genética isolada da haste capilar | 0,9996 | Defeitos estruturais/de queratina, não mediados por hormônios |
| Síndrome da circulação fetal persistente | 0,9967 | Sem papel conhecido do eixo GnRH; inaplicável a neonatos |
| Tricomegalia isolada familiar | 0,9963 | Traço genético, independente de gonadotrofinas |
| Puberdade precoce familiar limitada ao sexo masculino | 0,9955 | Domínio biológico relacionado, mas mecanismo incompatível (mutação ativadora de LHCGR, independente de LH) |
| Síndrome de excesso de aromatase | 0,9953 | Defeito primário na síntese periférica de estrogênio; inibidores de aromatase são a classe adequada |
| Puberdade precoce central 1 | 0,9929 | Candidata biologicamente mais plausível, mas agonistas de GnRH são o padrão de cuidado |

---

<!-- review:begin br-lt-20261225-cetrorelix-1 -->

## Ensaios clínicos registrados no Brasil

Esta tabela lista os ensaios clínicos intervencionais registrados no ClinicalTrials.gov que indicam Cetrorelix como intervenção estudada e que têm pelo menos um centro de pesquisa no Brasil. Ela não é a mesma coisa que a seção “Evidências de Ensaios Clínicos” desta página: aquela seção trata dos ensaios das indicações previstas pelo modelo, sem filtro de país, enquanto esta tabela responde se o medicamento tem ensaios registrados no Brasil. Os títulos dos ensaios e os nomes dos centros são transcritos do registro e não foram traduzidos. O registro de um ensaio não é evidência de que o medicamento funcione para aquela indicação e não altera o nível de evidência nem a recomendação desta página.

| Número de registro | Título do ensaio | Fase | Situação | Participantes | Centro de pesquisa no Brasil | Período |
|------|------|------|------|------|------|------|
| [NCT01468441](https://clinicaltrials.gov/study/NCT01468441) | Ovarian Stimulation Using Recombinant Follicle-stimulating Hormone (FSH) and Gonadotrophin Releasing Hormone (GnRH) Agonist in Alternate Days | N/A | Completed | 96 | Fertility - Assisted Fertilization Center | 2011-09 – 2012-03 |

Fonte: ClinicalTrials.gov (filtro AREA[LocationCountry]Brazil AND AREA[StudyType]INTERVENTIONAL); 1 registro encontrado, 1 exibido, em ordem de fase e número de participantes. Consultado em 2026-12-25.

<!-- review:end br-lt-20261225-cetrorelix-1 -->

## Informações de Comercialização no Brasil

<!-- licenses:begin -->

| Registro | Produto | Empresa detentora | Situação |
|------|------|------|------|
| 100890369 | CETROTIDE | MERCK S/A | Ativo |
| 111240220 | CETROTIDE | SERONO PRODUTOS FARMACÊUTICOS LTDA | Cancelado |

<!-- licenses:end -->

---

<!-- review:begin br-lf-20261225-cetrorelix-1 -->

## Resumo dos fatos dos registros no Brasil

Esta tabela é gerada pelo programa a partir dos dados abertos de medicamentos da ANVISA usados neste relatório. Os dados de Cetrorelix têm 2 registros: 1 vigente(s) e 1 cancelado(s). Os números da tabela contam apenas os registros vigentes, e o texto da coluna de itens é transcrito da ANVISA, sem tradução.

| Categoria | Item (como consta na ANVISA) | Registros vigentes |
|------|------|------|
| Classe terapêutica | HORMONIOS DA HIPOFISE | 1 |
| Categoria regulatória | Novo | 1 |
| Composição | Monofármaco | 1 |
| Empresa detentora | 33069212000184 - MERCK S/A | 1 |

Fonte: dados abertos de medicamentos da ANVISA, conforme os dados usados neste relatório; contagem sobre 1 registro vigente. O programa recalcula esta tabela sempre que os dados de registro mudam. Consultado em 2026-12-25.

<!-- review:end br-lf-20261225-cetrorelix-1 -->

## Considerações de Segurança

- **Interações Medicamentosas**: a consulta foi concluída e retornou apenas uma entrada de farmacologia, sem classificação de gravidade: a interação com o alvo, o receptor GnRH1 (GNRHR). Não há interações medicamentosas clinicamente classificadas nos dados compilados.

Para advertências e contraindicações, consulte a bula.

---

## Conclusão e Próximos Passos

**Decisão: Hold**

**Justificativa:**
- Não há ensaios clínicos nem literatura para nenhuma das indicações previstas. Para a hipertricose, o mecanismo é fraco e a pontuação elevada do TxGNN (deep learning) pode refletir similaridades que o modelo aprendeu entre doenças relacionadas, não evidência biológica.
- A puberdade precoce central é a hipótese biologicamente mais coerente e pode ser tratada como pergunta de pesquisa, mas os agonistas de GnRH já são o padrão de cuidado.

<!-- review:begin br-lic-20261106-cetrorelix-1 -->

> **Correção de verificação (2026-11-06)**: Texto original: “Para a hipertricose, o mecanismo é fraco e a pontuação elevada do TxGNN (deep learning) pode refletir similaridades que o modelo aprendeu entre doenças relacionadas, não evidência biológica. / O registro único no Brasil está cancelado, o que limita a viabilidade prática.” Removido: a afirmação de que os registros estariam cancelados, vencidos ou inválidos não correspondia aos dados de registro (dados abertos de medicamentos da ANVISA, em 2026-11-06). Os números atualizados de registros estão no resumo rápido e nas informações de comercialização. Fonte: [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv).

<!-- review:end br-lic-20261106-cetrorelix-1 -->

**Para prosseguir, é necessário:**
- Obter e analisar a bula na ANVISA (advertências e contraindicações), pois essa lacuna impede a triagem de segurança.
- Complementar os dados de mecanismo de ação (por exemplo, via DrugBank).
- Realizar revisão sistemática da literatura e busca em registros de ensaios, priorizando a puberdade precoce central.
- Verificar a situação regulatória atual do produto no Brasil e a compatibilidade de vias de administração e formas farmacêuticas.

<!-- review:begin log -->

## Registro de verificação

Abaixo está o registro de verificação desta página: afirmações conferidas com os dados oficiais de registro (dados abertos de medicamentos da ANVISA). As correções se limitam a fatos básicos; as previsões do modelo, os níveis de evidência e as conclusões não foram reescritos. A frase que dizia não haver dados sobre o mecanismo de ação foi substituída por um trecho da bula oficial ou da base de dados citada (com tradução não oficial).

| Data da verificação | Item | Ação | Fonte |
|------|------|------|------|
| 2026-11-06 | Removido: “O registro único no Brasil está cancelado, o que limita a viabilidade prática” | Corrigido (revisado em 2026-11-24; versão anterior guardada no registro) | [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-11-19 | Frase “não há dados sobre o mecanismo de ação” substituída por trecho da bula dos EUA | Frase sobre a falta de dados do mecanismo de ação substituída por um trecho com fonte | [DailyMed: Cetrotide (cetrorelix acetate) prescribing information, EMD Serono, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=aca7768e-28a7-4027-b1d8-e66247665f79) |
| 2026-12-01 | „(comercializado como CETROTIDE)“ → „(marca CETROTIDE nos dados da ANVISA)“ | Corrigido | [ANVISA – Dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-12-25 | Resumo dos fatos dos registros da ANVISA no Brasil (contagem sobre 1 registro vigente) | Seção com fontes acrescentada | [ANVISA — dados abertos de medicamentos](https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv) |
| 2026-12-25 | Ensaios registrados no Brasil: 1 (selecionados no ClinicalTrials.gov pelo país do centro de pesquisa) | Seção com fontes acrescentada | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Aviso de isenção de responsabilidade

Este conteúdo é apenas para fins de pesquisa e não constitui aconselhamento médico.
É necessária validação clínica antes de qualquer aplicação clínica.

---


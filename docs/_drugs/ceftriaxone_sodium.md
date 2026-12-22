---
layout: default
title: Ceftriaxone Sodium
parent: Apenas Predição do Modelo (L5)
nav_order: 212
evidence_level: L5
indication_count: 5
drugbank_id: DB01212
monitor_inn: "Ceftriaxone"
predicted_indications: ["hyperamylasemia", "polyclonal hyperviscosity syndrome", "congenital analbuminemia", "blood group incompatibility", "chronic otitis media"]
last_modified_at: 2026-12-22
description: "Ceftriaxone Sodium: nova indicação prevista, Hiperamilasemia (hyperamylasemia) (nível de evidência L5). Indicação original: CEFALOSPORINAS"
---

# Ceftriaxone Sodium
{: .fs-9 }

Nível de evidência: **L5** | Indicações previstas: **5** 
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

## Ceftriaxone Sodium: Hiperamilasemia (hyperamylasemia)
{: .text-alpha }

## Resumo em Uma Frase

A ceftriaxona sódica é um antibiótico da classe das cefalosporinas, comercializado no Brasil.
O modelo TxGNN prevê que ela poderia ser eficaz para **Hiperamilasemia (hyperamylasemia)**, mas há **0 ensaios clínicos** e apenas **3 publicações** associadas, nenhuma delas avaliando de forma direta o tratamento dessa condição com o fármaco.

## Visão Geral Rápida

| Item | Conteúdo |
|------|------|
| Indicação Original | CEFALOSPORINAS |
| Nova Indicação Prevista | Hiperamilasemia (hyperamylasemia) |
| Pontuação de Previsão TxGNN | 0.9939 |
| Nível de Evidência | L5 |
| Situação no Mercado Brasileiro | Comercializado (registros ativos: 5 de 5) |
| Número de Registros | 5 (ativos: 5) |
| Decisão Recomendada | Hold |

## Por que Esta Previsão é Razoável?

Segundo as seções “Mechanism of Action” e “Microbiology” da bula aprovada pela FDA dos EUA (Prescribing Information) para Ceftriaxone Sodium (tradução não oficial): “A ceftriaxona é um fármaco antibacteriano. […] A ceftriaxona é um agente bactericida que atua por inibição da síntese da parede celular bacteriana. A ceftriaxona tem atividade na presença de algumas betalactamases, tanto penicilinases quanto cefalosporinases, de bactérias Gram-negativas e Gram-positivas.” Texto original em inglês: "Ceftriaxone is an antibacterial drug. […] Ceftriaxone is a bactericidal agent that acts by inhibition of bacterial cell wall synthesis. Ceftriaxone has activity in the presence of some beta-lactamases, both penicillinases and cephalosporinases, of Gram-negative and Gram-positive bacteria." ([DailyMed: Ceftriaxone And Dextrose (ceftriaxone) prescribing information, B. Braun Medical Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=67153914-16bc-490d-82d7-638061618467), versão de 2022-01-13; acessado em 2026-12-21). Sabe-se que a ceftriaxona é uma cefalosporina de terceira geração, que inibe a síntese da parede celular bacteriana.

A hiperamilasemia é um achado laboratorial (elevação da amilase no sangue), e não uma doença com alvo antibacteriano definido. Uma relação com a ceftriaxona seria, na melhor das hipóteses, indireta: o antibiótico pode reduzir complicações infecciosas, como colangite após procedimentos biliares, mas não atua sobre a elevação da amilase em si.

Além disso, a ceftriaxona pode causar pseudolitíase ou lama biliar, o que em teoria poderia contribuir para a elevação de enzimas pancreáticas. Assim, o sentido do efeito pode até ser oposto ao benefício. A pontuação alta do modelo não tem respaldo mecanístico aqui.

## Evidências de Ensaios Clínicos

Atualmente não há ensaios clínicos relacionados registrados.

## Evidências da Literatura

| PMID | Ano | Tipo | Periódico | Principais Achados |
|------|-----|------|------|---------|
| [10458061](https://pubmed.ncbi.nlm.nih.gov/10458061/) | 1999 | Estudo clínico (profilaxia) | Bratislavske lekarske listy | Em 30 pacientes após papilosfincterotomia endoscópica, 1 g de ceftriaxona como profilaxia foi comparado a nenhuma profilaxia; as bactérias da bile (Pseudomonas aeruginosa e E. coli) eram sensíveis ao fármaco. Não avalia tratamento da hiperamilasemia. |
| [7522351](https://pubmed.ncbi.nlm.nih.gov/7522351/) | 1994 | Coorte | Southern Medical Journal | Em 38 pacientes com hemorragia intracraniana, houve elevação de lipase e amilase sem pancreatite. Estudo sobre a hiperamilasemia, sem envolver a ceftriaxona. |
| [36263834](https://pubmed.ncbi.nlm.nih.gov/36263834/) | 2023 | Relato de caso | Revista Española de Enfermedades Digestivas | Síndrome de Weil com sangramento digestivo alto; relato isolado, sem demonstrar benefício da ceftriaxona na hiperamilasemia. |

## Informações de Comercialização no Brasil

<!-- licenses:begin -->

| Registro | Produto | Situação |
|------|------|------|
| 100431422 | TRIAXIN | Ativo |
| 100630003 | AMPLOSPEC | Ativo |
| 103700348 | TEUCEF | Ativo |
| 103700712 | CEFTRIAXONA DISSÓDICA | Ativo |
| 174200016 | CEFTRIAXONA SÓDICA | Ativo |

<!-- licenses:end -->

## Considerações de Segurança

Consulte a bula para informações de segurança.

Como ponto de atenção levantado na análise dos dados compilados: a ceftriaxona está associada à formação de lama biliar/pseudolitíase, o que pode ser relevante diante de enzimas pancreáticas elevadas.

## Conclusão e Próximos Passos

**Decisão: Hold**

**Justificativa:**
Não há ensaios clínicos nem estudo que avalie diretamente a ceftriaxona no tratamento da hiperamilasemia, e não há mecanismo plausível que sustente a previsão. A pontuação do modelo, isoladamente, não é suficiente para avançar.

**Para prosseguir, é necessário:**
- Obter advertências e contraindicações da bula na ANVISA, pois os dados de segurança estão incompletos
- Complementar os dados de mecanismo de ação
- Investigar, em dados clínicos, se a ceftriaxona eleva ou reduz a amilase (incluindo o papel da lama biliar)
- Gerar estudos que avaliem diretamente a hiperamilasemia como desfecho antes de qualquer reconsideração

<!-- review:begin log -->

## Registro de verificação

Abaixo, o registro de verificação desta página. A frase que dizia não haver dados sobre o mecanismo de ação foi substituída por um trecho da bula oficial ou da base de dados citada (com tradução não oficial); as previsões do modelo, os níveis de evidência e as conclusões não foram reescritos.

| Data da verificação | Item | Ação | Fonte |
|------|------|------|------|
| 2026-12-21 | Frase “não há dados sobre o mecanismo de ação” substituída por trecho da bula dos EUA | Frase sobre a falta de dados do mecanismo de ação substituída por um trecho com fonte | [DailyMed: Ceftriaxone And Dextrose (ceftriaxone) prescribing information, B. Braun Medical Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=67153914-16bc-490d-82d7-638061618467) |
| 2026-12-21 | Frase “não há dados sobre o mecanismo de ação” substituída por trecho da bula dos EUA | Frase sobre a falta de dados do mecanismo de ação substituída por um trecho com fonte | [DailyMed: Ceftriaxone And Dextrose (ceftriaxone) prescribing information, B. Braun Medical Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=67153914-16bc-490d-82d7-638061618467) |

<!-- review:end log -->

## Aviso de isenção de responsabilidade

Este conteúdo é apenas para fins de pesquisa e não constitui aconselhamento médico.
É necessária validação clínica antes de qualquer aplicação clínica.

---


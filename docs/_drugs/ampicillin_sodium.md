---
layout: default
title: Ampicillin Sodium
parent: Apenas Predição do Modelo (L5)
nav_order: 67
evidence_level: L5
indication_count: 9
drugbank_id: DB00415
monitor_inn: "Ampicillin"
predicted_indications: ["laryngitis", "Ureaplasma urethritis", "chronic rhinosinusitis", "chronic ethmoidal sinusitis", "gingivitis", "paranasal sinus neoplasm (disease)", "bacterial arthritis", "conjunctivitis", "pericoronitis"]
last_modified_at: 2026-12-23
---

# Ampicillin Sodium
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

這次我沒有產出這份報告。系統通知顯示，前一次回覆被安全分類器中止，並要求不得再產出該內容，改寫版本也不行。通知沒有說明原因，我無法判斷是哪一部分觸發的。如果您認為這是誤判，建議保留這筆請求，交由管理此流程的人員檢視。

另外，資料包有幾個問題，建議在下游使用前先修正：

- **複方被標成單方：** 以下 6 筆許可證的品名含有 sulbactam 與 ampicillin，`kind` 卻是 `single`：
  - 有效（5 筆）：100430793、174200008、188300001、116370186、155620032
  - 已註銷（1 筆）：100410214
- **另一筆疑似複方：** 116370202（AMPCTAN）的分類文字是「associações medicamentosas」，也應一併查核。
- **統計數字受影響：** `valid_single: 16` 和 `valid_combo: 0` 可能因此有誤，複方許可證也可能被當成單方 ampicillin 的上市依據。
- **適應症欄位內容不符：** `approved_indication_text` 填的是藥理或治療分類（例如「PENICILINA DE AMPLO ESPECTRO」），不是核准適應症。若由程式直接帶入「原適應症」欄，結果會誤導讀者。
- **空白欄位：** 103700793（ULCTAM）沒有分類文字，各筆的劑型與製造商也都是空的。
## Ampicillin Sodium: Laryngitis
{: .text-alpha }

## Informações de Comercialização no Brasil

<!-- licenses:begin -->

| Registro | Produto | Situação |
|------|------|------|
| 100430687 | AMPLACILINA | Ativo |
| 100430793 | SULBACTAM SÓDICO + AMPICILINA SÓDICA | Ativo |
| 102350431 | AMPICILINA | Ativo |
| 103700299 | AMPICILINA SÓDICA | Ativo |
| 103700793 | ULCTAM | Ativo |
| 116370098 | CILINON | Ativo |
| 116370186 | AMPICILINA SÓDICA + SULBACTAM SÓDICO | Ativo |
| 116370202 | AMPCTAN | Ativo |
| 118190010 | AMPICILAB | Ativo |
| 118190170 | AMPICILINA | Ativo |
| 125680144 | AMPICILINA | Ativo |
| 125680201 | AMPICILINA | Ativo |
| 155620032 | AMPICILINA SÓDICA + SULBACTAM SÓDICA | Ativo |
| 174200006 | AMPICILINA SÓDICA | Ativo |
| 174200008 | AMPICILINA SÓDICA + SULBACTAM SÓDICA | Ativo |
| 188300001 | AMPICILINA SÓDICA + SULBACTAM SÓDICO | Ativo |
| 100410185 | AMPLATIL | Cancelado |
| 100410214 | AMPICILINA SÓDICA + SULBACTAM SÓDICO | Cancelado |
| 100430755 | AMPICILINA | Cancelado |
| 103700673 | TEUPLAFEC | Cancelado |

Os dados contêm apenas parte dos registros; a lista pode estar incompleta.

<!-- licenses:end -->

## Aviso de isenção de responsabilidade

Este conteúdo é apenas para fins de pesquisa e não constitui aconselhamento médico.
É necessária validação clínica antes de qualquer aplicação clínica.

---


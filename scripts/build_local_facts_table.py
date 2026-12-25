#!/usr/bin/env python3
"""藥物頁「## Resumo dos fatos dos registros no Brasil」（程式產生的在地事實表）的薄殼（BrTxGNN，2026-12-25 建）。

共用程式在母 repo .claude/local_facts_table_lib.py（由 sync_site_tools.py 同步到 tools/txgnn/.claude/）。
不需要任何新來源：資料全部來自 snapshots/br_licenses.json.gz 的 drugs[<頁>].local
（scripts/build_license_snapshot.py 產生快照時依證據包 tfda.records 與事實層狀態數出來的分布）。

本站放哪些欄（2026-12-25 對全部 911 個快照頁、7,558＋2,294 筆現行有效登記逐欄量測，只放快照真的有、而且是分類的欄）：
  therapeutic_class    Classe terapêutica（ANVISA 原文，全站 391 種）
  regulatory_category  Categoria regulatória（Genérico／Similar／Novo／Específico…，共 9 種，巴西特有）
  kind                 Composição（single／combo，跟事實層同一套判定）
  company              Empresa detentora（ANVISA 原文，含 CNPJ，全站 533 家）
沒有放的欄：product_type（全站只有「MEDICAMENTO」一個值）、expiration_date／finalization_date（日期不是分類）、
  registration_number／product_name（逐筆識別資料，已逐筆列在市場段落的程式許可證表）。

**舊格式紀錄的 indication 併進 therapeutic_class**：證據包裡有兩種紀錄——2026-11 起依成分重建的 ANVISA 紀錄
（therapeutic_class／regulatory_category／company），與更早的收集器紀錄（license_id／ingredients／indication）。
後者的 `indication` 欄存的就是 ANVISA 的 CLASSE TERAPEUTICA（例「ANTICOAGULANTES」「ANTISSEPTICO」），
不是適應症文字；2026-12-25 量測：只有舊格式的頁 279 頁、兩種都有的頁只有 3 頁。所以在本檔把空的
therapeutic_class 補成同一筆的 indication（同一個 ANVISA 欄位、不同收集器的鍵），不這樣做會有 279 頁完全沒有可列的事實。

狀態（registro ativo）一律照事實層：build_license_snapshot.py 把 facts.licenses 的狀態寫進每一筆紀錄再交給共用程式，
2026-12-25 實測 911 頁的每一個登記號都在事實層裡（沒有對不到而被當成 unknown 的號）。

用法：python3 scripts/build_local_facts_table.py [--dry-run] [--refresh] [--check]
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
for _p in (ROOT / "tools" / "txgnn" / ".claude", Path("/home/user/txgnn/.claude")):
    if (_p / "local_facts_table_lib.py").exists():
        sys.path.insert(0, str(_p))
        break
import local_facts_table_lib as L  # noqa: E402

HEADING = "## Resumo dos fatos dos registros no Brasil"
BEFORE = [r"^## Considerações de Segurança\b", r"^## Conclusão e Próximos Passos\b",
          r"^## Registro de verificação\b", r"^## Aviso de isenção de responsabilidade\b"]
FIELDS = [("therapeutic_class", "Classe terapêutica", 6),
          ("regulatory_category", "Categoria regulatória", 5),
          ("kind", "Composição", 2),
          ("company", "Empresa detentora", 5)]

TEXT = {
    "country": "Brasil",
    "cols": ["Categoria", "Item (como consta na ANVISA)", "Registros vigentes"],
    "lead": ("Esta tabela é gerada pelo programa a partir dos dados abertos de medicamentos da ANVISA usados neste "
             "relatório. Os dados de {drug} têm {total_w}: {valid} vigente(s) e {cancelled} cancelado(s). "
             "Os números da tabela contam apenas os registros vigentes, e o texto da coluna de itens é transcrito "
             "da ANVISA, sem tradução."),
    "other": "mais {n} itens",
    "names": {"single": "Monofármaco", "combo": "Associação"},
    "units": {"total": ("registro", "registros"),
              "valid": ("registro vigente", "registros vigentes")},
    "tail": ("Fonte: dados abertos de medicamentos da ANVISA, conforme os dados usados neste relatório; "
             "contagem sobre {valid_w}. O programa recalcula esta tabela sempre que os dados "
             "de registro mudam. Consultado em {accessed}."),
    "summary": "Resumo dos fatos dos registros da ANVISA no {country} (contagem sobre {valid_w})",
    "finding": ("在地差異化（2026-12-25 用戶決定）：把頁面上 AI 寫的在地敘述換成程式產生、可重算的在地事實表；"
                "資料全部來自本站許可證快照（ANVISA 治療分類、法規類別、單方／複方、持證公司的分布，只數現行有效的登記），"
                "不需要新來源。模型預測、證據等級與其他正文不動。"),
    "note": ("Os números vêm dos dados de registro usados neste relatório e são recalculados pelo programa sempre "
             "que esses dados mudam."),
    "source": {"title": "ANVISA — dados abertos de medicamentos",
               "url": "https://dados.anvisa.gov.br/dados/DADOS_ABERTOS_MEDICAMENTOS.csv"},
}

CFG = L.Cfg(ROOT, "br", HEADING, BEFORE, TEXT, FIELDS)


def _norm(x):
    return re.sub(r"[^0-9a-z]", "", str(x).lower())


def local_from(tf, facts):
    """build_license_snapshot.py 用：證據包 tfda 區塊＋事實層那一筆 → 快照的 local 區塊。
    狀態照事實層 facts.licenses；事實層讀不到就不寫 local（不靜默當成 0）。
    舊格式紀錄的 indication（＝ANVISA CLASSE TERAPEUTICA）在 therapeutic_class 空的時候補進去（見檔頭）。"""
    if not facts:
        return None
    lic = {_norm(k): v for k, v in (facts.get("licenses") or {}).items()}
    recs = []
    for r in (tf.get("records") or []):
        rid = str(r.get("license_id") or r.get("registration_number") or "").strip()
        if not rid:
            continue
        d = dict(r, license_id=rid, license_status=lic.get(_norm(rid), "unknown"))
        if not str(d.get("therapeutic_class") or "").strip():
            d["therapeutic_class"] = str(d.get("indication") or "").strip()
        recs.append(d)
    return L.local_block(recs, [f[0] for f in FIELDS])


if __name__ == "__main__":
    sys.exit(L.run(CFG))

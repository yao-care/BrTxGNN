#!/usr/bin/env python3
"""藥物頁「## Ensaios clínicos registrados no Brasil」（在地試驗表）的薄殼（BrTxGNN，2026-12-25 建；照 ThTxGNN 試點）。

共用程式在母 repo .claude/local_trials_lib.py（由 sync_site_tools.py 同步到 tools/txgnn/.claude/），
為什麼要有這個區塊、跟既有「Evidências de Ensaios Clínicos」有什麼不同，都寫在那支的檔頭。
本檔只放本站差異：國別代碼（CTG 的 LocationCountry）、葡萄牙文（巴西）字樣、插入位置、紀錄 id 前綴。

試驗標題與試驗機構名**照 ClinicalTrials.gov 原文，不翻譯**；「Centro de pesquisa no Brasil」是這張表 30 站不會相同的在地欄。
機構名分隔符用「 · 」：2026-12-25 對巴西的 447 個試驗機構名實測，「 / 」4 次（例「Quanta Diagnóstico Nuclear / Medicina
Nuclear Alto da XV」），「 · 」0 次。

用法（repo 根目錄）：
  python3 scripts/build_local_trials.py                 # 查 CTG、寫索引與查核紀錄（接著跑 scripts/apply_drug_reviews.py）
  python3 scripts/build_local_trials.py --dry-run / --check / --check-online / --refresh
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
for _p in (ROOT / "tools" / "txgnn" / ".claude", Path("/home/user/txgnn/.claude")):
    if (_p / "local_trials_lib.py").exists():
        sys.path.insert(0, str(_p))
        break
import local_trials_lib as L  # noqa: E402

COUNTRY = "Brazil"             # CTG AREA[LocationCountry] 與回傳 locations[].country 都是這個字串（2026-12-25 實測）
HEADING = "## Ensaios clínicos registrados no Brasil"
BEFORE = [r"^## Informações de Comercialização no Brasil\b", r"^## Considerações de Segurança\b",
          r"^## Conclusão e Próximos Passos\b", r"^## Registro de verificação\b",
          r"^## Aviso de isenção de responsabilidade\b"]

TEXT = {
    "country": "Brasil",
    "cols": ["Número de registro", "Título do ensaio", "Fase", "Situação", "Participantes",
             "Centro de pesquisa no Brasil", "Período"],
    "lead": ("Esta tabela lista os ensaios clínicos intervencionais registrados no ClinicalTrials.gov que indicam "
             "{drug} como intervenção estudada e que têm pelo menos um centro de pesquisa no {country}. "
             "Ela não é a mesma coisa que a seção “Evidências de Ensaios Clínicos” desta página: aquela seção trata "
             "dos ensaios das indicações previstas pelo modelo, sem filtro de país, enquanto esta tabela responde se "
             "o medicamento tem ensaios registrados no {country}. "
             "Os títulos dos ensaios e os nomes dos centros são transcritos do registro e não foram traduzidos. "
             "O registro de um ensaio não é evidência de que o medicamento funcione para aquela indicação e não "
             "altera o nível de evidência nem a recomendação desta página."),
    "units": {"total": ("registro encontrado", "registros encontrados"),
              "shown": ("exibido", "exibidos")},
    "fac_sep": " · ",
    "fac_more": " e mais {n}",
    "tail": ("Fonte: ClinicalTrials.gov (filtro AREA[LocationCountry]Brazil AND AREA[StudyType]INTERVENTIONAL); "
             "{total_w}, {shown_w}, em ordem de fase e número de participantes. "
             "Consultado em {accessed}."),
    "summary": "Ensaios registrados no {country}: {n} (selecionados no ClinicalTrials.gov pelo país do centro de pesquisa)",
    "finding": ("在地差異化（2026-12-25 用戶決定）：本站沒有可程式取得的在地仿單，差異化靠 CTG 國別篩選的在地試驗表。"
                "只收本藥是介入、而且至少一個試驗機構在巴西的登記試驗；欄位照登錄原文、不翻譯，不寫 AI 的結論。"
                "模型預測、證據等級與其他正文不動。"),
    "note": ("Esta tabela mostra apenas o que consta no registro. O registro não é evidência de eficácia e nenhum "
             "nível de evidência desta página foi alterado."),
}

CFG = L.Cfg(ROOT, "br", COUNTRY, HEADING, BEFORE, TEXT)

if __name__ == "__main__":
    sys.exit(L.run(CFG))

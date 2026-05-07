#!/usr/bin/env python3
"""
NotebookLM integration tool.

Usage:
  python notebooklm_tool.py upload      --project <name> [--urls-file <path>] [--date YYYY-MM-DD]
  python notebooklm_tool.py upload-wiki --project <name> --file <path> [--title <title>]
  python notebooklm_tool.py list-sources --project <name>
  python notebooklm_tool.py clean-sources --project <name> [--dry-run]
  python notebooklm_tool.py query       --project <name> --question "<question>" --output <path>
  python notebooklm_tool.py export      --project <name> [--output <path>] [--focus <focus>]
"""

import asyncio
import argparse
import json
import sys
from datetime import date
from pathlib import Path

ROOT = Path(__file__).parent.parent
PROJECTS_DIR = ROOT / "projects"
VAULT_DIR = ROOT

# URL 來源的「已知」判斷：若 URL 已存在於 wiki/sources/ 或 syntheses/ 引用中，視為已知（已消化進 wiki）
# clean-sources 會刪除這些已被 wiki 吸收的 URL 來源，保留 Wiki Export 和 YouTube 影片
WIKI_EXPORT_TITLE_PREFIX = "Wiki Export"
KEEP_SOURCE_TYPES = {"youtube"}   # SourceType 字串，永遠保留


async def upload_urls(project_name: str, urls_file: Path | None, run_date: str):
    try:
        from notebooklm import NotebookLMClient
    except ImportError:
        print("ERROR: notebooklm-py not installed. Run: pip install notebooklm-py", file=sys.stderr)
        sys.exit(1)

    config = _load_config(project_name)

    if urls_file:
        all_urls_files = [urls_file]
    else:
        data_dir = PROJECTS_DIR / project_name / "data" / run_date
        all_urls_files = list(data_dir.glob("urls-*.json")) + list(data_dir.glob("urls.json"))
        if not all_urls_files:
            print(f"ERROR: 找不到 URL 檔案於 {data_dir}", file=sys.stderr)
            print("請先執行 /collect skill 收集資料", file=sys.stderr)
            sys.exit(1)

    all_urls = {}
    for f in all_urls_files:
        parsed = json.loads(f.read_text())
        # 支援兩種格式：純陣列 [...] 或物件 {"urls": [...]}
        items = parsed if isinstance(parsed, list) else parsed.get("urls", [])
        for item in items:
            url = item.get("url")
            if url and url not in all_urls:
                all_urls[url] = item

    print(f"準備上傳 {len(all_urls)} 個不重複 URL（來自 {len(all_urls_files)} 個檔案）")

    async with await NotebookLMClient.from_storage() as client:
        notebook_id = config.get("notebook_id")

        if not notebook_id:
            nb = await client.notebooks.create(f"GOD - {project_name}")
            notebook_id = nb.id
            _save_config(project_name, {**config, "notebook_id": notebook_id})
            print(f"✓ 建立 Notebook：{notebook_id}")

        for url, item in all_urls.items():
            try:
                await client.sources.add_url(notebook_id, url)
                print(f"✓ 上傳：{url}")
            except Exception as e:
                print(f"✗ 失敗：{url} — {e}")

    print(f"\n完成。Notebook ID：{notebook_id}")
    print(f"建議下一步：python notebooklm_tool.py upload-wiki --project {project_name} ...")


async def upload_wiki(project_name: str, wiki_file: Path, title: str | None, replace_old: bool = True):
    """將本地 wiki 合併匯出文件作為 pasted_text 上傳至 NotebookLM。
    replace_old=True（預設）：自動刪除 NotebookLM 中舊版「Wiki Export」來源，避免重複。
    """
    try:
        from notebooklm import NotebookLMClient
    except ImportError:
        print("ERROR: notebooklm-py not installed. Run: pip install notebooklm-py", file=sys.stderr)
        sys.exit(1)

    if not wiki_file.exists():
        print(f"ERROR: 找不到 Wiki Export 文件：{wiki_file}", file=sys.stderr)
        sys.exit(1)

    config = _load_config(project_name)
    notebook_id = config.get("notebook_id")
    if not notebook_id:
        print("ERROR: 尚無 notebook_id，請先執行 upload 建立 Notebook。", file=sys.stderr)
        sys.exit(1)

    text = wiki_file.read_text(encoding="utf-8")
    source_title = title or f"Wiki Export — {project_name} ({date.today().isoformat()})"

    async with await NotebookLMClient.from_storage() as client:
        # 刪除舊版 Wiki Export 來源
        if replace_old:
            sources = await client.sources.list(notebook_id)
            old_wiki_sources = [
                s for s in sources
                if s.title and s.title.startswith(WIKI_EXPORT_TITLE_PREFIX)
            ]
            if old_wiki_sources:
                print(f"移除舊版 Wiki Export 來源（{len(old_wiki_sources)} 個）...")
                for s in old_wiki_sources:
                    try:
                        await client.sources.delete(notebook_id, s.id)
                        print(f"  ✓ 已刪除：{s.title}")
                    except Exception as e:
                        print(f"  ✗ 刪除失敗：{s.title} — {e}")

        print(f"上傳 Wiki Export：{source_title}")
        print(f"  大小：{len(text):,} 字元 / {wiki_file.stat().st_size // 1024} KB")
        try:
            source = await client.sources.add_text(notebook_id, source_title, text, wait=True, wait_timeout=180.0)
            is_ready = getattr(source, "is_ready", False)
            is_error = getattr(source, "is_error", True)
            if is_error or not is_ready:
                raise RuntimeError(f"來源已建立但索引失敗（ready={is_ready}, error={is_error}）")
            print(f"✓ Wiki Export 已上傳並索引完成（source_id: {source.id}）")
        except Exception as e:
            print(f"✗ 上傳失敗：{e}", file=sys.stderr)
            sys.exit(1)

    print(f"\n完成。NotebookLM 現在可以查詢最新本地 wiki 知識。")


async def list_sources(project_name: str):
    """列出 NotebookLM notebook 中所有來源及其類型。"""
    try:
        from notebooklm import NotebookLMClient
    except ImportError:
        print("ERROR: notebooklm-py not installed.", file=sys.stderr)
        sys.exit(1)

    config = _load_config(project_name)
    notebook_id = config.get("notebook_id")
    if not notebook_id:
        print("ERROR: 尚無 notebook_id。", file=sys.stderr)
        sys.exit(1)

    async with await NotebookLMClient.from_storage() as client:
        sources = await client.sources.list(notebook_id)

    print(f"\nNotebook：{notebook_id}")
    print(f"來源總數：{len(sources)}\n")
    print(f"{'#':<4} {'類型':<18} {'標題/URL':<60}")
    print("-" * 85)
    for i, s in enumerate(sources, 1):
        kind = str(getattr(s, "kind", "unknown"))
        title = (s.title or getattr(s, "url", "") or "")[:58]
        print(f"{i:<4} {kind:<18} {title}")

    return sources


async def clean_sources(project_name: str, dry_run: bool = False):
    """清理 NotebookLM 中的重複或已知來源。

    刪除策略：
    1. 舊版 Wiki Export（標題以 "Wiki Export" 開頭，但非最新版）
    2. 已被 wiki 吸收的 URL 來源（URL 出現在 wiki/sources/ 或 syntheses/ 的 source_file 引用中）
    3. 完全重複的來源（同一 URL 出現兩次）

    永遠保留：
    - 最新版 Wiki Export（upload-wiki 剛上傳的那個）
    - YouTube 影片來源
    - 所有 papers 來源（arXiv 等學術資源）
    """
    try:
        from notebooklm import NotebookLMClient
    except ImportError:
        print("ERROR: notebooklm-py not installed.", file=sys.stderr)
        sys.exit(1)

    config = _load_config(project_name)
    notebook_id = config.get("notebook_id")
    if not notebook_id:
        print("ERROR: 尚無 notebook_id。", file=sys.stderr)
        sys.exit(1)

    # 收集 wiki 中已引用的 URL（已被消化進 wiki 的來源）
    absorbed_urls = _collect_absorbed_urls()
    print(f"wiki 已吸收的 URL 數量：{len(absorbed_urls)}")

    async with await NotebookLMClient.from_storage() as client:
        sources = await client.sources.list(notebook_id)
        print(f"NotebookLM 來源總數：{len(sources)}")

        # 分析要刪除哪些
        to_delete = []
        to_keep = []
        seen_urls: set[str] = set()
        wiki_exports = sorted(
            [s for s in sources if s.title and s.title.startswith(WIKI_EXPORT_TITLE_PREFIX)],
            key=lambda s: s.title,
            reverse=True,  # 最新版（字典序最大）排在前面
        )
        latest_wiki_export_id = wiki_exports[0].id if wiki_exports else None

        for s in sources:
            kind = str(getattr(s, "kind", "unknown"))
            title = s.title or ""
            # UNKNOWN 類型的來源 url 欄位為 None，URL 存在 title 中
            raw_url = getattr(s, "url", None) or ""
            url = raw_url or (title if title.startswith("http") else "")

            # 永遠保留：最新版 Wiki Export
            if s.id == latest_wiki_export_id:
                to_keep.append((s, "最新 Wiki Export"))
                continue

            # 刪除：舊版 Wiki Export
            if title.startswith(WIKI_EXPORT_TITLE_PREFIX):
                to_delete.append((s, "舊版 Wiki Export"))
                continue

            # 去重（先於「永遠保留」類別，確保 arXiv 等學術來源也被去重）
            if url and url in seen_urls:
                to_delete.append((s, "重複 URL"))
                continue
            if url:
                seen_urls.add(url)

            # 永遠保留（第一份）：YouTube、papers（arXiv/semanticscholar）
            if kind in KEEP_SOURCE_TYPES or "youtube.com" in url:
                to_keep.append((s, "YouTube 來源"))
                continue
            if "arxiv.org" in url or "semanticscholar.org" in url or "paperswithcode.com" in url:
                to_keep.append((s, "學術論文來源"))
                continue

            # 刪除：已被 wiki 吸收的 URL
            if url and url in absorbed_urls:
                to_delete.append((s, "已吸收至 wiki"))
                continue

            to_keep.append((s, "保留"))

        # 顯示分析結果
        print(f"\n將刪除：{len(to_delete)} 個來源")
        for s, reason in to_delete:
            title_or_url = (s.title or getattr(s, "url", ""))[:60]
            print(f"  ✗ [{reason}] {title_or_url}")

        print(f"\n將保留：{len(to_keep)} 個來源")
        for s, reason in to_keep:
            title_or_url = (s.title or getattr(s, "url", ""))[:60]
            print(f"  ✓ [{reason}] {title_or_url}")

        if dry_run:
            print("\n[dry-run 模式] 未實際刪除。移除 --dry-run 旗標後再次執行以確認刪除。")
            return

        if not to_delete:
            print("\n沒有需要刪除的來源。")
            return

        # 執行刪除
        print(f"\n開始刪除 {len(to_delete)} 個來源...")
        deleted = 0
        for s, reason in to_delete:
            title_or_url = (s.title or getattr(s, "url", ""))[:60]
            try:
                await client.sources.delete(notebook_id, s.id)
                print(f"  ✓ 已刪除：{title_or_url}")
                deleted += 1
            except Exception as e:
                print(f"  ✗ 刪除失敗：{title_or_url} — {e}")

        print(f"\n完成。已刪除 {deleted} 個來源，剩餘 {len(to_keep)} 個。")


def _collect_absorbed_urls() -> set[str]:
    """掃描 wiki/sources/ 和 wiki/syntheses/ 中引用的原始 URL，
    用於判斷哪些 URL 來源已被消化進 wiki（可從 NotebookLM 移除）。
    """
    absorbed = set()
    wiki_dir = VAULT_DIR / "wiki"

    for dir_name in ("sources", "syntheses"):
        dir_path = wiki_dir / dir_name
        if not dir_path.exists():
            continue
        for md_file in dir_path.glob("*.md"):
            content = md_file.read_text(encoding="utf-8")
            # 提取 frontmatter 中的 source_file 欄位（對應 raw/ 文件）
            # 以及正文中的明確 URL
            for line in content.splitlines():
                line = line.strip()
                if line.startswith("url:"):
                    url = line.split("url:", 1)[1].strip().strip('"').strip("'")
                    if url.startswith("http"):
                        absorbed.add(url)

    # 也掃描 raw/ 目錄中的 markdown 文件，提取其 url 欄位
    raw_dir = VAULT_DIR / "raw"
    for subdir in raw_dir.iterdir():
        if not subdir.is_dir() or subdir.name == "03-transcripts":
            continue
        for md_file in subdir.glob("*.md"):
            try:
                content = md_file.read_text(encoding="utf-8")
                in_frontmatter = False
                for line in content.splitlines():
                    if line.strip() == "---":
                        in_frontmatter = not in_frontmatter
                        continue
                    if in_frontmatter and line.startswith("url:"):
                        url = line.split("url:", 1)[1].strip().strip('"').strip("'")
                        if url.startswith("http"):
                            absorbed.add(url)
                        break
            except Exception:
                pass

    return absorbed


async def query_notebook(project_name: str, question: str, output_path: Path):
    try:
        from notebooklm import NotebookLMClient
    except ImportError:
        print("ERROR: notebooklm-py not installed.", file=sys.stderr)
        sys.exit(1)

    config = _load_config(project_name)
    notebook_id = config.get("notebook_id")
    if not notebook_id:
        print("ERROR: 尚無 notebook_id，請先執行 upload", file=sys.stderr)
        sys.exit(1)

    async with await NotebookLMClient.from_storage() as client:
        result = await client.chat.ask(notebook_id, question)

    today = date.today().isoformat()
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(
        f"---\nproject: {project_name}\ndate: {today}\nquestion: \"{question}\"\n---\n\n"
        f"# NotebookLM 查詢結果\n\n**問題**：{question}\n\n{result}\n"
    )
    print(f"✓ 查詢結果儲存：{output_path}")


EXPORT_QUESTIONS = {
    "standard": [
        "請以繁體中文回答：這些資料中的核心概念與模式是什麼？",
        "請以繁體中文回答：提到了哪些主要實體（人物、工具、公司、專案）？",
        "請以繁體中文回答：哪些洞察最能支持產品開發決策？",
        "請以繁體中文回答：目前還有哪些知識缺口或未解問題？",
    ],
    "competitor": [
        "請以繁體中文回答：各競品最薄弱的功能環節是什麼？列出具體缺口。",
        "請以繁體中文回答：競品之間最大的差異化在哪個維度？哪個維度尚無玩家做好？",
        "請以繁體中文回答：從用戶評論來看，用戶最常為了什麼原因離開哪個競品？",
        "請以繁體中文回答：新進入者有哪些被現有競品忽視的機會？",
        "請以繁體中文回答：哪些競品的定價策略被用戶認為不合理？原因是什麼？",
    ],
    "user-pain": [
        "請以繁體中文回答：整合所有用戶反饋，最高頻出現的前 5 個痛點是什麼？",
        "請以繁體中文回答：用戶願意付費解決哪些問題？有沒有明確的付費意願訊號？",
        "請以繁體中文回答：哪類用戶群體的痛點最嚴重、最迫切？",
        "請以繁體中文回答：用戶目前用什麼 workaround 解決問題？這說明了什麼需求？",
        "請以繁體中文回答：有哪些用戶自己都沒意識到，但在評論中反覆透露的需求？",
    ],
    "market": [
        "請以繁體中文回答：根據所有市場數據，這個市場的成長驅動力是什麼？",
        "請以繁體中文回答：哪個細分市場目前競爭最少、需求最明確？",
        "請以繁體中文回答：市場在地理或行業分布上有什麼不均衡的機會？",
        "請以繁體中文回答：監管、技術或社會趨勢對市場有什麼即將發生的影響？",
        "請以繁體中文回答：過去 2 年市場最大的變化是什麼？對新產品意味著什麼？",
    ],
    "product": [
        "請以繁體中文回答：綜合所有來源，最值得做的產品功能是哪 3 個？理由是什麼？",
        "請以繁體中文回答：哪些功能看起來重要但實際上需求不足？",
        "請以繁體中文回答：技術可行性最高、同時用戶需求最強的交集是什麼？",
        "請以繁體中文回答：什麼樣的 MVP 可以在 3 個月內驗證最關鍵的假設？",
        "請以繁體中文回答：哪些現有解決方案的整合機會可以快速獲取用戶？",
    ],
}


async def export_insights(project_name: str, output_path: Path | None, focus: str = "standard"):
    try:
        from notebooklm import NotebookLMClient
    except ImportError:
        print("ERROR: notebooklm-py not installed.", file=sys.stderr)
        sys.exit(1)

    config = _load_config(project_name)
    notebook_id = config.get("notebook_id")
    if not notebook_id:
        print("ERROR: 尚無 notebook_id，請先執行 upload", file=sys.stderr)
        sys.exit(1)

    questions = EXPORT_QUESTIONS.get(focus, EXPORT_QUESTIONS["standard"])
    today = date.today().isoformat()

    vault_transcript_dir = VAULT_DIR / "raw" / "03-transcripts"
    vault_transcript_dir.mkdir(parents=True, exist_ok=True)

    suffix = f"-{focus}" if focus != "standard" else ""
    default_path = vault_transcript_dir / f"{today}-{project_name}{suffix}.md"
    save_path = output_path or default_path

    combined = (
        f"---\n"
        f"project: {project_name}\n"
        f"date: {today}\n"
        f"type: transcript\n"
        f"focus: {focus}\n"
        f"raw_type: transcript\n"
        f"tags: [notebooklm, {focus}]\n"
        f"---\n\n"
        f"# NotebookLM 匯出：{project_name}（{focus}）\n"
        f"日期：{today}\n\n"
    )

    async with await NotebookLMClient.from_storage() as client:
        for q in questions:
            print(f"查詢：{q[:50]}...")
            try:
                result = await client.chat.ask(notebook_id, q)
                combined += f"## {q}\n\n{result}\n\n---\n\n"
            except Exception as e:
                combined += f"## {q}\n\n_查詢失敗：{e}_\n\n---\n\n"

    save_path.write_text(combined)
    print(f"✓ 匯出完成：{save_path}")
    print(f"建議下一步：/ingest --project {project_name}")


def _load_config(project_name: str) -> dict:
    config_path = PROJECTS_DIR / project_name / "config.json"
    if not config_path.exists():
        print(f"ERROR: 專案不存在：{config_path}", file=sys.stderr)
        sys.exit(1)
    return json.loads(config_path.read_text())


def _save_config(project_name: str, config: dict):
    config_path = PROJECTS_DIR / project_name / "config.json"
    config_path.write_text(json.dumps(config, indent=2, ensure_ascii=False))


def main():
    parser = argparse.ArgumentParser(
        description="NotebookLM integration tool",
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    subparsers = parser.add_subparsers(dest="command")

    up = subparsers.add_parser("upload", help="上傳 URL 清單至 NotebookLM")
    up.add_argument("--project", required=True)
    up.add_argument("--urls-file", type=Path, default=None, dest="urls_file")
    up.add_argument("--date", default=date.today().isoformat())

    uw = subparsers.add_parser("upload-wiki", help="上傳本地 Wiki Export 文件（pasted_text），自動替換舊版")
    uw.add_argument("--project", required=True)
    uw.add_argument("--file", required=True, type=Path, dest="wiki_file")
    uw.add_argument("--title", default=None)
    uw.add_argument("--no-replace", action="store_true", dest="no_replace",
                    help="不自動刪除舊版 Wiki Export（預設會刪除）")

    ls = subparsers.add_parser("list-sources", help="列出 NotebookLM 所有來源")
    ls.add_argument("--project", required=True)

    cs = subparsers.add_parser("clean-sources",
                               help="清理重複或已知（已吸收進 wiki）的 NotebookLM 來源")
    cs.add_argument("--project", required=True)
    cs.add_argument("--dry-run", action="store_true", dest="dry_run",
                    help="只顯示將刪除的來源，不實際刪除")

    qp = subparsers.add_parser("query", help="向 NotebookLM 提問並儲存結果")
    qp.add_argument("--project", required=True)
    qp.add_argument("--question", required=True)
    qp.add_argument("--output", required=True, type=Path)

    ep = subparsers.add_parser("export", help="批次匯出 NotebookLM 洞察至 raw/03-transcripts/")
    ep.add_argument("--project", required=True)
    ep.add_argument("--output", type=Path, default=None)
    ep.add_argument("--focus", default="standard",
                    choices=["standard", "competitor", "user-pain", "market", "product"])

    args = parser.parse_args()

    if args.command == "upload":
        asyncio.run(upload_urls(args.project, args.urls_file, args.date))
    elif args.command == "upload-wiki":
        asyncio.run(upload_wiki(args.project, args.wiki_file, args.title,
                                replace_old=not args.no_replace))
    elif args.command == "list-sources":
        asyncio.run(list_sources(args.project))
    elif args.command == "clean-sources":
        asyncio.run(clean_sources(args.project, dry_run=args.dry_run))
    elif args.command == "query":
        asyncio.run(query_notebook(args.project, args.question, args.output))
    elif args.command == "export":
        asyncio.run(export_insights(args.project, args.output, args.focus))
    else:
        parser.print_help()


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""
GOD Workflow Runner — Python 腳本入口。
此檔案負責 NotebookLM 相關步驟（upload / export）。
其他所有步驟（collect / ingest / 商業分析 / 規格書）請使用 Claude Code skills（.claude/skills/）。

Usage:
  python run.py upload --project <name> [--date YYYY-MM-DD]
  python run.py export --project <name> [--focus standard|competitor|user-pain|market|product]
  python run.py status --project <name>
  python run.py config --project <name> --field <field> --value <value>
"""

import argparse
import json
import subprocess
import sys
from datetime import date
from pathlib import Path

ROOT = Path(__file__).parent
SCRIPTS = ROOT / "scripts"
PROJECTS_DIR = ROOT / "projects"


def run_script(script: str, *args):
    result = subprocess.run(
        [sys.executable, str(SCRIPTS / script), *args],
        capture_output=False
    )
    return result.returncode


def cmd_upload(args):
    extra = ["--date", args.date] if args.date else ["--date", date.today().isoformat()]
    return run_script("notebooklm_tool.py", "upload", "--project", args.project, *extra)


def cmd_export(args):
    focus = args.focus or "standard"
    return run_script("notebooklm_tool.py", "export", "--project", args.project, "--focus", focus)


def cmd_status(args):
    return run_script("update_config.py", "--project", args.project, "--show")


def cmd_config(args):
    extra = []
    if args.append:
        extra = ["--field", args.field, "--append", args.append]
    elif args.field and args.value:
        extra = ["--field", args.field, "--value", args.value]
    return run_script("update_config.py", "--project", args.project, *extra)


def main():
    parser = argparse.ArgumentParser(
        description="GOD Python 腳本入口（NotebookLM 步驟）",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Claude Code Skills（在 Claude Code 中直接使用 /skill-name）：
  /research            一鍵執行完整五步驟
  /collect             資料收集（4 種模式）
  /dialogue            與 NotebookLM 深度對話
  /to-wiki             對話結論 → wiki 頁面
  /competitive /persona /market /query
  /mrd /prd /canvas /roadmap /gtm /pitch /spec
        """
    )
    subparsers = parser.add_subparsers(dest="command")

    # upload
    up = subparsers.add_parser("upload", help="上傳 URL 到 NotebookLM")
    up.add_argument("--project", required=True)
    up.add_argument("--date", default=None)

    # export
    ep = subparsers.add_parser("export", help="匯出 NotebookLM 洞察")
    ep.add_argument("--project", required=True)
    ep.add_argument("--focus", default="standard",
                    choices=["standard", "competitor", "user-pain", "market", "product"])

    # status
    sp = subparsers.add_parser("status", help="查看專案 config")
    sp.add_argument("--project", required=True)

    # config
    cp = subparsers.add_parser("config", help="更新 config.json 欄位")
    cp.add_argument("--project", required=True)
    cp.add_argument("--field", required=True)
    cp.add_argument("--value", default=None)
    cp.add_argument("--append", default=None)

    args = parser.parse_args()

    if args.command == "upload":
        sys.exit(cmd_upload(args))
    elif args.command == "export":
        sys.exit(cmd_export(args))
    elif args.command == "status":
        sys.exit(cmd_status(args))
    elif args.command == "config":
        sys.exit(cmd_config(args))
    else:
        parser.print_help()


if __name__ == "__main__":
    main()

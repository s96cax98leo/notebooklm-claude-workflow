#!/usr/bin/env python3
"""
Create a new GOD project with full commercial config.
Usage: python scripts/new_project.py --name <name> --topic "<topic>" --keywords "kw1,kw2"
       [--competitors "CompA,CompB"] [--target-market "B2B"] [--target-users "..."]
       [--business-model "SaaS"] [--search-depth 10]
"""

import argparse
import json
from datetime import date
from pathlib import Path

ROOT = Path(__file__).parent.parent
VAULT_DIR = ROOT


def create_project(
    name: str,
    topic: str,
    keywords: list[str],
    competitors: list[str] = None,
    target_market: str = "",
    target_users: str = "",
    business_model: str = "",
    search_depth: int = 10,
    language: str = "zh-TW,en",
):
    project_dir = ROOT / "projects" / name
    project_dir.mkdir(parents=True, exist_ok=True)
    (project_dir / "data").mkdir(exist_ok=True)
    (project_dir / "output").mkdir(exist_ok=True)

    today = date.today().isoformat()

    config = {
        "name": name,
        "topic": topic,
        "keywords": keywords,
        "competitors": competitors or [],
        "target_market": target_market,
        "target_users": target_users,
        "business_model_hypothesis": business_model,
        "notebook_id": None,
        "vault_path": str(VAULT_DIR),
        "search_depth": search_depth,
        "language": language,
        "stage": "discovery",
        "topics": [],
        "created": today,
        "last_collect": None,
        "last_dialogue": None,
        "last_wiki": None,
        "last_spec_date": None,
        "last_spec_version": None,
        "spec_history": [],
    }

    config_path = project_dir / "config.json"
    config_path.write_text(json.dumps(config, indent=2, ensure_ascii=False))

    print(f"✓ 專案建立：{project_dir}")
    print(f"✓ Config：{config_path}")
    print(f"\n建議下一步：")
    print(f"  /research --project {name} --topic \"研究主題\"")
    print(f"  或分步執行：")
    print(f"  /collect --project {name} --mode industry")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--name", required=True)
    parser.add_argument("--topic", required=True)
    parser.add_argument("--keywords", required=True, help="逗號分隔關鍵字")
    parser.add_argument("--competitors", default="", help="逗號分隔競品名稱")
    parser.add_argument("--target-market", default="", dest="target_market")
    parser.add_argument("--target-users", default="", dest="target_users")
    parser.add_argument("--business-model", default="", dest="business_model")
    parser.add_argument("--search-depth", type=int, default=10, dest="search_depth")
    parser.add_argument("--language", default="zh-TW,en")
    args = parser.parse_args()

    keywords = [k.strip() for k in args.keywords.split(",") if k.strip()]
    competitors = [c.strip() for c in args.competitors.split(",") if c.strip()] if args.competitors else []

    create_project(
        name=args.name,
        topic=args.topic,
        keywords=keywords,
        competitors=competitors,
        target_market=args.target_market,
        target_users=args.target_users,
        business_model=args.business_model,
        search_depth=args.search_depth,
        language=args.language,
    )


if __name__ == "__main__":
    main()

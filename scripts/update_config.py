#!/usr/bin/env python3
"""
Update specific fields in a project's config.json.
Used by skills (/spec, /ingest, /collect) to record state after operations.

Usage:
  python scripts/update_config.py --project <name> --field last_collect --value 2026-04-29
  python scripts/update_config.py --project <name> --field last_ingest --value 2026-04-29
  python scripts/update_config.py --project <name> --field stage --value analysis
  python scripts/update_config.py --project <name> --field notebook_id --value abc123
  python scripts/update_config.py --project <name> --spec-version 1.1 --feature-count 7
  python scripts/update_config.py --project <name> --field competitors --append "NewCompany"
  python scripts/update_config.py --project <name> --field keywords --append "new-keyword"
  python scripts/update_config.py --project <name> --show
"""

import argparse
import json
from datetime import date
from pathlib import Path

ROOT = Path(__file__).parent.parent
PROJECTS_DIR = ROOT / "projects"


def load_config(name: str) -> dict:
    p = PROJECTS_DIR / name / "config.json"
    if not p.exists():
        raise FileNotFoundError(f"專案不存在：{p}")
    return json.loads(p.read_text())


def save_config(name: str, config: dict):
    p = PROJECTS_DIR / name / "config.json"
    p.write_text(json.dumps(config, indent=2, ensure_ascii=False))


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--project", required=True)
    parser.add_argument("--field", help="要更新的欄位名稱")
    parser.add_argument("--value", help="新值（字串）")
    parser.add_argument("--append", help="附加到清單欄位的值")
    parser.add_argument("--spec-version", dest="spec_version", help="更新 spec 版本號")
    parser.add_argument("--feature-count", type=int, dest="feature_count", default=0)
    parser.add_argument("--show", action="store_true", help="顯示目前 config")
    args = parser.parse_args()

    config = load_config(args.project)

    if args.show:
        print(json.dumps(config, indent=2, ensure_ascii=False))
        return

    today = date.today().isoformat()

    if args.spec_version:
        config["last_spec_date"] = today
        config["last_spec_version"] = args.spec_version
        if "spec_history" not in config:
            config["spec_history"] = []
        config["spec_history"].append({
            "version": args.spec_version,
            "date": today,
            "feature_count": args.feature_count,
        })
        print(f"✓ spec 版本更新：v{args.spec_version}")

    elif args.field and args.append:
        if args.field not in config:
            config[args.field] = []
        if not isinstance(config[args.field], list):
            print(f"ERROR：{args.field} 不是清單欄位")
            return
        if args.append not in config[args.field]:
            config[args.field].append(args.append)
            print(f"✓ {args.field} 新增：{args.append}")
        else:
            print(f"已存在：{args.append}")

    elif args.field and args.value is not None:
        config[args.field] = args.value
        print(f"✓ {args.field} = {args.value}")

    save_config(args.project, config)


if __name__ == "__main__":
    main()

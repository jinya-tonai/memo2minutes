#!/usr/bin/env python3
"""Create a meeting folder scaffold under meetings/.

Usage:
  python3 scripts/new_meeting.py --title "クラシエ 定例" [--date 2026-12-28]
"""
import argparse, re, sys
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

def slugify(title: str) -> str:
    s = re.sub(r"\s+", "-", title.strip())
    s = re.sub(r'[\\/:*?"<>|]', "", s)
    return s or "meeting"

def main() -> int:
    p = argparse.ArgumentParser()
    p.add_argument("--title", required=True)
    p.add_argument("--root", default=str(ROOT), help="Data repository root (default: the folder containing this skill)")
    p.add_argument("--date", default=date.today().isoformat(), help="YYYY-MM-DD")
    args = p.parse_args()
    folder = Path(args.root).expanduser() / "meetings" / f"{args.date}_{slugify(args.title)}"
    if folder.exists():
        print(f"already exists: {folder}")
        return 1
    (folder / "materials").mkdir(parents=True)
    (folder / "transcript.txt").write_text("", encoding="utf-8")
    (folder / "meta.yaml").write_text(
        f'title: "{args.title}"\ndate: {args.date}\nparticipants: []\n', encoding="utf-8"
    )
    print(folder)
    return 0

if __name__ == "__main__":
    sys.exit(main())

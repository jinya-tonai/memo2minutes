#!/usr/bin/env python3
"""Glossary helper for memo2minutes (no external deps).

Usage:
  python3 scripts/glossary.py [--root <data-repo>] search <query>
  python3 scripts/glossary.py [--root <data-repo>] list
  python3 scripts/glossary.py [--root <data-repo>] check <file>
"""
import sys
from pathlib import Path

try:
    import yaml  # type: ignore
except ImportError:
    yaml = None

ROOT = Path(__file__).resolve().parent.parent
GLOSSARY = ROOT / "glossary" / "glossary.yaml"

def load_terms():
    if yaml is None:
        print("PyYAML not installed; read glossary.yaml directly instead.", file=sys.stderr)
        return []
    data = yaml.safe_load(GLOSSARY.read_text(encoding="utf-8")) or {}
    return data.get("terms") or []

def main() -> int:
    argv = sys.argv[1:]
    global GLOSSARY
    if argv[:1] == ["--root"]:
        GLOSSARY = Path(argv[1]).expanduser() / "glossary" / "glossary.yaml"
        argv = argv[2:]
    if not argv:
        print(__doc__); return 2
    cmd = argv[0]
    terms = load_terms()
    if cmd == "list":
        for t in terms:
            print(f"- {t['term']} ({t.get('definition','')}) count={t.get('count',0)}")
        return 0
    if cmd == "search" and len(argv) >= 2:
        q = argv[1].lower()
        hits = [t for t in terms if q in str(t).lower()]
        for t in hits:
            print(t)
        print(f"{len(hits)} hit(s)")
        return 0
    if cmd == "check" and len(argv) >= 2:
        text = Path(argv[1]).read_text(encoding="utf-8")
        found = 0
        for t in terms:
            for bad in t.get("misrecognitions") or []:
                if bad in text:
                    print(f"{bad} -> {t['term']}")
                    found += 1
        print(f"{found} known misrecognition(s)")
        return 0
    print(__doc__); return 2

if __name__ == "__main__":
    sys.exit(main())

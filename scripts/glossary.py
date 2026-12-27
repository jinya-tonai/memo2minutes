#!/usr/bin/env python3
"""Glossary helper for memo2minutes (no external deps).

Usage:
  python3 scripts/glossary.py search <query>     # search term/alias/misrecognition
  python3 scripts/glossary.py list               # list confirmed terms
  python3 scripts/glossary.py check <file>       # report known misrecognitions found in a transcript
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
    if len(sys.argv) < 2:
        print(__doc__); return 2
    cmd = sys.argv[1]
    terms = load_terms()
    if cmd == "list":
        for t in terms:
            print(f"- {t['term']} ({t.get('definition','')}) count={t.get('count',0)}")
        return 0
    if cmd == "search" and len(sys.argv) >= 3:
        q = sys.argv[2].lower()
        hits = [t for t in terms if q in str(t).lower()]
        for t in hits:
            print(t)
        print(f"{len(hits)} hit(s)")
        return 0
    if cmd == "check" and len(sys.argv) >= 3:
        text = Path(sys.argv[2]).read_text(encoding="utf-8")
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

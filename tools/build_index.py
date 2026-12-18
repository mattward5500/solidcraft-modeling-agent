#!/usr/bin/env python3
"""Rebuild library/index.json from every entry's entry.json.

  python3 tools/build_index.py          write library/index.json
  python3 tools/build_index.py --check  fail if library/index.json is out of date (used in CI)

The index is what the agent searches in Phase 0. Never edit it by hand.
"""

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LIBRARY = ROOT / "library"
FIELDS = ("id", "name", "summary", "teaches", "tags", "interfaces", "process", "status", "built_with")


def build() -> dict:
    entries = []
    for path in sorted(LIBRARY.glob("RL-*/entry.json")):
        entry = json.loads(path.read_text())
        record = {key: entry.get(key) for key in FIELDS}
        record["folder"] = path.parent.relative_to(ROOT).as_posix()
        record["parameters"] = [p["name"] for p in entry.get("parameters", [])]
        record["native_features"] = entry.get("native_features", [])
        entries.append(record)
    return {
        "schema_version": "1.0.0",
        "description": "Our own parametric reference models, built from scratch in SolidCraft.",
        "entries": entries,
    }


def main() -> int:
    text = json.dumps(build(), indent=2) + "\n"
    target = LIBRARY / "index.json"
    if "--check" in sys.argv:
        if not target.exists() or target.read_text() != text:
            print("library/index.json is out of date: run python3 tools/build_index.py")
            return 1
        print("library/index.json is up to date")
        return 0
    target.write_text(text)
    print(f"wrote {target.relative_to(ROOT)} with {len(build()['entries'])} entries")
    return 0


if __name__ == "__main__":
    sys.exit(main())

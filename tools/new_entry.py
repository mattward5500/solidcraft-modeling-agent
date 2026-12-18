#!/usr/bin/env python3
"""Start a library entry from library/_template.

  python3 tools/new_entry.py RL-004 heat_set_insert_boss "Heat-set insert boss"

Copies the template to library/RL-004_heat_set_insert_boss/ and fills in the id and name.
Then write build.json, fill entry.json and README.md, and run tools/check_entry.py --export.
"""

import json
import re
import shutil
import sys
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TEMPLATE = ROOT / "library" / "_template"


def main() -> int:
    if len(sys.argv) != 4:
        print(__doc__)
        return 2
    entry_id, slug, name = sys.argv[1:]
    if not re.fullmatch(r"RL-\d{3}", entry_id):
        sys.exit("the id looks like RL-004")
    if not re.fullmatch(r"[a-z0-9_]+", slug):
        sys.exit("the slug is lower snake case, like heat_set_insert_boss")
    if any((ROOT / "library").glob(f"{entry_id}_*")):
        sys.exit(f"{entry_id} already exists")
    folder = ROOT / "library" / f"{entry_id}_{slug}"
    shutil.copytree(TEMPLATE, folder)
    entry = json.loads((folder / "entry.json").read_text())
    entry.update(id=entry_id, name=name, created=date.today().isoformat())
    (folder / "entry.json").write_text(json.dumps(entry, indent=2) + "\n")
    readme = (folder / "README.md").read_text().replace("RL-000", entry_id).replace("Entry name", name)
    (folder / "README.md").write_text(readme)
    print(f"created {folder.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())

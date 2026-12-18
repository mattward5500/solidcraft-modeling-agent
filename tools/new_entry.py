#!/usr/bin/env python3
"""Start a library entry from library/_template.

  python3 tools/new_entry.py screw-and-insert-bosses "Screw and insert bosses"

Copies the template to library/screw-and-insert-bosses/ and fills in the id and name. The folder
name is the entry's id and the stem of its design files (screw-and-insert-bosses.json, .step,
.3mf): plain lower-case words joined by hyphens that say what the model is.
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
    if len(sys.argv) != 3:
        print(__doc__)
        return 2
    entry_id, name = sys.argv[1:]
    if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", entry_id):
        sys.exit("the name is lower-case words joined by hyphens, like screw-and-insert-bosses")
    folder = ROOT / "library" / entry_id
    if folder.exists():
        sys.exit(f"{entry_id} already exists")
    shutil.copytree(TEMPLATE, folder)
    entry = json.loads((folder / "entry.json").read_text())
    entry.update(id=entry_id, name=name, created=date.today().isoformat())
    (folder / "entry.json").write_text(json.dumps(entry, indent=2) + "\n")
    readme = (folder / "README.md").read_text().replace("library/entry-name", f"library/{entry_id}").replace("Entry name", name)
    (folder / "README.md").write_text(readme)
    print(f"created {folder.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())

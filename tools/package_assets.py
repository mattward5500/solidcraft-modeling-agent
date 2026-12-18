#!/usr/bin/env python3
"""Zip every library entry's model files for a GitHub release.

  python3 tools/check_entry.py --export --all     regenerate the files first
  python3 tools/package_assets.py                  writes dist/library-assets.zip

The zip holds each entry's <id>.step and <id>.3mf, with paths relative to library/
(fit-test-coupon/fit-test-coupon.step). Attach it to a release named for the library version;
tools/setup.py downloads the latest release's copy and unzips it into library/.
These files are kept out of git so the repo stays small; build.json rebuilds them.
"""

import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LIBRARY = ROOT / "library"
PATTERNS = ("[!_]*/*.step", "[!_]*/*.3mf")


def main() -> int:
    files = sorted(f for pattern in PATTERNS for f in LIBRARY.glob(pattern))
    entries = sorted(p.parent for p in LIBRARY.glob("[!_]*/entry.json"))
    missing = [e.name for e in entries if not any(f.parent == e for f in files)]
    if missing:
        print(f"no model files for {', '.join(missing)}: run tools/check_entry.py --export --all first")
        return 1
    out = ROOT / "dist" / "library-assets.zip"
    out.parent.mkdir(exist_ok=True)
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED, compresslevel=9) as archive:
        for file in files:
            archive.write(file, file.relative_to(LIBRARY).as_posix())
    size = out.stat().st_size / 1e6
    print(f"wrote {out.relative_to(ROOT)}: {len(files)} files from {len(entries)} entries, {size:.1f} MB")
    return 0


if __name__ == "__main__":
    sys.exit(main())

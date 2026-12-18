#!/usr/bin/env python3
"""Check one library entry, or every entry, against its entry.json.

For each entry this:
  1. rebuilds the part from build.json in a fresh design,
  2. walks every parameter in entry.json to its min, its max and back to its default,
     inspecting the design after each change (no failing feature, every sketch at 0 dof,
     every body closed),
  3. runs each case in entry.json "checks" from the defaults and compares the named body's
     volume and bounding box with the expected values,
  4. confirms the committed design file (<id>.json) opens and rebuilds.

With --export it also rewrites <id>.json (plain JSON, no cached model) and preview.png, which
are committed, and <id>.step and <id>.3mf, which are not (they ship in the release zip made by
tools/package_assets.py). All of them come from build.json.

Needs solidcraft-cli on PATH (pip install solidcraft, or the SolidCraft app's CLI).

  python3 tools/check_entry.py library/RL-001_fit_coupon
  python3 tools/check_entry.py --all
  python3 tools/check_entry.py --export library/RL-001_fit_coupon
"""

from __future__ import annotations

import argparse
import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LIBRARY = ROOT / "library"
INSPECT = {"command": "document.inspect", "params": {"measure": True}}


def cli() -> str:
    for name in ("solidcraft-cli", "solidcraft"):
        found = shutil.which(name)
        if found:
            return found
    sys.exit("solidcraft-cli not found: pip install solidcraft, or put the app's CLI on PATH")


def run(args: list[str]) -> subprocess.CompletedProcess:
    return subprocess.run([cli(), *args], capture_output=True, text=True)


def run_script(commands: list, design: Path | None = None) -> list:
    with tempfile.TemporaryDirectory() as tmp:
        script = Path(tmp) / "script.json"
        script.write_text(json.dumps({"commands": commands}))
        args = ["run", str(script), "--results"]
        if design:
            args += ["--in", str(design)]
        done = run(args)
    if done.returncode:
        raise RuntimeError(done.stderr.strip() or done.stdout.strip())
    return json.loads(done.stdout)


def state_problems(label: str, inspect: dict) -> list[str]:
    problems = []
    for feature in inspect.get("timeline", []):
        if feature.get("error"):
            problems.append(f"{label}: feature {feature['name']!r} fails: {feature['error']}")
        if feature.get("warning"):
            print(f"  WARN {label}: feature {feature['name']!r}: {feature['warning']}")
    for sketch in inspect.get("sketches", []):
        if sketch.get("dof", 0) != 0:
            problems.append(f"{label}: sketch {sketch['name']!r} has {sketch['dof']} dof left")
    for body in inspect.get("bodies", []):
        if body.get("closed") is False:
            problems.append(f"{label}: body {body['name']!r} is not closed")
        if body.get("error"):
            problems.append(f"{label}: body {body['name']!r} cannot be measured: {body['error']}")
    return problems


def close(actual: float, expected: float, rel: float, absolute: float = 1e-3) -> bool:
    return abs(actual - expected) <= max(absolute, rel * abs(expected))


def check_entry(folder: Path, export: bool) -> list[str]:
    entry = json.loads((folder / "entry.json").read_text())
    entry_id = entry["id"]
    build = folder / "build.json"
    commands = json.loads(build.read_text())["commands"]
    problems: list[str] = []

    with tempfile.TemporaryDirectory() as tmp:
        design = Path(tmp) / f"{entry_id}.json"
        done = run(["run", str(build), "--save", str(design)])
        if done.returncode:
            return [f"build.json does not rebuild: {done.stderr.strip()}"]
        problems += state_problems("default", run_script([INSPECT], design)[-1])

        # Walk every parameter to both ends of its range and back, one change after another.
        walk, labels = [], []
        for param in entry.get("parameters", []):
            unit = param.get("unit", "")
            for which in ("min", "max", "default"):
                if which not in param:
                    continue
                value = f"{param[which]} {unit}".strip()
                walk.append({"command": "parameters.change", "params": {"name": param["name"], "expression": value}})
                walk.append(INSPECT)
                labels.append(f"{param['name']}={value}")
        if walk:
            try:
                results = run_script(walk, design)
                inspects = [r for r, c in zip(results, walk) if c is INSPECT]
                for label, inspect in zip(labels, inspects):
                    problems += state_problems(label, inspect)
            except RuntimeError as error:
                problems.append(f"parameter walk failed: {error}")

        # Frozen checks, each from the defaults.
        for number, check in enumerate(entry.get("checks", []), 1):
            case = check.get("case", {})
            steps = [{"command": "parameters.change", "params": {"name": n, "expression": v}} for n, v in case.items()]
            label = f"check {number} {case or 'defaults'}"
            try:
                inspect = run_script([*steps, INSPECT], design)[-1]
            except RuntimeError as error:
                problems.append(f"{label}: {error}")
                continue
            problems += state_problems(label, inspect)
            bodies = {b["name"]: b for b in inspect.get("bodies", [])}
            body = bodies.get(check["body"])
            if body is None:
                problems.append(f"{label}: no body named {check['body']!r} (have {sorted(bodies)})")
                continue
            rel = check.get("rel_tol", 2e-4)
            if "volume_mm3" in check and not close(body["volume_mm3"], check["volume_mm3"], rel):
                problems.append(f"{label}: volume {body['volume_mm3']:.3f} mm3, expected {check['volume_mm3']}")
            for key, side in (("bbox_min", "min"), ("bbox_max", "max")):
                if key in check:
                    got = body["bbox"][side]
                    if not all(close(a, e, rel) for a, e in zip(got, check[key])):
                        problems.append(f"{label}: {key} {[round(v, 3) for v in got]}, expected {check[key]}")

        if export:
            step = folder / f"{entry_id}.step"
            mesh = folder / f"{entry_id}.3mf"
            committed = folder / f"{entry_id}.json"
            done = run(["run", str(build), "--out", str(step), "--out", str(mesh)])
            if done.returncode:
                problems.append(f"STEP and 3MF export failed: {done.stderr.strip()}")
            save = [*commands, {"command": "file.save", "params": {"path": str(committed), "format": "json", "cache": False}}]
            try:
                run_script(save)
            except RuntimeError as error:
                problems.append(f"design save failed: {error}")
            done = run(["snapshot", str(build), "--out", str(folder / "preview.png"), "--view", "iso",
                        "--width", "800", "--height", "600", "--no-axes"])
            if done.returncode:
                problems.append(f"preview failed: {done.stderr.strip()}")

    committed = folder / f"{entry_id}.json"
    if committed.exists():
        done = run(["eval", str(committed), "--quiet"])
        if done.returncode:
            problems.append(f"{committed.name} does not rebuild: {done.stderr.strip()}")
    else:
        problems.append(f"{committed.name} is missing (run with --export)")
    return problems


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("entries", nargs="*", type=Path)
    parser.add_argument("--all", action="store_true", help="check every entry in library/")
    parser.add_argument("--export", action="store_true", help="rewrite <id>.json, preview.png, <id>.step and <id>.3mf")
    args = parser.parse_args()
    folders = sorted(p.parent for p in LIBRARY.glob("RL-*/entry.json")) if args.all else args.entries
    if not folders:
        print("no entries to check")
        return 0
    failed = 0
    for folder in folders:
        print(f"== {folder.name}")
        problems = check_entry(folder.resolve(), args.export)
        for problem in problems:
            print(f"  FAIL {problem}")
        print("  PASS" if not problems else f"  {len(problems)} problem(s)")
        failed += bool(problems)
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())

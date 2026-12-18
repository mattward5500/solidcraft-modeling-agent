
"""Rebuild/check native parts, exported geometry and required parameter edits."""
import json
import math
import os
from pathlib import Path
import re
import subprocess
import tempfile
import zipfile
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
CLI = os.environ.get("SOLIDCRAFT_CLI", "solidcraft-cli")
CASES = {
    "rear-io-plate": ([90, 36, 3], "plate_l=100 mm", [100, 36, 3]),
    "electronics-tray": ([84, 54, 21], "case_w=60 mm", [84, 60, 21]),
    "electronics-lid": ([84, 54, 5], "case_w=60 mm", [84, 60, 5]),
}

def cli(*args):
    return json.loads(subprocess.check_output([CLI, *map(str, args)]))

def require(condition, error):
    if not condition:
        raise ValueError(error)

def body(report, expected):
    bodies = report["bodies"]
    require(len(bodies) == 1, "Expected a single body")
    b = bodies[0]
    require(b["closed"] and b["volume_mm3"] > 0 and not b.get("error"),
            "Expected a closed and measurable solid")
    require(b["kernel"]["shells"] == 1, "Expected one shell")
    dims = [hi-lo for lo, hi in zip(b["bbox"]["min"], b["bbox"]["max"])]
    require(all(math.isclose(a, c, abs_tol=0.01) for a, c in zip(dims, expected)),
            f"Expected bounds {expected}, measured {dims}")
    return b["volume_mm3"]

def inspect_step(path):
    # Inspect the narrow STEP entity set written for these reference parts.
    # This is not a general-purpose STEP parser.
    s = path.read_text()
    points = {i: tuple(round(float(x), 4) for x in xyz.split(","))
              for i, xyz in re.findall(r"#(\d+)=CARTESIAN_POINT\('[^']*',\(([^)]*)\)\);", s)}
    axes = dict(re.findall(r"#(\d+)=AXIS2_PLACEMENT_3D\('[^']*',#(\d+),[^;]+\);", s))
    circles = {(points[axes[a]][:2], round(float(r), 4))
               for a, r in re.findall(r"CYLINDRICAL_SURFACE\('[^']*',#(\d+),([^);]+)\);", s)}
    vertices = {points[i][:2] for i in re.findall(r"VERTEX_POINT\('[^']*',#(\d+)\);", s)}
    return circles, vertices

def check_interface(slug, path):
    circles, vertices = inspect_step(path)
    if slug == "rear-io-plate":
        expected = {((x, y), 1.7) for x in (-33, 33) for y in (-11, 11)}
        require({(x, y) for x in (0.5, 15.5) for y in (-2.5, 6.5)} <= vertices,
                "The connector window moved or resized")
    elif slug == "electronics-tray":
        expected = ({((x, y), 1.25) for x in (-36,36) for y in (-18,18)}
                    | {((x, y), 1.1) for x in (-23,23) for y in (-10,10)})
    else:
        expected = {((x, y), 1.7) for x in (-36,36) for y in (-18,18)}
    require(expected <= circles, f"{slug}: mount centers/radii do not match: {circles}")

def check_3mf(path):
    with zipfile.ZipFile(path) as archive:
        models = [n for n in archive.namelist() if n.lower().endswith(".model")]
        require(models, "3MF has no model")
        doc = ET.fromstring(archive.read(models[0]))
        require(doc.get("unit", "millimeter") == "millimeter", "Wrong 3MF units")
        require(doc.findall(".//{*}vertex") and doc.findall(".//{*}triangle")
                and doc.findall(".//{*}item"), "3MF lacks printable mesh/build item")

def main():
    for slug, (baseline, param, resized) in CASES.items():
        prefix = ROOT / "library" / slug
        with tempfile.TemporaryDirectory() as temp:
            tmp = Path(temp)
            with (prefix / "build.json").open() as f:
                source = json.load(f)
            results = cli("run", prefix/"build.json", "--param-check", "strict", "--results")
            if isinstance(results, dict):
                results = results["results"]
            draws = [r["sketch"] for r in results if isinstance(r.get("sketch"), dict)]
            expected_draws = sum(c["command"].startswith(("sketch.rectangle.", "sketch.circle."))
                                 for c in source["commands"])
            require(len(draws) == expected_draws and
                    all(r["solved"] and r["dof"] == 0 for r in draws),
                    f"{slug}: incomplete or unconstrained sketch")
            native = prefix/"design.sc"
            a = body(cli("eval", native), baseline)
            require(math.isclose(a, body(cli("eval", prefix/"build.json"), baseline), rel_tol=1e-6),
                    "Native design volume doesn't match source")
            rebuilt = tmp/"changed.sc"
            step = tmp/"changed.step"
            b = body(cli("run", native, "--param", param, "--save", rebuilt, "--out", step), resized)
            require(abs(a-b) > 1, "Independent dimension edit did not change volume")
            require(math.isclose(b, body(cli("eval", rebuilt), resized), rel_tol=1e-6),
                    "Saved variation did not reopen consistently")
            check_interface(slug, prefix/"part.step")
            check_interface(slug, step)
            check_3mf(prefix/"part.3mf")
            for preview in prefix.glob("*.png"):
                require(preview.read_bytes()[:8] == b"\x89PNG\r\n\x1a\n", "Invalid preview")
            require((prefix/"preview.png").is_file(), "Missing primary preview")
            print(f"PASS {slug}: {len(draws)} fully constrained draw steps; "
                  f"{baseline} -> {resized} mm, fixed interfaces and closed solid")
if __name__ == "__main__":
    main()

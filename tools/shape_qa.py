#!/usr/bin/env python3
"""Silhouette and section QA for the organic shape studies (single-body lofts and revolves).

Rebuilds library/<id>/build.json (optionally with --param NAME=EXPR overrides, as the change test does), then:
  * takes inspect.silhouette in each --view (parallel projection, so it is the orthographic outline) and reads the upper
    envelope of the mask: its peaks (local maxima with a prominence of at least --prom mm) and the number of slope reversals;
  * with --slice AXIS=v1,v2,... cuts the body to a thin slab at each position (AXIS x, y or z) and reports the slab's bounding box,
    so sections BETWEEN loft stations can be compared with the values the controls predict.

  python3 tools/shape_qa.py library/crown-wedge --view front --view top --param crest_x="64.8 mm" --slice x=40,45,50
"""
import argparse, json, shutil, subprocess, sys, tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def run(commands, params):
    with tempfile.TemporaryDirectory() as tmp:
        script = Path(tmp) / "s.json"
        script.write_text(json.dumps({"commands": commands}))
        args = [shutil.which("solidcraft-cli"), "run", str(script), "--results", "--quiet"]
        for p in params:
            args += ["--param", p]
        done = subprocess.run(args, capture_output=True, text=True)
    if done.returncode:
        sys.exit(done.stderr.strip() or done.stdout.strip())
    return json.loads(done.stdout)


def envelope(result, upper=True):
    mask, box, mm = result["mask"], result["box_mm"], result["mm_per_px"]
    rows = len(mask)
    width = max((r[-1][1] for r in mask if r), default=0)
    u0, v1, v0 = box[0][0], box[1][1], box[0][1]
    out = []
    for col in range(width):
        hit = [i for i, r in enumerate(mask) if any(a <= col < b for a, b in r)]
        if hit:
            row = min(hit) if upper else max(hit)
            out.append((u0 + (col + 0.5) * mm, v1 - (row + (0.5 if upper else 0.5)) * mm))
    return out


def peaks(env, prom):
    """local maxima whose prominence is at least prom (mm): the dip on both sides before a higher point must reach prom"""
    pts, found = [v for _, v in env], []
    for i in range(1, len(pts) - 1):
        if pts[i] >= pts[i - 1] and pts[i] > pts[i + 1]:
            lo_l = min(pts[:i + 1][::-1][:next((k for k, v in enumerate(pts[:i + 1][::-1]) if v > pts[i]), i + 1)], default=pts[i])
            lo_r = min(pts[i:][:next((k for k, v in enumerate(pts[i:]) if v > pts[i]), len(pts) - i)], default=pts[i])
            if pts[i] - max(lo_l, lo_r) >= prom:
                found.append((round(env[i][0], 2), round(pts[i], 2)))
    return found


def upward_bend(env, span_mm=2.0):
    """largest amount (mm) by which the upper envelope bends the wrong way for a convex outline: env[i-k] + env[i+k] - 2 env[i]
    over a span of span_mm. A convex outline gives <= 0 (plus about one pixel of noise); a dip or an inflection gives a positive value."""
    step = max(1, int(round(span_mm / (env[1][0] - env[0][0]))))
    return max((env[i - step][1] + env[i + step][1] - 2 * env[i][1] for i in range(step, len(env) - step)), default=0.0)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("entry")
    ap.add_argument("--param", action="append", default=[])
    ap.add_argument("--view", action="append", default=[])
    ap.add_argument("--prom", type=float, default=0.15)
    ap.add_argument("--rows", type=int, default=600)
    ap.add_argument("--body", default="Body1", help="body name to slice (default Body1)")
    ap.add_argument("--slice", action="append", default=[])
    ap.add_argument("--thickness", type=float, default=0.2)
    a = ap.parse_args()
    folder = Path(a.entry) if Path(a.entry).is_absolute() else ROOT / a.entry
    build = json.loads((folder / "build.json").read_text())["commands"]
    report = {"entry": folder.name, "params": a.param}
    for view in a.view:
        res = run(build + [{"command": "inspect.silhouette", "params": {"view": view, "rows": a.rows}}], a.param)[-1]
        res = res.get("result", res)
        env = envelope(res)
        pk = peaks(env, a.prom)
        m = max(v for _, v in env)
        report[view] = {"extent_mm": [round(env[0][0], 2), round(env[-1][0], 2)], "max_mm": round(max(v for _, v in env), 2), "peaks": pk, "peak_count": len(pk), "max_upward_bend_mm": round(upward_bend(env), 3),
                        "min_mm": round(min(v for _, v in env), 2),
                        "crest_centre_mm": round(sum(u for u, v in env if v >= m - 0.1) / sum(1 for u, v in env if v >= m - 0.1), 2)}
    for spec in a.slice:
        axis, vals = spec.split("=")
        out = []
        for v in vals.split(","):
            lo = f"({v}) - {a.thickness/2}"
            box = {"x": ["length", "width", "height"]}
            corner = {"x": [lo, -500, -500], "y": [-500, lo, -500], "z": [-500, -500, lo]}[axis]
            size = {"x": [a.thickness, 1000, 1000], "y": [1000, a.thickness, 1000], "z": [1000, 1000, a.thickness]}[axis]
            cmds = build + [{"command": "solid.box", "params": {"corner": corner, "length": size[0], "width": size[1], "height": size[2], "body_name": "SliceTool", "operation": "new"}},
                            {"command": "solid.combine", "params": {"target": a.body, "tools": ["SliceTool"], "operation": "intersect"}},
                            {"command": "inspect.measure", "params": {}}]
            m = run(cmds, a.param)[-1]
            m = m.get("result", m)
            b = m["bodies"][0]
            out.append({axis: v, "bbox_min": [round(x, 3) for x in b["bbox"]["min"]], "bbox_max": [round(x, 3) for x in b["bbox"]["max"]], "volume": round(b["volume_mm3"], 2)})
        report[f"slice_{axis}"] = out
    print(json.dumps(report, indent=1))


main()

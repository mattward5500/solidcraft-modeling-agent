#!/usr/bin/env python3
"""Before/after parameter test for quick-change-pcb-test-fixture: swap in a second board nest, the base stays fixed
and every probe still lands on its pad within its travel.

Rebuilds build.json for each case, changes the board parameters (board size, thickness, the four pad positions) the way
a second nest and probe plate would, then checks
  - the fixed parts (Base, Clamp) have the same volume and bounding box as before, and so do the swappable parts' outsides
    (Nest and Probe Plate bounding boxes, and the Probe Plate's volume: the same four holes, moved),
  - for each probe: the probe's X, Y (its bounding box) equals its pad's X, Y (the Ref Pad's bounding box) and its hole's
    centre in the plate (inspect.holes), to 0.001 mm; its tip is at the pad's top face,
  - the probe's compression (pad top - plate underside + tip_out, with tip_out = b_below + head_free) equals c_nom and stays inside
    c_lo + pcb_tol to c_hi - pcb_tol (the travel the board's thickness tolerance can use),
  - the position error budget: pad radius - head radius - pos_err >= 0, with pos_err = nest_clear + board_clear + peg_clear + probe_clear/2,
  - the web between a probe hole and every other hole or the plate's edge is at least 1 mm,
  - no interference between any bodies, no failing feature, every sketch at 0 dof.
Writes parameter-test-results.json and exits 1 if any rule fails.

  python3 parameter_test.py            (needs solidcraft on PATH)
"""
import json, math, subprocess, sys, tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
A = {}
B = {"board_l": "30 mm", "board_w": "20 mm", "pcb_t": "1 mm", "pad_a_x": "-10 mm", "pad_a_y": "6 mm", "pad_b_x": "10 mm", "pad_b_y": "6 mm",
     "pad_c_x": "-10 mm", "pad_c_y": "-6 mm", "pad_d_x": "6 mm", "pad_d_y": "-8 mm"}
C = {"board_l": "44 mm", "board_w": "32 mm", "pcb_t": "2.4 mm", "pad_a_x": "-12 mm", "pad_a_y": "5 mm", "pad_b_x": "4 mm", "pad_b_y": "8 mm",
     "pad_c_x": "-3 mm", "pad_c_y": "-8 mm", "pad_d_x": "13 mm", "pad_d_y": "-3 mm"}
CASES = [
    ("before: board A, 40 x 28 x 1.6 mm", A, True),
    ("after: board B, 30 x 20 x 1.0 mm, pad D moved", B, True),
    ("after: board C, 44 x 32 x 2.4 mm, scattered pads", C, True),
    ("board B, loosest fits, 4 mm pads", dict(B, nest_clear="0.4 mm", board_clear="0.6 mm", peg_clear="0.4 mm", probe_clear="0.15 mm", pad_d="4 mm"), False),
    ("board B, tightest fits, 2 mm pads", dict(B, nest_clear="0.1 mm", board_clear="0.15 mm", peg_clear="0.1 mm", probe_clear="0 mm", pad_d="2 mm"), False),
    ("board A, compression 0.8 mm (plate stops move)", {"c_nom": "0.8 mm"}, False),
    ("board A, compression 2.2 mm (plate stops move)", {"c_nom": "2.2 mm"}, False),
]
D = dict(nest_clear=.2, board_clear=.3, peg_clear=.2, probe_clear=.05, pad_d=2.5, c_nom=1.5, barrel_d=1.0, head_d=.7, probe_free_len=16, barrel_len=12.5,
         b_below=1.0, pcb_tol=.15, c_lo=.5, stroke=3.0, nest_up=1.0, cu_t=.035)
def val(case, k): return float(str(case.get(k, D[k])).split()[0])

def run(cmds):
    with tempfile.TemporaryDirectory() as tmp:
        f = Path(tmp) / "s.json"; f.write_text(json.dumps({"commands": cmds}))
        done = subprocess.run(["solidcraft", "run", str(f), "--results"], capture_output=True, text=True)
    if done.returncode: sys.exit(done.stderr[-2000:])
    return json.loads(done.stdout)

build = [c for c in json.loads((HERE / "build.json").read_text())["commands"] if c["command"] != "inspect.interference"]
PROBES = [("a", "Ref Probe A", "Ref Pad A", "Probe Hole A"), ("b", "Ref Probe B", "Ref Pad B", "Probe Hole B"),
          ("c", "Ref Probe C", "Ref Pad C", "Probe Hole C"), ("d", "Ref Probe D", "Ref Pad D", "Probe Hole D")]
out, before, failed = [], None, []
for label, case, fixed in CASES:
    cmds = [{"command": "parameters.change", "params": {"name": n, "expression": v}} for n, v in case.items()]
    cmds += [{"command": "inspect.holes", "params": {"body": "Probe Plate"}},
             {"command": "inspect.interference", "params": {}},
             {"command": "document.inspect", "params": {"measure": True}}]
    res = run(build + cmds)[len(build) + len(case):]
    holes = {h["source_feature"]["name"]: h for h in res[0]["holes"]}
    inter = [f"{x['a']} | {x['b']} {x['volume_mm3']:.2f} mm3" for x in res[1].get("interferences", [])]
    ins = res[2]
    bodies = {b["name"]: b for b in ins["bodies"]}
    problems = [f["name"] for f in ins["timeline"] if f.get("error")] + [f"dof {s['name']}" for s in ins["sketches"] if s.get("dof")] \
        + [f"open {b['name']}" for b in ins["bodies"] if b.get("closed") is False]
    snap = {n: (round(bodies[n]["volume_mm3"], 3), [round(v, 3) for v in bodies[n]["bbox"]["min"]], [round(v, 3) for v in bodies[n]["bbox"]["max"]])
            for n in ("Base", "Clamp", "Nest", "Probe Plate")}
    centre = lambda b: [(b["bbox"]["min"][i] + b["bbox"]["max"][i]) / 2 for i in (0, 1)]
    probes, pad_ok = [], True
    for k, pn, padn, hn in PROBES:
        ex = float(case.get(f"pad_{k}_x", {"a": "-13", "b": "13", "c": "-13", "d": "13"}[k]).split()[0])
        ey = float(case.get(f"pad_{k}_y", {"a": "8", "b": "8", "c": "-8", "d": "-8"}[k]).split()[0])
        pc, cc, hc = centre(bodies[pn]), centre(bodies[padn]), holes[hn]["center"]
        d_pad = math.hypot(pc[0] - cc[0], pc[1] - cc[1]); d_hole = math.hypot(pc[0] - hc[0], pc[1] - hc[1]); d_exp = math.hypot(cc[0] - ex, cc[1] - ey)
        tip_ok = abs(bodies[pn]["bbox"]["min"][2] - bodies[padn]["bbox"]["max"][2]) < 1e-3
        probes.append({"probe": pn, "probe_xy": [round(v, 3) for v in pc], "pad_xy": [round(v, 3) for v in cc], "hole_xy": [round(v, 3) for v in hc[:2]],
                       "to_pad_mm": round(d_pad, 4), "to_hole_mm": round(d_hole, 4), "pad_vs_parameter_mm": round(d_exp, 4), "tip_on_pad": tip_ok})
        pad_ok &= d_pad < 1e-3 and d_hole < 1e-3 and d_exp < 1e-3 and tip_ok
    z_pad = bodies["Ref Pad A"]["bbox"]["max"][2]
    tip_out = val(case, "b_below") + (val(case, "probe_free_len") - val(case, "barrel_len"))
    comp = round(z_pad - (bodies["Probe Plate"]["bbox"]["min"][2] - tip_out), 4)
    lo, hi = val(case, "c_lo") + val(case, "pcb_tol"), val(case, "stroke") - 0.5 - val(case, "pcb_tol")
    pos_err = val(case, "nest_clear") + val(case, "board_clear") + val(case, "peg_clear") + val(case, "probe_clear") / 2
    margin = round(val(case, "pad_d") / 2 - val(case, "head_d") / 2 - pos_err, 4)
    # web between each probe hole and the other holes, and the plate's edge
    allh = [(n, h["center"], h["diameter"] / 2) for n, h in holes.items()]
    pb = bodies["Probe Plate"]["bbox"]
    web = min([math.hypot(h[1][0] - o[1][0], h[1][1] - o[1][1]) - h[2] - o[2] for h in allh if h[0].startswith("Probe") for o in allh if o[0] != h[0]]
              + [min(pb["max"][0] - h[1][0], h[1][0] - pb["min"][0], pb["max"][1] - h[1][1], h[1][1] - pb["min"][1]) - h[2] for h in allh if h[0].startswith("Probe")])
    row = {"case": label, "set": case, "snap": snap, "probes": probes, "compression_mm": comp, "compression_ok_band": [round(lo, 3), round(hi, 3)],
           "pos_err_mm": round(pos_err, 3), "pad_margin_mm": margin, "min_web_mm": round(web, 3), "interference": inter, "problems": problems}
    out.append(row)
    if before is None: before = row
    same = {n: snap[n] for n in ("Base", "Clamp")}
    same_ok = all(snap[n] == before["snap"][n] for n in ("Base", "Clamp"))
    if fixed:
        same_ok &= all(snap[n][1:] == before["snap"][n][1:] for n in ("Nest", "Probe Plate")) and snap["Probe Plate"][0] == before["snap"]["Probe Plate"][0]
    else:  # fits or compression change a pocket, hole size or the stop pads: only the footprint of the base, clamp, nest and plate stays
        same_ok = all(snap[n][1][:2] == before["snap"][n][1][:2] and snap[n][2][:2] == before["snap"][n][2][:2] for n in ("Base", "Clamp", "Nest", "Probe Plate"))
    ok = (not inter and not problems and pad_ok and same_ok and abs(comp - val(case, "c_nom")) < 1e-3 and lo <= comp <= hi and margin >= 0 and web >= 1.0)
    row["same_as_before"] = same_ok
    print(f"{'PASS' if ok else 'FAIL'}  {label}: compression {comp} mm (band {lo:.2f} to {hi:.2f}), pad margin {margin} mm, min web {web:.2f} mm, "
          f"probes on pads {pad_ok}, fixed parts unchanged {same_ok}, interference {inter or 'none'}", flush=True)
    if not ok: failed.append(label)
(HERE / "parameter-test-results.json").write_text(json.dumps(out, indent=1))
sys.exit(1 if failed else 0)

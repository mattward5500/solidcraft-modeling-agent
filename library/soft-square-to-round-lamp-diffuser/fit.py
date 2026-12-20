"""Opening test for soft-square-to-round-lamp-diffuser: changes open_w and corner_s, each alone and together, and
measures what moves and what stays fixed: the collar region and the rim slab (compared with hand.py), the bodies'
boxes, every seam's continuity, interference with the plate, screws, reference bodies and three driver paths, the
overhang when printed flange-down, and the thinnest wall. Needs solidcraft on PATH.
  python3 fit.py [build.json [results.json]]"""
import json, math, subprocess, sys, tempfile, os
here = os.path.dirname(os.path.abspath(__file__))
B = json.load(open(sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "build.json")))["commands"]
sys.path.insert(0, here)
CASES = [("defaults", {}), ("open_w 100", {"open_w": "100 mm"}), ("open_w 160", {"open_w": "160 mm"}),
         ("corner_s 10", {"corner_s": "10 mm"}), ("corner_s 40", {"corner_s": "40 mm"}),
         ("100 / 10", {"open_w": "100 mm", "corner_s": "10 mm"}), ("100 / 40", {"open_w": "100 mm", "corner_s": "40 mm"}),
         ("160 / 10", {"open_w": "160 mm", "corner_s": "10 mm"}), ("160 / 40", {"open_w": "160 mm", "corner_s": "40 mm"}),
         ("after: 150 / 35", {"open_w": "150 mm", "corner_s": "35 mm"})]
ANG = (90, 210, 330); BR = 36.0
def cmd(c, **p): return {"command": c, "params": p}
def probes():
    k = []
    for nm, body, dx in (("Collar Probe", "Diffuser", 0), ("Collar Probe T", "Diffuser Tangent", 220)):
        k.append(cmd("solid.cylinder", base=[dx, 0, -11.5], axis="Z", diameter="100 mm", height="12.5 mm", name=nm, body_name=nm))
        k.append(cmd("solid.combine", target=nm, tools=[body], operation="intersect", keep_tools=True, name=nm + " Cut"))
        rn = nm.replace("Collar", "Rim")
        k.append(cmd("solid.cylinder", base=[dx, 0, "-collar_h - trans_h - 5.75 mm"], axis="Z", diameter="220 mm", height="5.5 mm", name=rn, body_name=rn))
        k.append(cmd("solid.combine", target=rn, tools=[body], operation="intersect", keep_tools=True, name=rn + " Cut"))
    for j, a in enumerate(ANG):
        k.append(cmd("solid.cylinder", base=[round(BR * math.cos(math.radians(a)), 4), round(BR * math.sin(math.radians(a)), 4), -6.0],
                     axis=[0, 0, -1], diameter="6 mm", height="160 mm", name=f"Tool Path {j+1}", body_name=f"Tool Path {j+1}"))
    return k
def run(cmds):
    with tempfile.TemporaryDirectory() as t:
        p = os.path.join(t, "s.json"); json.dump({"commands": cmds}, open(p, "w"))
        d = subprocess.run(["solidcraft", "run", p, "--results"], capture_output=True, text=True)
    if d.returncode: raise RuntimeError(d.stderr[-2000:])
    return json.loads(d.stdout)
def seams(ct, body, z_c, z_o):
    out = {}
    for b in ct["bodies"]:
        if b["body"] != body: continue
        for e in b["edges"]:
            if not e.get("gap_mm"): continue
            z = e["gap_mm"]["at"][2]
            g = "collar" if abs(z - z_c) < 0.01 else "opening" if abs(z - z_o) < 0.01 else "rim end" if abs(z - (z_o - 6)) < 0.01 else \
                "top" if abs(z) < 0.01 else "flange" if z > z_c else "loft seam" if z > z_o else "rim seam"
            o = out.setdefault(g, {"n": 0, "orders": set(), "max_angle": 0, "max_k_jump": 0})
            o["n"] += 1; o["orders"].add(e.get("order") or "none")
            o["max_angle"] = max(o["max_angle"], e["normal_angle_deg"]["value"] if e.get("normal_angle_deg") else 0)
            o["max_k_jump"] = max(o["max_k_jump"], e["curvature_jump_per_mm"]["value"] if e.get("curvature_jump_per_mm") else 0)
    for g in out: out[g]["orders"] = sorted(out[g]["orders"])
    return out
res = []
for name, ch in CASES:
    steps = [cmd("parameters.change", name=k, expression=v) for k, v in ch.items()]
    r = run(B + steps + probes() + [cmd("document.inspect", measure=True), cmd("inspect.interference"),
        cmd("inspect.continuity", body="Diffuser", curvature_tolerance_per_mm=0.0005), cmd("inspect.continuity", body="Diffuser Tangent", curvature_tolerance_per_mm=0.0005),
        cmd("inspect.overhang.report", body="Diffuser", direction=[0, 0, -1], angle=5),
        cmd("inspect.overhang.report", body="Diffuser Tangent", direction=[0, 0, -1], angle=5),
        cmd("inspect.thickness", min="1.2 mm")])
    ins, itf, c1, c2, o1, o2, th = r[-7:]
    P = {p["name"]: p["value"] for p in ins["params"]}
    z_c, z_o = -P["collar_h"], -P["collar_h"] - P["trans_h"]
    bod = {b["name"]: b for b in ins["bodies"]}
    errs = [t["name"] for t in ins["timeline"] if t["error"]]
    row = {"case": name, "errors": errs,
        "collar_vol": {k: round(bod[k]["volume_mm3"], 3) for k in ("Collar Probe", "Collar Probe T")},
        "rim_vol": {k: round(bod[k]["volume_mm3"], 3) for k in ("Rim Probe", "Rim Probe T")},
        "plate": round(bod["Mounting Plate"]["volume_mm3"], 3),
        "bbox": {k: [[round(v, 3) for v in bod[k]["bbox"]["min"]], [round(v, 3) for v in bod[k]["bbox"]["max"]]] for k in ("Diffuser", "Diffuser Tangent")},
        "vol": {k: round(bod[k]["volume_mm3"], 3) for k in ("Diffuser", "Diffuser Tangent")},
        "interferences": [(x["a"], x["b"], round(x["volume_mm3"], 3)) for x in itf["interferences"]
                          if not ({x["a"], x["b"]} & {"Collar Probe", "Collar Probe T"})],
        "seams_g2": seams(c1, "Diffuser", z_c, z_o), "seams_g1": seams(c2, "Diffuser Tangent", z_c, z_o),
        "overhang": {"Diffuser": [o1["steepest_angle_deg"], len(o1.get("unchecked", []))], "Diffuser Tangent": [o2["steepest_angle_deg"], len(o2.get("unchecked", []))]},
        "thickness": {b.get("name", b.get("body")): round(b.get("thinnest", {}).get("thickness"), 3) for b in th.get("bodies", []) if b.get("name", b.get("body")) in ("Diffuser", "Diffuser Tangent")}}
    res.append(row); print(json.dumps(row, default=list)); sys.stdout.flush()
if len(sys.argv) > 2: json.dump(res, open(sys.argv[2], "w"), indent=1, default=list)

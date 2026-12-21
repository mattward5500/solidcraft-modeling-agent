"""Change test for twist-coupon (results in qa/results.json): rebuild at each cap_twist, cut thin slabs between the
two loft stations and measure each slab's area, centre, orientation (from its outline's second moments, seen from
+Z), and width and depth along that orientation; then the side seams' continuity and curvature combs on the four
broad faces. Needs solidcraft on PATH.  python3 qa.py [build.json] [out.json]"""
import json, math, os, subprocess, sys, tempfile
here = os.path.dirname(os.path.abspath(__file__))
B = json.load(open(sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "build.json")))["commands"]
CASES = ["0 deg", "10 deg", "20 deg", "30 deg"]
L = 68.0; T = 0.1
ZS = [T / 2] + [round(2 + 4 * i, 2) for i in range(17)] + [L - T / 2]   # base, 2..66 mm, end
def cmd(c, **p): return {"command": c, "params": p}
def run(cmds, params=()):
    with tempfile.TemporaryDirectory() as t:
        p = os.path.join(t, "s.json"); json.dump({"commands": cmds}, open(p, "w"))
        a = ["solidcraft", "run", p, "--results", "--quiet"]
        for x in params: a += ["--param", x]
        d = subprocess.run(a, capture_output=True, text=True)
    if d.returncode: raise RuntimeError(d.stderr[-1500:])
    return [x.get("result", x) if isinstance(x, dict) else x for x in json.loads(d.stdout)]
def outline(res):
    """pixel centres of a top-view silhouette mask, in mm (x right, y up)"""
    mask, box, mm = res["mask"], res["box_mm"], res["mm_per_px"]
    pts = []
    for i, row in enumerate(mask):
        y = box[1][1] - (i + 0.5) * mm
        for a, b in row:
            for j in range(a, b): pts.append((box[0][0] + (j + 0.5) * mm, y))
    return pts, mm
def orient(pts):
    n = len(pts); cx = sum(p[0] for p in pts) / n; cy = sum(p[1] for p in pts) / n
    sxx = sum((p[0] - cx) ** 2 for p in pts) / n; syy = sum((p[1] - cy) ** 2 for p in pts) / n; sxy = sum((p[0] - cx) * (p[1] - cy) for p in pts) / n
    ang = 0.5 * math.atan2(2 * sxy, sxx - syy)
    u = (math.cos(ang), math.sin(ang)); v = (-u[1], u[0])
    pu = [(p[0] - cx) * u[0] + (p[1] - cy) * u[1] for p in pts]; pv = [(p[0] - cx) * v[0] + (p[1] - cy) * v[1] for p in pts]
    return math.degrees(ang), max(pu) - min(pu), max(pv) - min(pv)
res = []
for tw in CASES:
    k = []
    for i, z in enumerate(ZS):
        n = f"Slice {i}"
        k += [cmd("solid.box", corner=[-200, -200, z - T / 2], length=400, width=400, height=T, body_name=n, operation="new"),
              cmd("solid.combine", target=n, tools=["Coupon"], operation="intersect", keep_tools=True)]
    k.append(cmd("inspect.measure"))
    k += [cmd("inspect.silhouette", view="top", bodies=[f"Slice {i}"], rows=500) for i in range(len(ZS))]
    k += [cmd("inspect.continuity", body="Coupon", curvature_tolerance_per_mm=0.0005),
          cmd("inspect.curvature_comb", faces=[[0, -7.5, 34], [0, 7.5, 34], [21, 0, 34], [-21, 0, 34]], count=5, density=60)]
    r = run(B + k, [f"cap_twist={tw}"])
    meas = r[-(len(ZS) + 3)]; sil = r[-(len(ZS) + 2):-2]; cont, comb = r[-2], r[-1]
    bod = {b["name"]: b for b in meas["bodies"]}
    rows = []
    for i, z in enumerate(ZS):
        b = bod[f"Slice {i}"]; pts, mm = outline(sil[i])
        a, w, d = orient(pts)
        rows.append({"z": z, "area_mm2": round(b["volume_mm3"] / T, 3), "centre": [round(c, 4) for c in b["center_of_mass"][:2]],
                     "angle_deg": round(a, 3), "width": round(w + mm, 2), "depth": round(d + mm, 2)})
    ang = [x["angle_deg"] for x in rows]; area = [x["area_mm2"] for x in rows[1:-1]]
    steps = [ang[i + 1] - ang[i] for i in range(len(ang) - 1)]
    seams = []
    for bb in cont["bodies"]:
        for e in bb["edges"]:
            z0 = e["gap_mm"]["at"][2]
            kind = "base edge" if abs(z0) < 1e-6 else "end edge" if abs(z0 - L) < 1e-6 else "side seam"
            if kind == "side seam":
                seams.append({"edge": e["edge"], "order": e.get("order"), "angle_deg": round(e["normal_angle_deg"]["value"], 4),
                              "k_jump": round(e["curvature_jump_per_mm"]["value"], 5)})
    flips = 0; kmax = 0
    sc = comb.get("scale") or 1
    for c in comb["combs"]:
        kmax = max(kmax, c.get("max_curvature", 0))
        sg = []
        for foot, tip in c["teeth"]:
            out = (foot[0], foot[1], 0)
            dd = sum((tip[j] - foot[j]) * out[j] for j in range(3))
            if abs(math.dist(foot, tip)) / sc > 1e-4: sg.append(dd)
        flips += sum(1 for j in range(len(sg) - 1) if (sg[j] > 0) != (sg[j + 1] > 0))
    row = {"cap_twist": tw, "volume": round(bod["Coupon"]["volume_mm3"], 3), "bbox": bod["Coupon"]["bbox"], "slices": rows,
           "twist_steps_deg": {"min": round(min(steps), 3), "max": round(max(steps), 3)},
           "area_steps": {"max": round(max(area[i + 1] - area[i] for i in range(len(area) - 1)), 3)},
           "max_centre_offset_mm": round(max(math.hypot(*x["centre"]) for x in rows), 4),
           "side_seams": {"n": len(seams), "orders": sorted({s["order"] or "none" for s in seams}), "max_angle_deg": max((s["angle_deg"] for s in seams), default=0),
                          "max_k_jump": max((s["k_jump"] for s in seams), default=0)},
           "comb": {"combs": len(comb["combs"]), "sign_flips": flips, "max_curvature_per_mm": round(kmax, 5)}}
    res.append(row)
    print(json.dumps({k2: v for k2, v in row.items() if k2 != "slices"}))
    print("   z/angle/area/w/d:", [(x["z"], x["angle_deg"], x["area_mm2"], x["width"], x["depth"]) for x in rows])
    sys.stdout.flush()
if len(sys.argv) > 2: json.dump(res, open(sys.argv[2], "w"), indent=1)

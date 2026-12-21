"""Change test for s-curve-handle (results in qa/results.json): rebuilds build.json at each case (sweep_offset 15 -> 22, both ends of every range) and
measures what must hold: the end points and end faces (slabs at both ends), the grip section (slabs between the ends),
the crest and trough from the top silhouette and from the path, the path's curvature comb (smallest bend radius and
sign changes), the surface's smallest radius (the inside of the tightest bend, path radius - grip_d / 2: 0 would be a fold), the
seams' continuity, and the volume against hand.py. Needs solidcraft on PATH.  python3 qa.py [out.json]"""
import json, math, os, subprocess, sys, tempfile
here = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, here)
import hand
B = json.load(open(os.path.join(here, "build.json")))["commands"]
D = {"span": 125.0, "sweep_offset": 15.0, "grip_d": 12.0}
CASES = [("defaults", {}), ("sweep_offset 22 (change test)", {"sweep_offset": 22}), ("sweep_offset 10", {"sweep_offset": 10}),
         ("sweep_offset 25", {"sweep_offset": 25}), ("span 110", {"span": 110}), ("span 150", {"span": 150}),
         ("grip_d 10", {"grip_d": 10}), ("grip_d 14", {"grip_d": 14})]
def cmd(c, **p): return {"command": c, "params": p}
def run(cmds, params):
    with tempfile.TemporaryDirectory() as t:
        p = os.path.join(t, "s.json"); json.dump({"commands": cmds}, open(p, "w"))
        a = ["solidcraft", "run", p, "--results", "--quiet"]
        for k, v in params.items(): a += ["--param", f"{k}={v} mm"]
        d = subprocess.run(a, capture_output=True, text=True)
    if d.returncode: raise RuntimeError(d.stderr[-2000:])
    r = json.loads(d.stdout); return r["results"] if isinstance(r, dict) else r
def envelope(res, upper=True):
    mask, box, mm = res["mask"], res["box_mm"], res["mm_per_px"]
    width = max((r[-1][1] for r in mask if r), default=0); out = []
    for col in range(width):
        hit = [i for i, r in enumerate(mask) if any(a <= col < b for a, b in r)]
        if hit:
            row = min(hit) if upper else max(hit)
            out.append((box[0][0] + (col + 0.5) * mm, box[1][1] - (row + 0.5) * mm))
    return out
def extrema(env, prom=0.15):
    """local maxima of an envelope with a prominence of at least prom mm, each at the centre of its plateau"""
    v = [y for _, y in env]; found = []; i = 1
    while i < len(v) - 1:
        j = i
        while j + 1 < len(v) and v[j+1] == v[i]: j += 1
        if v[i] > v[i-1] and j + 1 < len(v) and v[i] > v[j+1]:
            l = next((k for k in range(i-1, -1, -1) if v[k] > v[i]), None); r = next((k for k in range(j+1, len(v)) if v[k] > v[i]), None)
            lo = max(min(v[(l or 0):i]), min(v[j+1:(r if r is not None else len(v))]))
            if v[i] - lo >= prom: found.append([round((env[i][0] + env[j][0]) / 2, 2), round(v[i], 2)])
        i = j + 1
    return found
def signed(comb):
    """sign changes of the curvature along the comb: the side of the direction of travel each tooth points to (a tooth at a
    repeated foot, as at a knot, takes its travel from the feet on either side)"""
    t = comb["teeth"]; s = []
    for i in range(1, len(t) - 1):
        f0, f1, (f, p) = t[i-1][0], t[i+1][0], t[i]
        tx, ty = f1[0] - f0[0], f1[1] - f0[1]; nx, ny = p[0] - f[0], p[1] - f[1]
        if math.hypot(tx, ty) > 1e-9 and math.hypot(nx, ny) > 1e-6: s.append(1 if tx * ny - ty * nx > 0 else -1)
    return sum(1 for a, b in zip(s, s[1:]) if a != b)
res = []
for name, ch in CASES:
    P = dict(D, **ch); L, s, d = P["span"], P["sweep_offset"], P["grip_d"]
    h = hand.values(L, s, d)
    xs = [0.05, 0.15 * L, 0.3 * L, 0.5 * L, 0.7 * L, 0.85 * L, L - 0.05]
    k = []
    for j, x in enumerate(xs):
        k += [cmd("solid.box", corner=[round(x - 0.05, 4), -500, -500], length=0.1, width=1000, height=1000, body_name=f"Slab {j}", name=f"Slab {j}"),
              cmd("solid.combine", target=f"Slab {j}", tools=["Handle"], operation="intersect", keep_tools=True, name=f"Slab {j} Cut")]
    r = run(B + [cmd("document.inspect", measure=True),
                 cmd("inspect.curvature_comb", sketch="Handle Path", curves=["s1"], density=600),
                 cmd("inspect.minimum_radius"), cmd("inspect.continuity", body="Handle"),
                 cmd("inspect.silhouette", view="top", rows=800)] + k + [cmd("document.inspect", measure=True)], ch)
    ins, comb, mr, ct, sil, ins2 = r[len(B)], r[len(B)+1], r[len(B)+2], r[len(B)+3], r[len(B)+4], r[-1]
    body = next(b for b in ins["bodies"] if b["name"] == "Handle")
    sl = {b["name"]: b for b in ins2["bodies"] if b["name"].startswith("Slab")}
    secs = []
    for j, x in enumerate(xs):
        b = sl[f"Slab {j}"]["bbox"]; secs.append({"x": round(x, 2), "z": [round(b["min"][2], 3), round(b["max"][2], 3)],
                                                  "y_mid": round((b["min"][1] + b["max"][1]) / 2, 3), "y_width": round(b["max"][1] - b["min"][1], 3)})
    up, lo = envelope(sil, True), envelope(sil, False)
    lo_neg = [(x, -y) for x, y in lo]
    c = comb["combs"][0]
    edges = [(e["edge"], e["verdict"], e.get("order")) for b in ct["bodies"] for e in b["edges"]]
    row = {"case": name, "errors": [t["name"] for t in ins["timeline"] if t.get("error")],
           "volume": round(body["volume_mm3"], 3), "volume_hand": h["volume"],
           "bbox": [[round(v, 3) for v in body["bbox"]["min"]], [round(v, 3) for v in body["bbox"]["max"]]],
           "crest_hand": h["crest"], "top_peaks": extrema(up), "bottom_troughs": [[x, -y] for x, y in extrema(lo_neg)],
           "comb_min_radius": round(c["min_radius"], 3), "hand_min_radius": h["min_bend_radius"],
           "comb_sign_changes": signed(c), "hand_sign_changes": h["curvature_sign_changes"],
           "surface_min_radius": round(mr["min_radius"], 3), "half_grip": d / 2,
           "end_slabs": [secs[0], secs[-1]], "sections": secs[1:-1], "edges": edges}
    res.append(row); print(json.dumps(row)); sys.stdout.flush()
json.dump(res, open(sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "qa", "results.json"), "w"), indent=1)

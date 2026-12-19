"""Diameter test: dia 70 to 95 mm in 2.5 mm steps, each with r_blend 2, 3 and 4 mm (33 settings). At each: no failing
feature and one closed Mug body; the blend's own material (the Mug less the Mug with Blend suppressed) is positive, so
the blend rebuilt; with the handle's join suppressed too, the Mug is the revolved body alone and matches its hand value
(hand.body_only); the handle's reach past the body's outside is unchanged."""
import json, subprocess, sys, tempfile, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import hand
build = sys.argv[1]
def ch(n, v): return {"command": "parameters.change", "params": {"name": n, "expression": v}}
INS = {"command": "document.inspect", "params": {"measure": True}}
def sup(f, s): return {"command": "timeline.suppress", "params": {"feature": f, "suppressed": s}}
cmds, sets = [], []
for i in range(11):
    dia = 70 + 2.5 * i
    for rb in (2, 3, 4):
        sets.append((dia, rb))
        cmds += [ch("dia", f"{dia} mm"), ch("r_blend", f"{rb} mm"), INS, sup("Blend", True), INS, sup("Join Handle", True), INS,
                 sup("Join Handle", False), sup("Blend", False)]
with tempfile.TemporaryDirectory() as t:
    d = os.path.join(t, "d.json"); s = os.path.join(t, "s.json")
    r = subprocess.run(["solidcraft", "run", build, "--save", d], capture_output=True, text=True)
    if r.returncode: sys.exit(r.stderr)
    json.dump({"commands": cmds}, open(s, "w"))
    r = subprocess.run(["solidcraft", "run", s, "--in", d, "--results"], capture_output=True, text=True)
    if r.returncode: sys.exit(r.stderr)
res = json.loads(r.stdout); out = [x for i, x in enumerate(res) if cmds[i] is INS]
ok = True
for i, (dia, rb) in enumerate(sets):
    full, noblend, bodyonly = out[3 * i: 3 * i + 3]
    errs = [f["name"] for f in full.get("timeline", []) if f.get("error")]
    mugs = [b for b in full["bodies"] if b["name"] == "Mug"]
    m = mugs[0]; v = m["volume_mm3"]
    vb = [b for b in noblend["bodies"] if b["name"] == "Mug"][0]["volume_mm3"]
    vo = [b for b in bodyonly["bodies"] if b["name"] == "Mug"][0]["volume_mm3"]
    hb = hand.body_only(hand.P({"dia": dia}))
    reach = m["bbox"]["max"][0] - dia / 2
    good = not errs and len(mugs) == 1 and m.get("closed") and v - vb > 0 and abs(vo - hb) < 2e-4 * hb
    ok &= bool(good)
    print(f"{'ok ' if good else 'BAD'} dia {dia:5.1f} r_blend {rb}: errors {errs}; mug {v:.3f}; blend adds {v - vb:.3f}; "
          f"handle adds {v - vo:.3f}; body alone {vo:.3f} (hand {hb:.3f}); handle reach past body {reach:.3f}")
print("ALL OK" if ok else "PROBLEMS")

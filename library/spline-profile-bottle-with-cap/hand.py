"""Hand-worked volumes and boxes for spline-profile-bottle-with-cap.
  Cap: Pappus on its half-section, plus the tooth's part inside the cap bore swept 0.6 turn (screw motion keeps Pappus exact).
  Contents: cap_ml x 1000 mm^3, the capacity parameter's own definition (k_body and v_top come from the reviewed build).
  Bottle: the outer body as the volume of revolution of a natural cubic spline through its three points (integrated
  here), the neck cylinder and the thread by Pappus, less the Contents, plus the outer shoulder loft, whose volume
  L_OUT is the one value taken from a reviewed build (at the defaults); every other case then checks the rest."""
from math import pi, tan, cos, radians
D = dict(cap_ml=500, c_f=0.3)
UNITS = {"cap_ml": "", "c_f": "mm"}
F = dict(fin_T=27.38, fin_E=24.99, fin_I=21.69, fin_S=1.17, fin_H=11.33, pitch=4.233, cap_T=27.81, cap_E=25.65, cap_od=30.61,
         cap_h=11.3, cap_ih=9.91, flank=30, crest_w=0.6, root_ovl=0.2, R_body=35, R_waist=31, R_base=34, sh_h=28, wall=1.6,
         base_t=2, k_body=2967.253602, v_top=53262.6054)
L_OUT = 55604.199   # outer shoulder loft volume (mm^3), from the reviewed build at the defaults: build Bottle less the worked part
def P(case):
    p = dict(D); p.update(F); p.update(case)
    p["r_crest"] = p["fin_T"] / 2; p["r_root"] = p["fin_E"] / 2; p["r_bore"] = p["fin_I"] / 2; p["t_d"] = p["r_crest"] - p["r_root"]
    tf = tan(radians(p["flank"]))
    p["root_w"] = p["crest_w"] + 2 * (p["t_d"] + p["root_ovl"]) * tf
    p["cap_tip"] = p["cap_E"] / 2; p["cap_rt"] = p["cap_T"] / 2
    p["cap_tip_hw"] = p["pitch"] / 2 - p["crest_w"] / 2 - (p["r_crest"] - p["cap_tip"]) * tf - p["c_f"] / cos(radians(p["flank"]))
    p["z_b1"] = -p["fin_H"] - p["sh_h"]; p["in_h"] = (p["cap_ml"] * 1000 - p["v_top"]) / p["k_body"]; p["body_h"] = p["in_h"] + p["base_t"]
    return p
def nat_spline_vol_per_unit(ys):
    """Volume of revolution per unit height of a natural cubic spline through three radii at heights 0, 1/2, 1 (Simpson, 2e5 slices)."""
    h = 0.5; M1 = 6 * ((ys[2] - ys[1]) / h - (ys[1] - ys[0]) / h) / (2 * (2 * h))
    def S(x):
        if x <= 0.5: a, b, ya, yb, Ma, Mb = 0, 0.5, ys[0], ys[1], 0, M1
        else: a, b, ya, yb, Ma, Mb = 0.5, 1, ys[1], ys[2], M1, 0
        t1, t2 = b - x, x - a
        return Ma * t1**3 / (6*h) + Mb * t2**3 / (6*h) + (ya - Ma*h*h/6) * t1 / h + (yb - Mb*h*h/6) * t2 / h
    n = 200000; s = 0
    for i in range(n + 1):
        w = 1 if i in (0, n) else (4 if i % 2 else 2); s += w * pi * S(i / n) ** 2
    return s / (3 * n)
def tooth_sweep(r0, r1, w0, w1, turns):
    """2 pi * integral of r * width(r) dr, width linear from w0 at r0 to w1 at r1, times turns (Pappus under screw motion)."""
    m = (w1 - w0) / (r1 - r0)
    def I(r): return w0 * r * r / 2 + m * (r ** 3 / 3 - r0 * r * r / 2)
    return 2 * pi * (I(r1) - I(r0)) * turns
A_OUT = None
def bodies(case):
    global A_OUT
    p = P(case); R = {}; tf = tan(radians(p["flank"]))
    ro = p["cap_od"] / 2; top = p["cap_h"] - p["cap_ih"]
    cap_tooth = tooth_sweep(p["cap_tip"], p["cap_rt"], 2 * p["cap_tip_hw"], 2 * (p["cap_tip_hw"] + (p["cap_rt"] - p["cap_tip"]) * tf), 0.6)
    R["Cap"] = (pi * ro * ro * top + pi * (ro * ro - p["cap_rt"] ** 2) * p["cap_ih"] + cap_tooth, [-ro, -ro, -p["cap_ih"]], [ro, ro, top])
    cont = p["cap_ml"] * 1000
    ri = p["R_body"] - p["wall"]
    R["Contents"] = (cont, [-ri, -ri, p["z_b1"] - p["in_h"]], [ri, ri, 0])
    if A_OUT is None: A_OUT = nat_spline_vol_per_unit([p["R_body"], p["R_waist"], p["R_base"]])
    thread = tooth_sweep(p["r_root"], p["r_crest"], p["crest_w"] + 2 * p["t_d"] * tf, p["crest_w"], 1)
    known = A_OUT * p["body_h"] + pi * p["r_root"] ** 2 * p["fin_H"] + thread - cont
    if L_OUT is not None:
        R["Bottle"] = (known + L_OUT, [-p["R_body"], -p["R_body"], p["z_b1"] - p["body_h"]], [p["R_body"], p["R_body"], 0])
    return R
CASES = [{}, {"cap_ml": 250}, {"cap_ml": 750}, {"c_f": 0.2}, {"c_f": 0.4}, {"cap_ml": 250, "c_f": 0.4}]

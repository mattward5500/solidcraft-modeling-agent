"""Hand-worked volumes and boxes for cam-follower-mechanism, from the parameters alone (no build values)."""
from math import pi, sqrt, acos, cos, sin, radians
D = dict(lift=8, ang=0, cam_t=6)
def P(case):
    p = dict(D); p.update(case)
    p.update(Rb=12, rn=5, lift_max=10, r_sh=4, f_sh=3.5, c_d=0.15, r_hub=5.5, xa=19, xi=25, ct=10, wy=34, bt=5, by=50,
             bore_d=22.1, brg_od=22, brg_w=7, sh_d=15, foot_t=2.5, fy=17, fr=3, r_st=1.75, f_st=1.25, c_g=0.1, spr_od=5.33,
             spr_id=4.01, L_inst=23.4, bb=8, bw=12, st_top=4, ins_d=4, ins_depth=6, clear_d=3.4, cb_d=6, cb_depth=3.2,
             col_r=9, col_t=3, gap_e=0.5, cr_t=6, cr_r=8, cr_l=18, hd_r=4, hd_l=20)
    p["Hs"] = p["bt"] + p["Rb"] + p["lift_max"] + 3
    p["Ra"] = p["Rb"] + p["lift"] / 2; p["ecc"] = p["lift"] / 2; p["d_n"] = p["Rb"] + p["lift"] - p["rn"]
    a = radians(p["ang"])
    p["hA"] = p["Ra"] - p["ecc"] * cos(a); p["hB"] = max(p["Rb"], p["rn"] + p["d_n"] * cos(a))
    p["zb"] = p["Hs"] + p["Rb"] + p["foot_t"] + p["L_inst"]; p["xo"] = p["xi"] + p["ct"]
    p["st_l"] = p["L_inst"] + p["bb"] + p["st_top"]; p["ta"] = acos((p["Rb"] - p["rn"]) / p["d_n"])
    return p
def seg(r, f): return r * r * acos(f / r) - f * sqrt(r * r - f * f)      # circle cut off beyond a chord at f
def dA(r, f): return pi * r * r - seg(r, f)                              # D profile area
def hull(r1, r2, d):                                                     # convex hull of two circles, r1 >= r2
    b = acos((r1 - r2) / d); t = sqrt(d * d - (r1 - r2) ** 2)
    return r1 * r1 * (pi - b) + r2 * r2 * b + (r1 + r2) * t
def rot(y, z, a, Hs):  # point (y, z - Hs) turned by a about +X
    return (y * cos(a) - (z - Hs) * sin(a), y * sin(a) + (z - Hs) * cos(a) + Hs)
def circbox(y, z, r): return (y - r, z - r, y + r, z + r)
def ubox(*bs): return (min(b[0] for b in bs), min(b[1] for b in bs), max(b[2] for b in bs), max(b[3] for b in bs))
def bodies(case):
    p = P(case); a = radians(p["ang"]); Hs = p["Hs"]; R = {}
    R["Frame"] = (p["xo"] * 2 * p["by"] * p["bt"] + 2 * p["ct"] * p["wy"] * (p["zb"] - p["bt"])
                  - 2 * (pi * (p["bore_d"] / 2) ** 2 * p["brg_w"] + pi * (p["sh_d"] / 2) ** 2 * (p["ct"] - p["brg_w"]))
                  - 2 * pi * (p["ins_d"] / 2) ** 2 * p["ins_depth"],
                  [-p["xo"], -p["by"] / 2, 0], [p["xo"], p["by"] / 2, p["zb"]])
    dg = dA(p["r_st"] + p["c_g"], p["f_st"] + p["c_g"])
    R["Bridge"] = (2 * p["xo"] * p["bw"] * p["bb"] - 2 * dg * p["bb"]
                   - 2 * (pi * (p["cb_d"] / 2) ** 2 * p["cb_depth"] + pi * (p["clear_d"] / 2) ** 2 * (p["bb"] - p["cb_depth"])),
                   [-p["xo"], -p["bw"] / 2, p["zb"]], [p["xo"], p["bw"] / 2, p["zb"] + p["bb"]])
    L = 2 * (p["xo"] + p["gap_e"]) + p["cr_t"]
    x0 = -(p["xo"] + p["gap_e"] + p["col_t"]); x1 = p["xo"] + p["gap_e"] + p["cr_t"]
    R["Shaft"] = (pi * p["col_r"] ** 2 * p["col_t"] + pi * p["r_sh"] ** 2 * L - seg(p["r_sh"], p["f_sh"]) * (2 * p["xi"] + p["cr_t"]),
                  [x0, -p["col_r"], Hs - p["col_r"]], [x1, p["col_r"], Hs + p["col_r"]])
    bore = dA(p["r_sh"] + p["c_d"], p["f_sh"] + p["c_d"])
    hubv = pi * p["r_hub"] ** 2 * (p["xa"] - p["cam_t"] / 2)
    lb = p["xa"] + p["cam_t"] / 2   # cam's bore length: outer face to the middle
    cy, cz = rot(0, Hs - p["ecc"], a, Hs); b = circbox(cy, cz, p["Ra"])
    R["Cam A"] = (pi * p["Ra"] ** 2 * p["cam_t"] + hubv - bore * lb, [-lb, b[0], b[1]], [0, b[2], b[3]])
    ny, nz = rot(0, Hs + p["d_n"], a, Hs); b = ubox(circbox(0, Hs, p["Rb"]), circbox(ny, nz, p["rn"]))
    R["Cam B"] = (hull(p["Rb"], p["rn"], p["d_n"]) * p["cam_t"] + hubv - bore * lb, [0, b[0], b[1]], [lb, b[2], b[3]])
    sl = p["xi"] - lb
    for Lt, x0 in (("A", -p["xi"]), ("B", lb)):
        R[f"Spacer {Lt}"] = (pi * (p["r_hub"] ** 2 - (p["r_sh"] + p["c_d"]) ** 2) * sl,
                             [x0, -p["r_hub"], Hs - p["r_hub"]], [x0 + sl, p["r_hub"], Hs + p["r_hub"]])
    hy, hz = rot(0, Hs - p["cr_l"], a, Hs); b = ubox(circbox(0, Hs, p["cr_r"]), circbox(hy, hz, p["cr_r"]))
    xc = p["xo"] + p["gap_e"]
    R["Crank"] = ((pi * p["cr_r"] ** 2 + 2 * p["cr_r"] * p["cr_l"] - bore) * p["cr_t"] + pi * p["hd_r"] ** 2 * p["hd_l"],
                  [xc, b[0], b[1]], [xc + p["cr_t"] + p["hd_l"], b[2], b[3]])
    w = p["cam_t"] + 4
    face = w * 2 * p["fy"] - (4 - pi) * p["fr"] ** 2
    for Lt, x, h in (("A", -p["xa"], p["hA"]), ("B", p["xa"], p["hB"])):
        z0 = Hs + h
        R[f"Follower {Lt}"] = (face * p["foot_t"] + dA(p["r_st"], p["f_st"]) * p["st_l"],
                               [x - w / 2, -p["fy"], z0], [x + w / 2, p["fy"], z0 + p["foot_t"] + p["st_l"]])
        ro = p["spr_od"] / 2
        R[f"Spring {Lt}"] = (pi * (ro ** 2 - (p["spr_id"] / 2) ** 2) * (p["zb"] - z0 - p["foot_t"]),
                             [x - ro, -ro, z0 + p["foot_t"]], [x + ro, ro, p["zb"]])
    for s, x in (("Left", -(p["xi"] + p["brg_w"])), ("Right", p["xi"])):
        R[f"Bearing {s}"] = (pi * ((p["brg_od"] / 2) ** 2 - p["r_sh"] ** 2) * p["brg_w"],
                             [x, -p["brg_od"] / 2, Hs - p["brg_od"] / 2], [x + p["brg_w"], p["brg_od"] / 2, Hs + p["brg_od"] / 2])
    return R
CASES = [{}, {"ang": 45}, {"ang": 90}, {"ang": 180}, {"lift": 4, "ang": 0}, {"lift": 10, "ang": 180}, {"lift": 10, "ang": 30}, {"cam_t": 8, "ang": 270}]
if __name__ == "__main__":
    for b, v in bodies({}).items(): print(f"{b:16s} {v[0]:12.3f} {[round(x,3) for x in v[1]]} {[round(x,3) for x in v[2]]}")

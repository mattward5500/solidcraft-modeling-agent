"""Hand-worked volumes and boxes for ratchet-cable-winch, from the parameters alone (no build values)."""
from math import pi, sqrt, acos, cos, sin, radians
D = dict(N=18, tooth_h=4, rel=0, wheel_ang=0)
UNITS = {"N": "", "rel": "", "tooth_h": "mm", "wheel_ang": "deg"}
FIX = dict(Rt=25, Rf=22, Rd=10, lift_room=3, r_sh=4, f_sh=3.5, c_d=0.15, r_hub=5.5, xi=20, ct=10, bt=5, y0=-28, y1=38,
           bore_d=22.1, brg_od=22, brg_w=7, sh_d=15, wt=1, fl_t=3, rt=6, c_p=0.3, Lp=20, pw=8, lev=25, piv_d=3.4, boss_r=4,
           ins_d=4, ins_depth=10, ys=12, pin_r=1.75, pin_l=5, L_e=23.4, ledge_t=6, ledge_w=10, rel_a=20, col_r=9, col_t=3,
           gap_e=0.5, cr_t=6, cr_r=8, cr_l=20, hd_r=4, hd_l=20)
def P(case):
    p = dict(D); p.update(FIX); p.update(case)
    p["Hs"] = p["bt"] + p["Rt"] + p["lift_room"]; p["Rr"] = p["Rt"] - p["tooth_h"]; p["s_t"] = 2 * pi / p["N"]
    p["zb_p"] = p["Hs"] + p["Rt"] * cos(p["s_t"]) + p["c_p"]; p["zp"] = p["zb_p"] + p["pw"] / 2
    p["z_ct"] = p["zp"] + p["pw"] / 2 + 8; p["x_w"] = p["xi"] - p["wt"] - p["rt"]; p["xo"] = p["xi"] + p["ct"]
    p["z_led"] = p["zb_p"] - p["L_e"]; p["pa"] = -radians(p["rel_a"]) * p["rel"]
    return p
def seg(r, f): return r * r * acos(f / r) - f * sqrt(r * r - f * f)
def dA(r, f): return pi * r * r - seg(r, f)
def shoelace(pts): return abs(sum(pts[i][0] * pts[(i + 1) % len(pts)][1] - pts[(i + 1) % len(pts)][0] * pts[i][1] for i in range(len(pts)))) / 2
def rot(y, z, a, oy, oz): return (oy + (y - oy) * cos(a) - (z - oz) * sin(a), oz + (y - oy) * sin(a) + (z - oz) * cos(a))
def circbox(y, z, r): return (y - r, z - r, y + r, z + r)
def ubox(*bs): return (min(b[0] for b in bs), min(b[1] for b in bs), max(b[2] for b in bs), max(b[3] for b in bs))
def ptbox(pts): return (min(q[0] for q in pts), min(q[1] for q in pts), max(q[0] for q in pts), max(q[1] for q in pts))
def ratchet_pts(p):
    """Tooth outline at wheel_ang: for tooth k, root and tip on its locking face at 90 deg + k*s_t."""
    pts = []; a0 = radians(90 + p["wheel_ang"])
    for k in range(p["N"]):
        t = a0 + k * p["s_t"]
        pts += [(p["Rr"] * cos(t), p["Hs"] + p["Rr"] * sin(t)), (p["Rt"] * cos(t), p["Hs"] + p["Rt"] * sin(t))]
    return pts
def bodies(case):
    p = P(case); Hs = p["Hs"]; a = radians(p["wheel_ang"]); R = {}
    W = p["y1"] - p["y0"]
    R["Frame"] = (2 * p["xo"] * W * p["bt"] + 2 * p["ct"] * W * (p["z_ct"] - p["bt"])
                  - 2 * (pi * (p["bore_d"] / 2) ** 2 * p["brg_w"] + pi * (p["sh_d"] / 2) ** 2 * (p["ct"] - p["brg_w"]))
                  + pi * p["boss_r"] ** 2 * p["wt"] - pi * (p["ins_d"] / 2) ** 2 * p["ins_depth"]
                  + (p["xi"] - p["x_w"]) * p["ledge_w"] * p["ledge_t"],
                  [-p["xo"], p["y0"], 0], [p["xo"], p["y1"], p["z_ct"]])
    L = 2 * (p["xo"] + p["gap_e"]) + p["cr_t"]
    R["Shaft"] = (pi * p["col_r"] ** 2 * p["col_t"] + pi * p["r_sh"] ** 2 * L - seg(p["r_sh"], p["f_sh"]) * (2 * (p["xi"] - p["wt"]) + p["cr_t"]),
                  [-(p["xo"] + p["gap_e"] + p["col_t"]), -p["col_r"], Hs - p["col_r"]], [p["xo"] + p["gap_e"] + p["cr_t"], p["col_r"], Hs + p["col_r"]])
    bore = dA(p["r_sh"] + p["c_d"], p["f_sh"] + p["c_d"])
    xs = p["xi"] - p["wt"]; drum_l = 2 * xs - 2 * p["fl_t"] - p["rt"]
    area_r = p["N"] / 2 * p["Rt"] * p["Rr"] * sin(p["s_t"])
    rp = ratchet_pts(p); b = ubox(circbox(0, Hs, p["Rf"]), ptbox(rp))
    R["Spool"] = (2 * pi * p["Rf"] ** 2 * p["fl_t"] + pi * p["Rd"] ** 2 * drum_l + area_r * p["rt"] - bore * 2 * xs,
                  [-xs, b[0], b[1]], [xs, b[2], b[3]])
    for Lt, x0 in (("Left", -p["xi"]), ("Right", xs)):
        R[f"Washer {Lt}"] = (pi * (p["r_hub"] ** 2 - (p["r_sh"] + p["c_d"]) ** 2) * p["wt"],
                             [x0, -p["r_hub"], Hs - p["r_hub"]], [x0 + p["wt"], p["r_hub"], Hs + p["r_hub"]])
    hy, hz = rot(0, Hs - p["cr_l"], a, 0, Hs); b = ubox(circbox(0, Hs, p["cr_r"]), circbox(hy, hz, p["cr_r"]))
    xc = p["xo"] + p["gap_e"]
    R["Crank"] = ((pi * p["cr_r"] ** 2 + 2 * p["cr_r"] * p["cr_l"] - bore) * p["cr_t"] + pi * p["hd_r"] ** 2 * p["hd_l"],
                  [xc, b[0], b[1]], [xc + p["cr_t"] + p["hd_l"], b[2], b[3]])
    poly = [(0, Hs + p["Rr"] + p["c_p"]), (p["Rt"] * sin(p["s_t"]), p["zb_p"]), (p["Lp"] + p["lev"], p["zb_p"]),
            (p["Lp"] + p["lev"], p["zb_p"] + p["pw"]), (0, p["zb_p"] + p["pw"])]
    y_pin = p["Lp"] + p["ys"]
    pin = [(y_pin - p["pin_r"], p["zb_p"] - p["pin_l"]), (y_pin + p["pin_r"], p["zb_p"] - p["pin_l"]), (y_pin - p["pin_r"], p["zb_p"]), (y_pin + p["pin_r"], p["zb_p"])]
    turned = [rot(y, z, p["pa"], p["Lp"], p["zp"]) for y, z in poly + pin]
    b = ptbox(turned)
    R["Pawl"] = ((shoelace(poly) - pi * (p["piv_d"] / 2) ** 2) * p["rt"] + pi * p["pin_r"] ** 2 * p["pin_l"],
                 [p["x_w"], b[0], b[1]], [p["x_w"] + p["rt"], b[2], b[3]])
    for s, x in (("Left", -(p["xi"] + p["brg_w"])), ("Right", p["xi"])):
        R[f"Bearing {s}"] = (pi * ((p["brg_od"] / 2) ** 2 - p["r_sh"] ** 2) * p["brg_w"],
                             [x, -p["brg_od"] / 2, Hs - p["brg_od"] / 2], [x + p["brg_w"], p["brg_od"] / 2, Hs + p["brg_od"] / 2])
    return R
CASES = [{}, {"N": 12}, {"N": 24}, {"N": 12, "tooth_h": 3}, {"N": 24, "tooth_h": 5}, {"rel": 1}, {"N": 12, "rel": 1, "tooth_h": 5},
         {"wheel_ang": 4}, {"N": 16, "wheel_ang": -5, "rel": 1}]
if __name__ == "__main__":
    for b, v in bodies({}).items(): print(f"{b:16s} {v[0]:12.3f} {[round(x,3) for x in v[1]]} {[round(x,3) for x in v[2]]}")

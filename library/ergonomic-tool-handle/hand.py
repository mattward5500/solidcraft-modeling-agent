"""Hand-worked volumes and boxes for ergonomic-tool-handle. The ferrule, bit and magnet are worked from their datasheet
sizes at every case. The handle is worked by hand where its section is a circle and the three rail radii are equal
(a cylinder with a rounded back edge: Pappus on the round's corner area); elsewhere its value is a reviewed build."""
from math import pi, sqrt
D = dict(grip_l=110, r_neck=10, r_belly=15, r_end=12, belly_f=0.65, flat_k=0.85)
UNITS = {"belly_f": "", "flat_k": ""}
FIX = dict(fer_od=15.875, fer_id=13.843, fer_l=12, hex_af=6.35, hex_c=0.1, hex_depth=15, bit_l=25, mag_d=6, mag_t=2, mag_c=0.1, r_round=4)
REVIEWED = {}   # filled from a reviewed build for the non-degenerate handle cases
def P(case):
    p = dict(D); p.update(FIX); p.update(case); return p
def hexa(af): return sqrt(3) / 2 * af * af
def bodies(case):
    p = P(case); R = {}
    seat_r = p["fer_id"] / 2
    R["Ferrule"] = (pi * ((p["fer_od"] / 2) ** 2 - seat_r ** 2) * p["fer_l"], [0, -p["fer_od"] / 2, -p["fer_od"] / 2], [p["fer_l"], p["fer_od"] / 2, p["fer_od"] / 2])
    rc = p["hex_af"] / sqrt(3)
    R["Bit"] = (hexa(p["hex_af"]) * p["bit_l"], [p["hex_depth"] - p["bit_l"], -rc, -p["hex_af"] / 2], [p["hex_depth"], rc, p["hex_af"] / 2])
    R["Magnet"] = (pi * (p["mag_d"] / 2) ** 2 * p["mag_t"], [p["hex_depth"], -p["mag_d"] / 2, -p["mag_d"] / 2], [p["hex_depth"] + p["mag_t"], p["mag_d"] / 2, p["mag_d"] / 2])
    holes = hexa(p["hex_af"] + p["hex_c"]) * p["hex_depth"] + pi * ((p["mag_d"] + p["mag_c"]) / 2) ** 2 * p["mag_t"]
    x1 = p["fer_l"] + p["grip_l"]
    if p["r_neck"] == p["r_belly"] == p["r_end"] and p["flat_k"] == 1:
        r, rr = p["r_end"], p["r_round"]
        Ac = rr * rr * (1 - pi / 4); dc = rr * (10 - 3 * pi) / (12 - 3 * pi)
        v = pi * r * r * p["grip_l"] - 2 * pi * (r - dc) * Ac + pi * seat_r ** 2 * p["fer_l"] - holes
        R["Handle"] = (v, [0, -r, -r], [x1, r, r])
    else:
        k = tuple(sorted(case.items()))
        if k in REVIEWED: R["Handle"] = REVIEWED[k]
    return R
CASES = [{}, {"grip_l": 90}, {"grip_l": 130}, {"r_belly": 17, "r_end": 14, "belly_f": 0.5, "flat_k": 1},
         {"r_neck": 12, "r_belly": 12, "r_end": 12, "flat_k": 1}, {"r_neck": 12, "r_belly": 12, "r_end": 12, "flat_k": 1, "grip_l": 90},
         {"r_neck": 12, "r_belly": 12, "r_end": 12, "flat_k": 1, "grip_l": 130}]

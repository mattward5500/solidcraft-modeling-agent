"""Hand-worked values for mug-with-swept-handle.
  Contents: Pappus: a cylinder of the inside radius over the inside height, less the inside corner round (corner area
  r^2(1 - pi/4) with its centroid r(10 - 3 pi)/(12 - 3 pi) from the corner).
  Body (no handle): the outside solid (cylinder to H, less the foot round, plus the lip's half-disc revolved about the
  axis at its centre's radius) less the Contents. Not a body of the model; fit.py uses it to report the handle's share.
  Mug: a reviewed build (the swept handle and its blends), REVIEWED below."""
from math import pi
D = dict(dia=82, r_blend=3)
UNITS = {}
F = dict(H=95, wall=3.5, base_t=6, r_foot=4, r_in=6)
REVIEWED = {(): (119581.871, [-41.0, -41.0, 0.0], [81.5, 41.0, 96.75]),
            (("dia", 70),): (98899.742, [-35.0, -35.0, 0.0], [75.5, 35.0, 96.75]),
            (("dia", 95),): (143519.107, [-47.5, -47.5, 0.0], [88.0, 47.5, 96.75]),
            (("r_blend", 2),): (119514.696, [-41.0, -41.0, 0.0], [81.5, 41.0, 96.75]),
            (("r_blend", 4),): (119678.421, [-41.0, -41.0, 0.0], [81.5, 41.0, 96.75]),
            (("dia", 70), ("r_blend", 4)): (98992.947, [-35.0, -35.0, 0.0], [75.5, 35.0, 96.75])}
def corner(R, r):   # volume removed by rounding a square corner of radius r at radius R (convex outward corner)
    Ac = r * r * (1 - pi / 4); d = r * (10 - 3 * pi) / (12 - 3 * pi); return 2 * pi * (R - d) * Ac
def P(case):
    p = dict(D); p.update(F); p.update(case); p["R"] = p["dia"] / 2; p["Ri"] = p["R"] - p["wall"]; return p
def contents(p): return pi * p["Ri"] ** 2 * (p["H"] - p["base_t"]) - corner(p["Ri"], p["r_in"])
def body_only(p):
    outer = pi * p["R"] ** 2 * p["H"] - corner(p["R"], p["r_foot"]) + 2 * pi * (p["R"] - p["wall"] / 2) * pi * (p["wall"] / 2) ** 2 / 2
    return outer - contents(p)
def bodies(case):
    p = P(case); R = {}
    R["Contents"] = (contents(p), [-p["Ri"], -p["Ri"], p["base_t"]], [p["Ri"], p["Ri"], p["H"]])
    R["Mug"] = REVIEWED[tuple(sorted(case.items()))]
    return R
CASES = [{}, {"dia": 70}, {"dia": 95}, {"r_blend": 2}, {"r_blend": 4}, {"dia": 70, "r_blend": 4}]

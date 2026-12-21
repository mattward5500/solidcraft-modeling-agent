"""Hand values for saddle-rest. Every section is the end section lowered by delta(x): a flat base wid wide, upright sides to
the shoulder and an arch on top. The arch is one degree-4 Bezier with control points (w/2, 0), (w/2, k), (0, k), (-w/2, k),
(-w/2, 0) above the shoulder, k = arch_rise * 8 / 7: its crown is (1 + 4 + 6 + 4 + 1 - 2) / 16 k = 7/8 k = arch_rise and the
area under it is (5/7) k wid = (40/49) arch_rise wid (Green's theorem on the Bernstein polynomials; arch_area() checks it
numerically). Section area = wid * shoulder + (40/49) wid arch_rise.
Three stations at equal spacing, paired point for point, give each point a parabola through them:
delta(x) = saddle_depth * (1 - (2 x / len)^2), with its one low point at the middle and no other turning point.
Ideal volume = len * end area - wid * (2/3) * saddle_depth * len. The loft is a fitted surface, so between stations the built
part can sit slightly off this ideal: fit.py measures by how much.
  python3 hand.py [len wid end_h arch_rise saddle_depth]"""
import math, sys
def arch_area(w=44.0, rise=8.0, n=20000):
    k = rise * 8 / 7; P = [(w/2, 0), (w/2, k), (0, k), (-w/2, k), (-w/2, 0)]
    pt = lambda t: [sum(math.comb(4, i) * t**i * (1-t)**(4-i) * p[j] for i, p in enumerate(P)) for j in (0, 1)]
    q = [pt(i / n) for i in range(n + 1)]
    return -sum((b[0] - a[0]) * (a[1] + b[1]) / 2 for a, b in zip(q, q[1:]))
def values(L=100.0, W=44.0, end_h=22.0, rise=8.0, d=4.0, xs=(-50, -40, -30, -20, -10, 0)):
    sh = end_h - rise
    drop = lambda x: d * (1 - (2 * x / L) ** 2)
    arch = 40 / 49 * W * rise; area_end = W * sh + arch
    return {"area_end": round(area_end, 3), "area_waist": round(area_end - W * d, 3),
            "volume": round(L * area_end - W * 2 / 3 * d * L, 3),
            "crown": {x: round(end_h - drop(x), 3) for x in xs}, "shoulder": {x: round(sh - drop(x), 3) for x in xs},
            "area": {x: round(area_end - W * drop(x), 3) for x in xs}}
if __name__ == "__main__":
    a = [float(x) for x in sys.argv[1:6]] or [100.0, 44.0, 22.0, 8.0, 4.0]
    print(values(*a)); print("arch area numeric", round(arch_area(a[1], a[3]), 4), "= 40/49 wid rise", round(40 / 49 * a[1] * a[3], 4))

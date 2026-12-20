"""Hand checks for soft-square-to-round-lamp-diffuser (exact arithmetic, no CAD):
collar region, Mounting Plate, and the rim's cross-section area of both versions.
python3 hand.py [open_w corner_s wall]"""
import math, sys
w, s, t = (float(v) for v in sys.argv[1:4]) if len(sys.argv) > 3 else (130.0, 25.0, 1.6)
Rc, ch, ft, fid, br, cd = 42.0, 12.0, 3.0, 63.0, 36.0, 3.4
pt, ph, ih, il = 8.0, 41.0, 4.0, 5.7
f1, f2 = 0.3, 0.62
pi = math.pi
# collar region from z = -11.5 to 0: flange annulus less three M3 holes, plus the collar wall below it
collar = pi * (Rc**2 - (fid / 2)**2) * ft - 3 * pi * (cd / 2)**2 * ft + pi * (Rc**2 - (Rc - t)**2) * (11.5 - ft)
plate = pi * (Rc**2 - (ph / 2)**2) * pt - 3 * pi * (ih / 2)**2 * (il + 0.8)
def area_g1(h, r): return (2 * h)**2 - (4 - pi) * r**2           # square with arc corners of radius r
GL = [(-0.9739065285171717, 0.0666713443086881), (-0.8650633666889845, 0.1494513491505806), (-0.6794095682990244, 0.2190863625159820),
      (-0.4333953941292472, 0.2692667193099963), (-0.1488743389816312, 0.2955242247147529), (0.1488743389816312, 0.2955242247147529),
      (0.4333953941292472, 0.2692667193099963), (0.6794095682990244, 0.2190863625159820), (0.8650633666889845, 0.1494513491505806),
      (0.9739065285171717, 0.0666713443086881)]
def area_g2(h, s):
    """Green's theorem over the closed outline: 4 straight sides and 4 degree-5 Bezier corners (exact: 10-point Gauss-Legendre
    integrates the degree-9 integrand exactly)."""
    hs = h - s
    P = [(h, hs), (h, hs + f1 * s), (h, hs + f2 * s), (hs + f2 * s, h), (hs + f1 * s, h), (hs, h)]
    def B(u, d=0):
        n = 5
        if d == 0: return [sum(math.comb(n, i) * (1 - u)**(n - i) * u**i * P[i][k] for i in range(6)) for k in (0, 1)]
        Q = [(5 * (P[i + 1][0] - P[i][0]), 5 * (P[i + 1][1] - P[i][1])) for i in range(5)]
        return [sum(math.comb(4, i) * (1 - u)**(4 - i) * u**i * Q[i][k] for i in range(5)) for k in (0, 1)]
    corner = 0.0
    for x, wt in GL:
        u = (x + 1) / 2; (px, py), (dx, dy) = B(u), B(u, 1)
        corner += wt / 2 * 0.5 * (px * dy - py * dx)
    side = 0.5 * (h * (2 * hs) - 0)    # x dy - y dx along x = h from y = -hs to hs
    return 4 * (corner + side)
rim_g1 = area_g1(w / 2, s) - area_g1(w / 2 - t, s - t)
rim_g2 = area_g2(w / 2, s) - area_g2(w / 2 - t, s - t)
if __name__ == "__main__":
    print(f"open_w {w} corner_s {s} wall {t}")
    print(f"collar region z -11.5..0: {collar:.3f} mm3")
    print(f"Mounting Plate: {plate:.3f} mm3")
    print(f"rim section area G1 {rim_g1:.4f} mm2, 5.5 mm slab {rim_g1*5.5:.3f} mm3")
    print(f"rim section area G2 {rim_g2:.4f} mm2, 5.5 mm slab {rim_g2*5.5:.3f} mm3")
    print(f"outer opening area G2 {area_g2(w/2, s):.3f}, G1 {area_g1(w/2, s):.3f}, square {w*w:.1f}")

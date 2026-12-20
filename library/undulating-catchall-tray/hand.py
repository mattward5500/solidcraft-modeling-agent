"""Hand check for the tray with a flat rim (all six rim heights equal, H): the revolved shell cut by a plane.
Volume = 2 pi * integral of x dA over the half-profile (Pappus), with the wall curve sampled densely.
The wall curve is a clamped cubic B-spline through 5 control points with knots 0,0,0,0,0.5,1,1,1,1 (an assumption the
match with the build confirms)."""
import math, sys
def bspline(P, u):
    k = [0, 0, 0, 0, 0.5, 1, 1, 1, 1]; p = 3
    def N(i, p, u):
        if p == 0:
            return 1.0 if (k[i] <= u < k[i + 1]) or (u == 1 and k[i] < u <= k[i + 1] and k[i+1] == 1 and i == 4) else 0.0
        a = 0 if k[i + p] == k[i] else (u - k[i]) / (k[i + p] - k[i]) * N(i, p - 1, u)
        b = 0 if k[i + p + 1] == k[i + 1] else (k[i + p + 1] - u) / (k[i + p + 1] - k[i + 1]) * N(i + 1, p - 1, u)
        return a + b
    x = sum(N(i, p, u) * P[i][0] for i in range(5)); z = sum(N(i, p, u) * P[i][1] for i in range(5))
    return x, z
def clip(poly, H):
    out = []
    for i in range(len(poly)):
        a, b = poly[i - 1], poly[i]
        ain, bin_ = a[1] <= H, b[1] <= H
        if bin_:
            if not ain: t = (H - a[1]) / (b[1] - a[1]); out.append((a[0] + t * (b[0] - a[0]), H))
            out.append(b)
        elif ain:
            t = (H - a[1]) / (b[1] - a[1]); out.append((a[0] + t * (b[0] - a[0]), H))
    return out
def ixA(poly):
    s = 0; A = 0
    for i in range(len(poly)):
        (x0, y0), (x1, y1) = poly[i - 1], poly[i]
        cr = x0 * y1 - x1 * y0; s += (x0 + x1) * cr; A += cr
    return s / 6, A / 2
def tray(H, foot_r=58, foot_h=4, rise=10, bowl_r=80, bowl_z=30, top_r=98, z_top=60, wall=2.4, edge_r=1, pad_d=8.4, pad_depth=0.8, n=40000):
    P = [(foot_r, foot_h), (foot_r, foot_h + rise / 2), (foot_r, foot_h + rise), (bowl_r, bowl_z), (top_r, z_top)]
    us = [i / n for i in range(n + 1)]; C = [bspline(P, min(u, 1 - 1e-15)) for u in us]; C[-1] = P[-1]
    outer = [(0, 0), (foot_r - edge_r, 0)]
    for j in range(1, 400):
        a = -math.pi / 2 + j / 400 * math.pi / 2
        outer.append((foot_r - edge_r + edge_r * math.cos(a), edge_r + edge_r * math.sin(a)))
    outer += [(foot_r, edge_r)] + C + [(0, z_top)]
    inner = [(0, wall), (foot_r - wall, wall), (foot_r - wall, foot_h)]
    for i in range(1, n + 1):
        (x0, z0), (x1, z1) = C[i - 1], C[i]
        dx, dz = x1 - x0, z1 - z0; L = math.hypot(dx, dz)
        xm, zm = (x0 + x1) / 2, (z0 + z1) / 2
        inner.append((xm - wall * dz / L, zm + wall * dx / L))
    # trim the offset curve at the top plane, close along it
    inner = [p for p in inner if p[1] <= z_top] + [(0, z_top)]
    so, ao = ixA(clip(outer, H)); si, ai = ixA(clip(inner, H))
    v = 2 * math.pi * (so - si) - 3 * math.pi * (pad_d / 2) ** 2 * pad_depth
    return v, 2 * math.pi * so
if __name__ == "__main__":
    H = float(sys.argv[1]) if len(sys.argv) > 1 else 25
    v, vo = tray(H)
    print(f"H {H}: tray {v:.3f} mm3 (outer solid below H {vo:.3f})")

def radius_at(H, foot_r=58, foot_h=4, rise=10, bowl_r=80, bowl_z=30, top_r=98, z_top=60, **kw):
    P = [(foot_r, foot_h), (foot_r, foot_h + rise / 2), (foot_r, foot_h + rise), (bowl_r, bowl_z), (top_r, z_top)]
    lo, hi = 0.0, 1 - 1e-12
    for _ in range(100):
        m = (lo + hi) / 2
        if bspline(P, m)[1] < H: lo = m
        else: hi = m
    return bspline(P, lo)[0]

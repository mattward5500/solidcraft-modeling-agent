"""Hand values for s-curve-handle: the path is a clamped cubic B-spline with knots 0,0,0,0,1/3,2/3,1,1,1,1 and control
points (0,0), (0.112 L, 0), (0.252 L, k s), (L - 0.252 L, -k s), (L - 0.112 L, 0), (L, 0) with k = 169/72. Its offset is
k s (N2(t) - N3(t)), whose largest value 72/169 is reached at t = 4/13, so the crest is exactly s. Prints the crest's place,
the smallest bend radius, the curvature sign changes and the length, and the volume pi d^2 / 4 x length (Pappus: a circle
swept square to a plane path that never folds). Pure Python.  python3 hand.py [span sweep_offset grip_d]"""
import math, sys
K = [0, 0, 0, 0, 1/3, 2/3, 1, 1, 1, 1]
def basis(i, p, t):
    if p == 0:
        return 1.0 if (K[i] <= t < K[i+1]) or (t == 1 and K[i] < 1 == K[i+1]) else 0.0
    a = 0 if K[i+p] == K[i] else (t - K[i]) / (K[i+p] - K[i]) * basis(i, p-1, t)
    b = 0 if K[i+p+1] == K[i+1] else (K[i+p+1] - t) / (K[i+p+1] - K[i+1]) * basis(i+1, p-1, t)
    return a + b
def path(L, s):
    k = 169 / 72
    return [(0, 0), (0.112*L, 0), (0.252*L, k*s), (L - 0.252*L, -k*s), (L - 0.112*L, 0), (L, 0)]
def point(P, t):
    w = [basis(i, 3, t) for i in range(6)]
    return sum(a*x for a, (x, _) in zip(w, P)), sum(a*y for a, (_, y) in zip(w, P))
def values(L=125.0, s=15.0, d=12.0, n=6000):
    P = path(L, s); pts = [point(P, i/n) for i in range(n+1)]
    length = sum(math.dist(pts[i], pts[i+1]) for i in range(n))
    curv = []
    for i in range(1, n):
        (x0, y0), (x1, y1), (x2, y2) = pts[i-1], pts[i], pts[i+1]
        cr = (x1-x0)*(y2-y1) - (y1-y0)*(x2-x1)
        curv.append(2*cr / (math.dist(pts[i-1], pts[i]) * math.dist(pts[i], pts[i+1]) * math.dist(pts[i-1], pts[i+1])))
    signs = [1 if c > 0 else -1 for c in curv if abs(c) > 1e-7]
    flips = sum(1 for a, b in zip(signs, signs[1:]) if a != b)
    top = point(P, 4/13)
    return {"crest": [round(top[0], 3), round(top[1], 4)], "trough": [round(L - top[0], 3), round(-top[1], 4)],
            "min_bend_radius": round(1/max(abs(c) for c in curv), 2), "curvature_sign_changes": flips,
            "length": round(length, 3), "volume": round(math.pi*d*d/4*length, 3)}
if __name__ == "__main__":
    a = [float(x) for x in sys.argv[1:4]] or [125.0, 15.0, 12.0]
    print(values(*a))

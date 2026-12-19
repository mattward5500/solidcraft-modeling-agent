"""Cross-check of the reviewed handle values: the rail as a natural cubic spline through its three points, the section
an ellipse r by r*flat_k, integrated in 20000 slices; the back round taken as Pappus on a circle of the end radius,
scaled by flat_k. Not exact for flat sections (the round on an ellipse), so it is a cross-check, not a frozen value."""
from math import pi, sqrt
def vol(grip_l=110, r_neck=10, r_belly=15, r_end=12, belly_f=0.65, flat_k=0.85):
    xs = [12, 12 + grip_l * belly_f, 12 + grip_l]; ys = [r_neck, r_belly, r_end]
    h0, h1 = xs[1] - xs[0], xs[2] - xs[1]
    M1 = 6 * ((ys[2] - ys[1]) / h1 - (ys[1] - ys[0]) / h0) / (2 * (h0 + h1))
    def S(x):
        if x <= xs[1]: h, a, b, ya, yb, Ma, Mb = h0, xs[0], xs[1], ys[0], ys[1], 0, M1
        else: h, a, b, ya, yb, Ma, Mb = h1, xs[1], xs[2], ys[1], ys[2], M1, 0
        t1, t2 = b - x, x - a
        return Ma * t1**3 / (6*h) + Mb * t2**3 / (6*h) + (ya - Ma*h*h/6) * t1 / h + (yb - Mb*h*h/6) * t2 / h
    n = 20000; v = 0; mx = 0
    for i in range(n):
        r = S(12 + grip_l * (i + 0.5) / n); v += pi * r * r * flat_k * grip_l / n; mx = max(mx, r)
    rr = 4; Ac = rr*rr*(1-pi/4); dc = rr*(10-3*pi)/(12-3*pi)
    return v - 2*pi*(r_end-dc)*Ac*flat_k + pi*(13.843/2)**2*12 - sqrt(3)/2*6.45**2*15 - pi*3.05**2*2, mx
if __name__ == "__main__":
    for case, b in [({}, 55090.722), ({"grip_l": 90}, 45268.229), ({"grip_l": 130}, 64915.35), ({"belly_f": 0.5, "flat_k": 1, "r_belly": 17, "r_end": 14}, 81313.386)]:
        v, mx = vol(**case); print(case, round(v, 1), "build", b, f"{(b - v) / b * 100:+.3f}%", "max r", round(mx, 3))

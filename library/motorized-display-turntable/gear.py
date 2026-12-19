"""Involute spur gear outline as a closed polygon (numbers, mm), centred at (0, 0), tooth 0 centred on +X."""
from math import pi, cos, sin, tan, acos, sqrt, atan2
def inv(a): return tan(a) - a
def outline(m, z, alpha_deg=20, backlash=0.0, clearance=0.25, flank_n=8, tip_n=3, root_n=3, phase=0.0):
    a = alpha_deg * pi / 180
    rp = m * z / 2; rb = rp * cos(a); ra = rp + m; rf = rp - (1 + clearance) * m
    psi = (pi * m / 2 - backlash) / (2 * rp)          # half tooth angle at the pitch circle
    half = lambda r: psi + inv(a) - inv(acos(min(1, rb / r)))
    r0 = max(rb, rf)
    rs = [r0 + (ra - r0) * i / flank_n for i in range(flank_n + 1)]
    pts = []
    for k in range(z):
        c = phase + 2 * pi * k / z
        # right flank (clockwise side) from root up, tip arc, left flank down
        flank = [(r, -half(r)) for r in rs]
        if rf < rb: flank = [(rf, -half(rb))] + flank
        tip_h = half(ra)
        tip = [(ra, -tip_h + 2 * tip_h * j / (tip_n + 1)) for j in range(1, tip_n + 1)]
        left = [(r, -t) for r, t in reversed(flank)]
        for r, t in flank + tip + left: pts.append((r * cos(c + t), r * sin(c + t)))
        # root arc to the next tooth
        t0 = c + (half(rb) if rf < rb else half(r0)); t1 = c + 2 * pi / z - (half(rb) if rf < rb else half(r0))
        for j in range(1, root_n + 1):
            t = t0 + (t1 - t0) * j / (root_n + 1); pts.append((rf * cos(t), rf * sin(t)))
    return pts, dict(rp=rp, rb=rb, ra=ra, rf=rf)
def area(pts):
    return abs(sum(x0 * y1 - x1 * y0 for (x0, y0), (x1, y1) in zip(pts, pts[1:] + pts[:1]))) / 2
if __name__ == "__main__":
    p, d = outline(1.5, 70); print(len(p), d, area(p))

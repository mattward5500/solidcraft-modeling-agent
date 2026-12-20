"""Hand calculation of each body's volume and box for joinery-fit-test-plate."""
from math import pi, tan, cos, radians
def calc(col=3, key_out=0, c1=0.05, c2=0.1, c3=0.15, c4=0.2, c5=0.3, c6=0.45):
    pl, pdp, pt, x0, pitch, ya, yb, yc = 104, 60, 8, 12, 16, 12, 30, 42
    pd, fd, tb, tlen, wk, dd, ang, kl, ins, gh = 6, 10, 4, 12, 8, 4, radians(15), 16, 7, 3
    nw, nd = 1, 1.5
    ta = tan(ang); gaps = (c1, c2, c3, c4, c5, c6)
    v = pl*pdp*pt
    for g in gaps:
        fo = g/cos(ang)
        v -= pi/4*(pd + 2*g)**2*pt                                  # round hole, through
        v -= (tb + 2*g)*(tlen + 2*g)*pt                             # flat slot, through
        top = wk + 2*fo; bot = wk + 2*(dd + g)*ta + 2*fo
        v -= (top + bot)/2*(dd + g)*(pdp - yc)                      # dovetail groove, to the back edge
    v -= (1 + 2 + 3 + 4 + 5 + 6 + 1 + 2 + 3)*nw*nd*pt            # label notches, each nw x nd through the plate
    xk = x0 + pitch*(col - 1); lift = pt + 6; ktrav = kl + 4
    vp = pi/4*pd**2*ins + pi/4*fd**2*gh
    vt = tb*tlen*ins + 8*16*gh
    vk = (wk + wk + 2*dd*ta)/2*dd*kl + 4*8*4
    bw = wk/2 + dd*ta
    return {"Test Plate": (v, ((0, 0, 0), (pl, pdp, pt))),
            "Round Test Peg": (vp, ((xk - fd/2, ya - fd/2, pt - ins + key_out*lift), (xk + fd/2, ya + fd/2, pt + gh + key_out*lift))),
            "Flat Test Tab": (vt, ((xk - 4, yb - 8, pt - ins + key_out*lift), (xk + 4, yb + 8, pt + gh + key_out*lift))),
            "Dovetail Test Key": (vk, ((xk - bw, pdp - kl + key_out*ktrav, pt - dd), (xk + bw, pdp + key_out*ktrav, pt + 4)))}

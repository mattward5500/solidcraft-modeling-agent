"""Hand calculation of each body's volume and box for sectioned-instrument-housing."""
from math import pi, tan, cos, radians
def frustum(h, r1, r2): return pi*h/3*(r1*r1 + r1*r2 + r2*r2)
def calc(L=300, sep=0, slide=0, sc=0.2, eg=0.3, loc_c=0.15, slot_c=0.15, dc=0.2):
    Wo, Ho, t, te, lap = 80, 60, 3, 16, 8
    peg_d, peg_l, ch, bot, slot_ext = 6, 6, 0.6, 0.5, 1
    bw, bh, bl = 12, 12, 18
    pln, wt, dd, td, ang, ow, wm = 100, 40, 4, 8, radians(15), 32, 6
    tw, tl, th, ins, clr, cbd, cbh = 12, 8, 12, 4.0, 3.4, 6, 3.5
    xs = L/2; s_t = t/2 + sc/2; s_r = t/2 - sc/2; xa = xs + lap - eg; xb = xs + lap
    ta = tan(ang); wb = wt + 2*dd*ta; fo = dc/cos(ang); xg = L - pln - eg; xd = L - pln - 6
    btrav = lap + peg_l + 5; ptrav = pln + 5
    Wi, Hi = Wo - 2*t, Ho - 2*t
    boss = (bl + bl - bh)/2*bh*bw                       # 45-degree-backed trapezoid section x width
    peg = pi/4*peg_d**2*(peg_l - ch) + frustum(ch, peg_d/2, peg_d/2 - ch)
    # Section A: solid box, end plate te left by the hollow, tongue ring, two bosses, two pegs
    vA = xs*Wo*Ho - (xs - te)*Wi*Hi + (xa - xs)*((Wo - 2*s_t)*(Ho - 2*s_t) - Wi*Hi) + 2*boss + 2*peg
    bA = ((0, -Wo/2, 0), (xa + peg_l, Wo/2, Ho))
    # Section B
    vB = (L - xs)*Wo*Ho - (L - te - xs)*Wi*Hi - lap*((Wo - 2*s_r)*(Ho - 2*s_r) - Wi*Hi) + 2*boss
    vB -= pi/4*(peg_d + loc_c)**2*(peg_l + bot)
    w = peg_d + slot_c; vB -= (2*slot_ext*w + pi/4*w*w)*(peg_l + bot)
    vB += (L - te - xd)*Wi*(td - t)                      # deck
    vB -= (wt + wb)/2*dd*(L - xg)                        # dovetail groove, all through solid
    vB -= ow*(td - dd)*(L - te - xg - wm)               # service opening through the deck
    vB -= (tl + eg)*(tw + 2*sc)*(th + sc)                # tab pocket in the end plate
    vB -= pi/4*ins**2*6.5                                # insert hole
    bB = ((xs, -Wo/2, 0), (L, Wo/2, Ho))
    # Panel
    a, b = wt/2 - fo, wb/2 - fo
    vP = (a + b)*dd*pln + tl*tw*th - pi/4*clr**2*(tl - cbh) - pi/4*cbd**2*cbh
    bP = ((L - pln, -b, Ho - dd - th), (L, b, Ho))
    dB = sep*btrav; dP = dB + slide*ptrav
    sh = lambda bx, d: (tuple(v + (d if i == 0 else 0) for i, v in enumerate(bx[0])), tuple(v + (d if i == 0 else 0) for i, v in enumerate(bx[1])))
    return {"Section A": (vA, bA), "Section B": (vB, sh(bB, dB)), "Service Panel": (vP, sh(bP, dP))}

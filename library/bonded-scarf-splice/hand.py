"""Hand-worked volumes and boxes for bonded-scarf-splice, from the dimensions alone (not from the model)."""
from math import sqrt
def case(k=4, glue_gap=0.15, key_c=0.1, sep=0):
    Wo, Ho, t, land, La, Lb, kw, kh, kb, kx, rw, st = 60, 40, 4, 0.6, 100, 100, 8, 4, 20, 10, 3, 3
    S = k*(t - 2*land); d = glue_gap*sqrt(k*k + 1); xs = S - d + kx; travel = S + kx + 10
    a0, b0 = Wo - 2*land, Ho - 2*land
    fr = a0*b0*S - (a0 + b0)*S*S/k + 4*S**3/(3*k*k)          # integral of (a0 - 2s/k)(b0 - 2s/k) over the slope
    Wi, Hi = Wo - 2*t, Ho - 2*t
    A = (La - d)*Wo*Ho + fr - Wi*Hi*(La + S - d) + 2*kw*kh*(S - d + kx + kb)
    B = Lb*Wo*Ho - fr - Wi*Hi*(Lb - S) + 4*rw*kh*(xs - S) + 2*(kw + 2*key_c + 2*rw)*kh*st
    m = sep*travel
    r = {"Section A": (A, [-La - m, -Wo/2, 0], [xs - m, Wo/2, Ho]), "Section B": (B, [0, -Wo/2, 0], [Lb, Wo/2, Ho])}
    return {n: (round(v, 3), [round(x, 3) for x in a], [round(x, 3) for x in b]) for n, (v, a, b) in r.items()}
if __name__ == "__main__":
    for kw in ({}, {"k": 6}, {"k": 3}, {"k": 8}, {"glue_gap": 0.1}, {"glue_gap": 0.2}, {"key_c": 0.15}, {"sep": 1}):
        print(kw, case(**kw))

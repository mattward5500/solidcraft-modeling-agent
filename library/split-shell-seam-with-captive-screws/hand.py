"""Hand-worked volumes and boxes for split-shell-seam-with-captive-screws, from the dimensions alone (not from the
model). check values in entry.json come from here; the screw's volume is SolidCraft's ISO 4762 M3 x 16 part."""
from math import pi
SCREW = 176.589   # SolidCraft socket_head_cap_screw M3 x 16, from the reviewed build
def c(d, h): return pi/4*d*d*h
def case(seam_z=30, sep=0, lip_c=0.2, reach=5, wfloat=0.6, washer_id=2.5):
    L, W, H, wall, floor_t, roof_t, lip_t, lip_h, bod = 122, 74, 56, 3, 2.5, 2.5, 1.4, 4, 9
    Li, Wi = L/2 - wall, W/2 - wall
    bx, by = Li - lip_t - 1 - bod/2, Wi - lip_t - 1 - bod/2
    ihd = max(5.7 + 0.5, reach + 0.5); pocket_h = 1.5 + wfloat; z_hs = seam_z + 16 - reach
    lift = (lip_h + 20)*max(0, sep - 0.25)/0.75; back = (reach + 0.5)*min(1, 4*sep)
    base = (L*W*seam_z - 2*Li*2*Wi*(seam_z - floor_t) + (2*Li*2*Wi - (2*Li - 2*lip_t)*(2*Wi - 2*lip_t))*(lip_h + 1)
            + 4*c(bod, seam_z - floor_t) - 4*c(4.0, ihd) + 4*c(7.2, 6) - 4*c(4.0, 5.1))
    top = (L*W*(H - seam_z) - (2*Li + 2*lip_c)*(2*Wi + 2*lip_c)*(H - roof_t - seam_z) + 4*c(bod, H - roof_t - seam_z)
           - 4*(c(6.1, H - z_hs) + c(3.4, z_hs - seam_z - pocket_h) + c(6.6, pocket_h)))
    r = {
     "Base Shell": (base, [-61, -37, 0], [61, 37, seam_z + lip_h]),
     "Top Shell": (top, [-61, -37, seam_z + lift], [61, 37, H + lift]),
     "M3 Insert Front Left": (pi/4*(4.6**2 - 9)*5.7, [-bx - 2.3, -by - 2.3, seam_z - 5.7], [-bx + 2.3, -by + 2.3, seam_z]),
     "M2.5 Insert Rear Right": (pi/4*(4.6**2 - 2.5**2)*4, [19 - 2.3, 24.5 - 2.3, 4.5], [19 + 2.3, 24.5 + 2.3, 8.5]),
     "Captive Washer Front Right": (pi/4*(36 - washer_id**2)*1.5, [bx - 3, -by - 3, seam_z + lift], [bx + 3, -by + 3, seam_z + 1.5 + lift]),
     "M3 Screw": (SCREW, [-bx - 2.75, -by - 2.75, seam_z - reach + lift + back], [-bx + 2.75, -by + 2.75, z_hs + 3 + lift + back]),
    }
    return {k: (round(v, 3), [round(x, 3) for x in a], [round(x, 3) for x in b]) for k, (v, a, b) in r.items()}
if __name__ == "__main__":
    for kw in ({}, {"seam_z": 40}, {"seam_z": 24}, {"seam_z": 41}, {"sep": 0.25}, {"sep": 1}, {"lip_c": 0.4}, {"reach": 4.5}, {"wfloat": 1.0}, {"washer_id": 2.3}):
        print(kw)
        for k, v in case(**kw).items(): print("  ", k, v)

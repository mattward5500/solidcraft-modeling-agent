"""Hand calculation of clevis-with-captive-printed-pin volumes and boxes, independent of the CAD build.
usage: hand.py [name=value ...] (mm, deg)"""
import math, sys
P = dict(pin_d=5, pin_c=0.3, tongue_t=6, side_c=0.3, cheek_t=4, barb_h=0.7, barb_w=2, lead_a=30, pin_play=0.3,
         pin_flat=0.3, link_l=30, swing=0, pin_out=0)
for a in sys.argv[1:]:
    k, v = a.split("="); P[k] = float(v)
g = lambda k: P[k]
head_l, head_dd, land, slot_m, eye_w, ck_w, swing_c = 2.5, 4, 0.4, 0.2, 3, 3.5, 1
base_t, sc_off, hp_t, hp_m, ins_hole, ins_dp, clear_d, cb_d, cb_h = 5, 5, 10, 5, 4.0, 7, 3.4, 6, 3.2
pr = g("pin_d")/2; hr = pr + g("pin_c"); gap = g("tongue_t") + 2*g("side_c"); xo = gap/2 + g("cheek_t")
eye_r = hr + eye_w; ck_r = hr + ck_w; zp = base_t + eye_r + swing_c; ys = ck_r + sc_off; base_l = 2*(ys + sc_off)
x_r = xo + g("pin_play"); rl = g("barb_h")/math.tan(math.radians(g("lead_a"))); x_tip = x_r + land + rl; x_s0 = -gap/2
y_in = pr - 1; bw = g("barb_w"); h = g("barb_h")
defl = pr + h - math.sqrt(hr**2 - (bw/2)**2); slot_w = 2*(defl + slot_m)
ins_len = x_tip + xo + 2
pi = math.pi
def seg(R, a):  # circle area beyond a chord at distance a from the centre
    return R*R*math.acos(a/R) - a*math.sqrt(R*R - a*a)
def strip(R, a):  # circle area with |y| < a (unused)
    return 2*(a/2*math.sqrt(R*R - a*a) + R*R/2*math.asin(a/R))
# Host Plate
hp = (2*(xo + hp_m))*(base_l + 2*hp_m)*hp_t - 2*pi*(ins_hole/2)**2*ins_dp
print("Host Plate", round(hp, 4), [-(xo+hp_m), -(base_l/2+hp_m), -hp_t], [xo+hp_m, base_l/2+hp_m, 0])
# Clevis
base = 2*xo*base_l*base_t - 2*(pi*(cb_d/2)**2*cb_h + pi*(clear_d/2)**2*(base_t - cb_h))
cheek = g("cheek_t")*(2*ck_r*(zp - base_t) + pi*ck_r**2/2 - pi*hr**2)
print("Clevis", round(base + 2*cheek, 4), [-xo, -base_l/2, 0], [xo, base_l/2, zp + ck_r])
# Link
lk = g("tongue_t")*(2*eye_r*g("link_l") + pi*eye_r**2 - 2*pi*hr**2)
s = math.radians(g("swing"))
# swung about X through (0,0,zp): far eye centre at (y, z) = (-L sin s, zp + L cos s) for +X rotation
fy, fz = -g("link_l")*math.sin(s), zp + g("link_l")*math.cos(s)
ymin, ymax = min(-eye_r, fy - eye_r), max(eye_r, fy + eye_r)
zmin, zmax = min(zp - eye_r, fz - eye_r), max(zp + eye_r, fz + eye_r)
print("Link", round(lk, 4), [-g("tongue_t")/2, round(ymin, 4), round(zmin, 4)], [g("tongue_t")/2, round(ymax, 4), round(zmax, 4)])
# Pin
rh = pr + head_dd/2; a = pr - g("pin_flat")
L_sh = x_tip + xo
v = pi*rh**2*head_l + pi*pr**2*L_sh
v -= seg(rh, a)*head_l + seg(pr, a)*L_sh
# split: strip |y| < slot_w/2 in the shank, above the flat (the strip's chords all reach below the flat)
sw2 = slot_w/2
assert math.sqrt(pr*pr - sw2*sw2) > a

# exact: within |y|<sw2, z from -a to +sqrt(pr^2-y^2)
strip_area = (sw2*math.sqrt(pr*pr - sw2*sw2) + pr*pr*math.asin(sw2/pr)) + 2*sw2*a
v -= strip_area*(x_tip - x_s0)
# barbs: polygon in (x, y) above y_in, extruded bw, less the part inside the prong (constant section along x)
poly = (x_tip - x_r)*(pr - y_in) + land*h + h*rl/2
zz = bw/2
assert math.sqrt(pr*pr - zz*zz) > y_in and zz < a
ov = (zz*math.sqrt(pr*pr - zz*zz) + pr*pr*math.asin(zz/pr)) - bw*y_in
v += 2*(bw*poly - ov*(x_tip - x_r))
dx = -g("pin_out")*ins_len
print("Pin", round(v, 4), [round(-xo - head_l + dx, 4), -rh, round(zp - a, 4)], [round(x_tip + dx, 4), rh, zp + rh])
print("derived: zp", zp, "x_tip", round(x_tip, 4), "slot_w", round(slot_w, 4), "defl", round(defl, 4),
      "strain%", round(150*(pr - sw2)*defl/(x_r - x_s0)**2, 4), "engagement", round(h - g("pin_c"), 4))

"""Hand calculation of replaceable-snap-clip volumes and boxes, independent of the CAD build.
usage: python3 hand.py [name=value ...] (mm, deg)"""
import math, sys
P = dict(rib_h=16, rib_t=4, leg_t=1.6, clip_w=6, hook_d=0.8, lead_a=30, fit_c=0.3, snap_g=0.2, bridge_t=2.5,
         wall_t=3, tool_w=2.5, clip_up=0)
for a in sys.argv[1:]:
    k, v = a.split("="); P[k] = float(v)
g = P.get
land, leg_g, rib_end, pl, sw = 0.5, 0.6, 3, 25, 30
hp = g("fit_c") + g("hook_d"); rl = hp/math.tan(math.radians(g("lead_a"))); z_ret = leg_g + rl + land
n_h = z_ret + g("snap_g"); n_d = g("hook_d") + g("fit_c"); n_w = g("clip_w") + 2*g("fit_c"); rib_x = n_w + 2*rib_end
y_li = g("rib_t") + g("fit_c"); y_lo = y_li + g("leg_t"); z_br = g("rib_h") + g("bridge_t"); lift = g("rib_h") + 5
# Shell (A and B are mirror images): wall + rib half - notch - tool slot (through the wall, between the leg's inner face and the notch's end)
shell = sw*pl*g("wall_t") + rib_x*g("rib_t")*g("rib_h") - n_w*n_d*n_h - g("tool_w")*(y_li - (g("rib_t") - n_d))*g("wall_t")
print("Shell A", round(shell, 4), [-sw/2, -pl, -g("wall_t")], [sw/2, 0, g("rib_h")])
print("Shell B", round(shell, 4), [-sw/2, 0, -g("wall_t")], [sw/2, pl, g("rib_h")])
# Clip section: bridge across, two legs from leg_g up to the bridge, two hooks (trapezoid p x (land .. land + rl))
area = 2*y_lo*g("bridge_t") + 2*g("leg_t")*(g("rib_h") - leg_g) + 2*(hp*land + hp*rl/2)
dz = g("clip_up")*lift
print("Clip", round(area*g("clip_w"), 4), [-g("clip_w")/2, -y_lo, round(leg_g + dz, 4)], [g("clip_w")/2, y_lo, round(z_br + dz, 4)])
L = g("rib_h") - z_ret
print("derived: z_ret", round(z_ret, 4), "n_h", round(n_h, 4), "leg_l", round(L, 4), "strain%", round(150*g("leg_t")*g("hook_d")/L**2, 4))

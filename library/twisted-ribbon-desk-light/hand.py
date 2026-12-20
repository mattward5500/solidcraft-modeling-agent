"""Hand figures for twisted-ribbon-desk-light: the Base, the Diffuser and the LED Strip.
A profile swept along a straight line with a twist keeps its area in every plane square to the line, so a twisted
sweep's volume is its profile's area times its length."""
import math

def base():
    L, W, H, rc = 160, 100, 16, 20
    block = (L * W - (4 - math.pi) * rc ** 2) * H
    socket = 10.4 * 24.4 * 10                       # z 6..16
    cb = 2 * math.pi * 3 ** 2 * 3.2                 # z 0..3.2, r 3, at y +-7 (clear of the cable hole: 7 > 3 + 3)
    screw = 2 * math.pi * 1.7 ** 2 * (6 - 3.2)      # z 3.2..6 under the socket; above 6 the socket has it
    cable = math.pi * 3 ** 2 * 6                    # z 0..6 under the socket
    groove = (80 - 55) * 5 * 5                      # x -80..-55, |y| <= 2.5, z 0..5
    strip = 2 * (2.5 / 2 * math.sqrt(9 - 2.5 ** 2) + 9 / 2 * math.asin(2.5 / 3))      # integral of sqrt(9 - y^2), |y| <= 2.5: the x <= -55 half
    overlap = strip * 5                             # cable hole and groove share it for z 0..5
    return block - socket - cb - screw - cable - groove + overlap

DIFF_AREA = 10.6 * 2.3 + 13.6 * 1.4                 # stem 10.6 x 2.3, flange 13.6 x 1.4
def diffuser(L_h=150, e_end=4): return DIFF_AREA * (L_h - e_end - 0.3)
def strip(L_h=150, e_end=4): return 10 * 3 * (L_h - e_end - 1)

if __name__ == "__main__":
    print(f"Base {base():.3f}  Diffuser {diffuser():.3f} (area {DIFF_AREA:.2f})  LED Strip {strip():.3f}")

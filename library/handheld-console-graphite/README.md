# Graphite handheld console

**Teaches:** Lofting a grip-lobed handheld from parameter-driven cross sections, hollowing it with a second inset loft, and splitting it on a parting plane.

![preview](preview.png)

A landscape handheld built from an owner's concept sketch: lofted bean-shaped body with grip lobes, recessed screen bezel, round D-pad and button wells, two 4 x 2 speaker grilles, shoulder buttons, and USB-C and LED openings on the bottom edge. Start, Select and a top-edge power button are added to the sketch.

## Parts envelopes

| Part | Envelope used (mm) | Basis |
| --- | --- | --- |
| Pimoroni Pico LiPo 2 | 51 x 21 board | Maker lists about 53 x 21 x 10; hole positions assumed from the Pico footprint |
| Waveshare 3.5in ST7796S (SKU 29318) | 92.44 x 61 x 7 | Outline from Waveshare; **7 mm thickness assumed** |
| Adafruit 3923 speakers | 30 x 20 x 5 | Maker |
| Adafruit 3006 amplifier x2 | 19.4 x 17.8 x 3 | Maker |
| 2000 mAh LiPo (Adafruit 2011) | 36 x 60 x 7 | Maker lists 60 x 36 x 7 |
| 6 x 6 x 5 tactile switches | 6 x 6 x 5 | Omron B3F envelope |
| Button and Start/Select boards | custom | **Assumed; need a PCB or perfboard design** |

Screws follow [Fastener sizes](../../docs/modeling-standards.md#fastener-sizes). The Pico's USB end has locating pins only, because an M2 socket head there overlaps the USB connector envelope.

## Assembly order

1. Heat-set 4 M3 x 5.7 and 4 M2 x 3 inserts into the front shell, and 2 M2 x 3 into the Pico bosses in the back shell.
2. Drop in the button caps, then each button board (2 x M2 x 6 each). Seat the display and speakers.
3. In the back shell, drop the Pico onto its two pins at the USB end and fix the far end with 2 x M2 x 4, then fit the battery (foam pad) and amplifiers, wire, and fit the shoulder caps.
4. Close with 4 x M3 x 10 from the back.

## Parameters (mm)

| Name | Default | Tested range | Drives |
| --- | --- | --- | --- |
| `half_w` | 110 | 106 to 118 | Half of overall width |
| `x_mid` | 52 | 50 to 53 | Station at the screen edge |
| `x_lobe` | 80 | 79 to 81 | Grip lobe station |
| `x_side` | 96 | 93 to 96 | Station where the ends start to close |
| `face_z` | 10 | 10 to 12 | Front face height above the parting plane |
| `top_c` | 36 | 36 to 40 | Top edge at centre |
| `bot_c` | 39 | 39 to 41 | Arch bottom below the X axis at centre |
| `bot_lobe` | 56 | 56 to 58 | Grip lobe bottom below the X axis |
| `back_c` | 14 | 13.5 to 15 | Back depth at centre |
| `back_lobe` | 25 | 22 to 26 | Back depth at the grip lobes |
| `r_face` | 4 | 3 to 4 | Front edge round |
| `wall` | 2.2 | 1.8 to 2.2 | Shell wall |
| `ctl_x` | 76 | 75 to 77 | D-pad and ABXY centre, either side |
| `ctl_y` | 4 | 3 to 5 | D-pad and ABXY centre height |
| `scr_y` | 2 | 1.8 to 2 | Screen centre height |
| `bez_w` | 104 | 98 to 106 | Recessed bezel width |
| `bez_h` | 58 | 56 to 59 | Recessed bezel height |
| `bez_d` | 1 | 0.6 to 1.2 | Bezel recess depth |
| `dwell_d` | 33 | 31 to 35 | D-pad well diameter |
| `ring_d` | 42 | 40 to 43 | Control ring diameter |
| `dpad_s` | 28 | 25 to 29 | D-pad tip to tip |
| `dpad_w` | 9.5 | 8 to 11 | D-pad arm width |
| `ab_pitch` | 11.5 | 10.5 to 12.5 | ABXY button offset from cluster centre |
| `ab_d` | 10 | 9 to 11 | ABXY cap diameter |
| `clear` | 0.25 | 0.15 to 0.4 | Sliding fit per side for caps; size from fit-test-coupon |
| `spk_y` | -30 | -33 to -27 | Speaker grille height |
| `spk_pitch` | 4 | 3.5 to 4.5 | Grille hole pitch |
| `spk_d` | 1.8 | 1.4 to 2 | Grille hole diameter |
| `ss_x` | 10 | 8 to 10.5 | Start and Select offset from centre |
| `ss_y` | -31.8 | -31.9 to -31.5 | Start and Select height |
| `ss_d` | 4.5 | 4 to 4.6 | Start and Select diameter |
| `sh_x` | 62 | 62 to 63 | Shoulder switch and stem position |

## Checks

- `tools/check_entry.py --export` rebuilds, walks every parameter and compares the frozen volumes.
- Interference at the defaults: only the 10 heat-set inserts in their holes, 4.0 mm for M3 and 3.2 mm for M2 (intended press fit).
- Parameters were also walked with interference at both ends, one at a time. Combined changes were not tested.

## Known limits and open risks

- `ctl_x` and `ctl_y` move the controls but not the button-board screws, which sit at fixed coordinates; move those screws after changing either.
- Not printed or wired. No strength, thermal, sound or battery-life claim.
- The shoulder, power and Start/Select switches, amplifiers and battery have rests or backstops, not retention features or wiring channels.
- Shoulder caps have a stem but no pivot or retention. The power pin is loose until glued or flanged.
- The display is held by three ribs and a foam gasket; verify its real thickness and hole positions before printing.
- Shell surfaces are lofts, so fit clearances should come from `fit-test-coupon` and a test print.
- The command script carries fixed coordinates for screw seating; rerun `finish.py` only on a fresh export.

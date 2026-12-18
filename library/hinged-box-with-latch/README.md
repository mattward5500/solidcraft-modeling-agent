# Hinged box with latch

**Teaches:** a printable pin hinge and a front snap latch on one box. The hinge's five knuckles are cut out of two full-length barrels, the axis sits so the lid prints flat, the lid stops at `open_angle` on a stop face derived from that angle, and the latch arm and catch are sized from the same clearance parameters as [snap-fit-latch](../snap-fit-latch/).

![preview](preview.png)

## What it is for

The base pattern for a box whose lid must stay attached: tool boxes, jewellery boxes, electronics cases. Three bodies: **Box**, **Lid** and **Hinge Pin**.

- **Hinge.** A pin hinge of five knuckles along the back wall: box, lid, box, lid, box. The axis sits behind the back wall at `hinge_y`, `lid_t - knuckle_od/2` below the lid top, so the knuckle barrels are flush with the lid's top face and the lid prints flat on that face. The box knuckles grip the pin (`pin_hold`), the lid knuckles turn on it (`pin_clear`).
- **Opening stop.** A plate on the box barrel whose face is the lid's top plane rotated to `open_angle` about the axis, so the lid's back edge lands flat on it. It lies behind the axis and never meets the closed lid.
- **Latch.** A cantilever arm with a hook hangs from a tab on the lid's front edge. A ridge on the front wall under the rim is the catch. The hook's square underside holds the lid shut with `snap_gap` of play; pushing the arm tip out releases it. The arm profile is the one from [snap-fit-latch](../snap-fit-latch/).

## Parameters

| Name | Default | Range | Unit | Drives | Source |
| --- | --- | --- | --- | --- | --- |
| `box_l` | 80 | 60 to 200 | mm | Outside length of box and lid, along the hinge | Proposed default |
| `box_w` | 60 | 40 to 150 | mm | Outside width of box and lid, front to back | Proposed default |
| `box_h` | 40 | 25 to 120 | mm | Box height to the rim, lid not included | Proposed default |
| `wall` | 2 | 1.6 to 4 | mm | Box wall and floor thickness | Proposed default |
| `corner_r` | 6 | 5 to 15 | mm | Outside corner radius in plan; the hinge runs along the straight back between the corners | Proposed default |
| `lid_t` | 3 | 2 to 3.4 | mm | Lid plate thickness; keep below knuckle_od/2 | Proposed default |
| `knuckle_od` | 8 | 7 to 12 | mm | Hinge knuckle outside diameter | Proposed default |
| `pin_d` | 3 | 1.75 to 4 | mm | Hinge pin diameter: printed pin, 3 mm steel rod or 1.75 mm filament | Proposed default; measure the rod or filament used |
| `pin_clear` | 0.2 | 0.1 to 0.4 | mm | Radial clearance, pin to the turning lid knuckles | Set from fit-test-coupon: half the diametral clearance of the hole that turns freely on a pin |
| `pin_hold` | 0.05 | 0 to 0.15 | mm | Radial clearance, pin to the box knuckles that hold it | Set from fit-test-coupon: half the diametral clearance of the tightest hole the pin can still be pushed through |
| `knuckle_gap` | 0.3 | 0.2 to 0.6 | mm | Axial gap between neighbouring knuckles | Set from fit-test-coupon slot clearances |
| `hinge_gap` | 0.4 | 0.2 to 0.8 | mm | Radial gap between the barrels and the box back wall | Proposed default |
| `open_angle` | 105 | 95 to 135 | deg | Angle the lid opens to before it lands on the stops | Proposed default |
| `stop_t` | 2.5 | 2 to 4 | mm | Opening stop thickness | Proposed default |
| `latch_w` | 12 | 8 to 20 | mm | Latch arm and catch ridge width | Proposed default |
| `beam_len` | 10 | 8 to 14 | mm | Free arm length, lid underside to retention face | Proposed default; check insert_strain_pct |
| `beam_t` | 1.6 | 1.2 to 2.4 | mm | Arm thickness in the bending direction | Proposed default; check insert_strain_pct |
| `hook_depth` | 1 | 0.6 to 1.5 | mm | Hook undercut toward the box | Proposed default |
| `lead_in_angle` | 30 | 20 to 45 | deg | Hook lead-in face angle from the arm axis | Proposed default |
| `slot_clear` | 0.3 | 0.1 to 0.5 | mm | Clearance between the arm and the catch ridge | Set from fit-test-coupon |
| `snap_gap` | 0.2 | 0.1 to 0.5 | mm | Vertical play between hook and catch ridge when latched | Proposed default |

Derived (not edited directly): `hinge_y`, `z_axis`, `hinge_len = box_l - 2*corner_r`, `knuckle_l = (hinge_len - 4*knuckle_gap)/5`, the stop and latch heights, and two checks, `engagement = hook_depth - slot_clear` and `insert_strain_pct = 150*beam_t*engagement/beam_len^2` (about 1.7 percent at defaults; a printed arm tolerates only a few percent, so print a test and shorten `hook_depth` or lengthen `beam_len` if it nears 3). Set `pin_clear`, `pin_hold`, `knuckle_gap` and `slot_clear` from the [fit-test-coupon](../fit-test-coupon/) result for the printer in use.

## How it is built

`generate.py` writes `build.json`; edit the generator, not the script.

1. Parameters, then the rounded outline extruded and shelled for the **Box**.
2. **Box Web** (45 degree underside to the back wall), **Box Barrel** and **Opening Stop**, each full hinge length, joined to the Box. Then two slots cut the lid's knuckle positions out of them (**Box Knuckle Split**) and the pin hole is cut (**Box Pin Hole**, `pin_d + 2*pin_hold`).
3. **Catch Ridge** under the rim on the front wall.
4. **Lid Plate**, **Lid Web** and **Lid Barrel** the same way; three slots remove the box knuckle positions (**Lid Knuckle Split**) and **Lid Pin Hole** is `pin_d + 2*pin_clear`.
5. **Latch Tab** and **Latch Arm**: one closed hook profile with expression points.
6. **Hinge Pin**, a plain cylinder of `hinge_len`. It sits in its holes with the clearances above and is modeled as a separate body so it can be printed or swapped for steel rod.
7. Print faces: box floor and lid top. `inspect.interference` across all three bodies.

Splitting one barrel into knuckles by cutting slots from a full-length feature keeps every knuckle length, gap and the pin hole on one set of parameters, so changing `box_l` re-divides the five knuckles evenly.

## Hardware and sources

No purchased hardware. The pin is printed, a 3 mm steel rod or 1.75 mm filament cut to `hinge_len`. Set `pin_d` to the measured rod. Clearances come from [fit-test-coupon](../fit-test-coupon/).

## Check results

`python3 tools/check_entry.py --export library/hinged-box-with-latch`: **PASS** with SolidCraft 0.67.1 on 2026-12-18, with no warnings. Every parameter was walked to both ends of its range and back with no failing feature and every sketch at 0 dof, and the frozen checks (defaults, a large box with a wide knuckle and 135 degree opening, and a thick-wall case with a 1.75 mm pin) match hand-calculated volumes and bounding boxes (see `entry.json` for the arithmetic).

| Check | Expected | Measured | Result |
| --- | --- | --- | --- |
| Box, Lid, Pin volumes and boxes, defaults | 32945.974, 15907.244, 480.664 mm³ | same | pass |
| Interference, closed lid, defaults | none | none | pass |
| Lid copy turned 60 and 104 degrees about the hinge axis | no overlap with Box or Pin | smallest gap 0.077 mm at 104 degrees | pass |
| Lid copy turned exactly `open_angle` (105) | contact with the stop, no overlap | gap 0.0 mm | pass |
| Lid copy turned 106 degrees | overlap with the stop | 18.2 mm³ | pass (stop works) |
| Pin to lid knuckle bore | `pin_clear` | 0.20 mm | pass |

## Print test

Not printed yet. When printed: printer, material, orientation, whether the lid swings freely and the pin holds, the `pin_clear`, `pin_hold` and `slot_clear` values used, and how many open and close cycles the latch arm survives.

## Known limits

- The lid turns on a joint made by hand in the check, not a motion study. The latch's snap-over travel and arm strain are not simulated; only the derived `insert_strain_pct` estimate is.
- The lid opens only to `open_angle` (95 to 135 degrees); the stop, not the rim, ends the swing.
- The hinge sits on the straight part of the back wall, so keep `hinge_len` positive: `box_l` above `2*corner_r` plus about 4 mm per knuckle gap and knuckle.
- No lip or seal: the lid rests flat on the rim. Combine with [box-with-lift-off-lid](../box-with-lift-off-lid/) for a lipped fit.
- Not checked: hinge wear, latch force, or the fit on a real print.

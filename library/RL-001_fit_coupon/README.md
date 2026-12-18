# RL-001 Fit coupon

**Teaches:** driving many features from a few parameters with expressions. Each opening is nominal size plus a clearance that grows by a fixed step, and the coupon's size and spacing are derived so nothing overlaps at any setting in range.

![preview](preview.png)

## What it is for

Print this before any part with a printed fit (lids, pegs, hinges, snap fits, bins). Push the test pin into each hole and the test tab into each slot. The tightest one that still goes in by hand is your press fit; the first one that moves freely is your slip fit. Put those numbers into the clearance parameters of every later entry for that printer, material and orientation.

## Parameters

| Name | Default | Range | Unit | Drives | Source |
| --- | --- | --- | --- | --- | --- |
| `peg_d` | 5 | 3 to 10 | mm | Nominal pin diameter, and the hole ladder | Proposed default; set to the pin or shaft you need to fit |
| `tab_w` | 4 | 2 to 8 | mm | Nominal tab thickness, and the slot ladder | Proposed default; set to your wall or tab thickness |
| `tab_len` | 10 | 6 to 16 | mm | Nominal tab width across the slot | Proposed default |
| `clearance_start` | 0.1 | 0 to 0.3 | mm | Total (diametral) clearance of the tightest hole and slot | Proposed default |
| `clearance_step` | 0.1 | 0.05 to 0.2 | mm | Clearance added at each of the six steps | Proposed default |
| `plate_t` | 4 | 3 to 8 | mm | Coupon thickness, which is the length of fit tested | Proposed default |
| `gap` | 4 | 3 to 8 | mm | Material between openings and to the edge | Proposed default |

Derived (not edited directly): `clearance_max = clearance_start + 5*clearance_step`, `pitch = max(peg_d, tab_w) + clearance_max + gap`, `row_pitch = max(peg_d, tab_len) + clearance_max + gap`, `plate_l = 6*pitch + gap`, `plate_w = 2*row_pitch + gap`.

Hole k (k = 0..5) has diameter `peg_d + clearance_start + k*clearance_step`; slot k is `tab_w + c` by `tab_len + c` with the same clearance. At the defaults the ladder runs 0.1 to 0.6 mm.

## How it is built

`generate.py` writes `build.json`; edit the generator, not the script.

1. Parameters, then the derived parameters above.
2. **Coupon Outline** sketch on XY: centre rectangle dimensioned `plate_l` by `plate_w`, extruded `plate_t` as body Coupon, vertical corners filleted R2.
3. **Hole Ladder** sketch on the top face plane: six circles centred at `(k - 2.5)*pitch, row_pitch/2`, each diameter an expression; cut through all.
4. **Slot Ladder** sketch: six dimensioned centre rectangles on the lower row; cut through all.
5. **Tight End Mark**: a 2 mm dimple 0.6 mm deep beside the tightest hole, so you can tell the ends apart.
6. **Test Pin** (`peg_d`, height `plate_t + 6 mm`) and **Test Tab** (`tab_w` by `tab_len`, same height) as separate bodies next to the coupon.
7. Print faces set on the bottom of all three bodies.

Every sketch ends at 0 degrees of freedom.

## Hardware and sources

None. No bought parts; all values are proposed defaults to be replaced by your own print results.

## Check results

`python3 tools/check_entry.py --export library/RL-001_fit_coupon`: PASS with SolidCraft 0.67.1 on 2026-12-18. The walk took every parameter to its min, max and back to default with no feature errors, 0 dof on every sketch and all bodies closed.

| Check | Expected | Result |
| --- | --- | --- |
| Coupon at defaults | 6543.549 mm³, ±30.8 × ±16.6 × 0..4 mm | Pass |
| Test Pin at defaults | 196.35 mm³ (π·2.5²·10) | Pass |
| Test Tab at defaults | 400 mm³ (4·10·10) | Pass |
| Coupon, `peg_d` = 8 mm | 8159.233 mm³, ±39.8 × ±16.6 mm | Pass |
| Coupon, both clearances 0.2 mm | 7131.519 mm³, ±32.6 × ±17.2 mm | Pass |

Expected volumes are hand-computed from the formula in `entry.json`, not copied from the model.

## Print test

Not printed yet. When printed, record printer, material, nozzle, layer height, orientation and which hole and slot gave press and slip fits in `print_tested`.

## Known limits

- Clearances are diametral (total), not per side.
- Printed flat, so holes test fit across layers; a pin printed upright fits differently from one printed on its side. Print a second coupon on its edge if your part's fit runs the other way.
- The ladder is fixed at six steps; change the count in `generate.py`.

# Hinged tool case with inserts

**Teaches:** assembling a case from library pieces. The hinge and catch come from [hinged-box-with-latch](../hinged-box-with-latch/) and the latch arm from [snap-fit-latch](../snap-fit-latch/), on two shelled halves. Alignment (a lip on the lid) is kept apart from retention (two latches), the hinge axis sits on the parting plane so a deep lid swings clear, and the trays are laid out on a grid that two counts drive.

![preview](preview.png)

![exploded](exploded-preview.png)

Status: `validated_cad` (builds, parameter walk and frozen checks pass, lid swing checked). Nothing is print tested.

## Parts

| Part | Body | Process | Notes |
| --- | --- | --- | --- |
| Bottom shell | `Bottom Shell` | printed | Rounded box open at the top; three hinge knuckles with a 45 degree web; two catch ridges on the front wall |
| Lid | `Lid` | printed | Rounded shell open at the bottom; locating lip with a shelf; two hinge knuckles; two latch arms on tabs down its front |
| Hinge pin | `Hinge Pin` | printed | Plain rod the length of the hinge |
| Single tray | `Insert Single` | printed | One grid cell, front left |
| Rest-of-row tray | `Insert Rest Of Row` | printed | The rest of the front row, `cols - 1` cells |
| Back-row tray | `Insert Back Row` | printed | A whole row at the back, `cols` cells |

With `rows` above 2 the middle rows are left free for more trays of the same kind (print another `Insert Back Row`).

## Location and retention (kept separate)

| Joint | Located by | Held by |
| --- | --- | --- |
| Lid to bottom shell, closed | The lid's lip inside the bottom shell's rim, `lip_clear` per side, and the hinge | Two snap latches: each arm's hook under a catch ridge on the front wall |
| Lid to bottom shell, hinge | The pin through all five knuckles, `knuckle_gap` between them | The pin turns in the lid's knuckles (`pin_clear`) and is held by the tight bore in the bottom shell's knuckles (`pin_hold`) |
| Trays in the bottom shell | The shell walls and each other, `insert_clear` apart on the grid | Gravity; the lid lip stops them `top_clear` (1 mm) above their tops |

## Shared parameters

| Parameter | Drives |
| --- | --- |
| `inner_l`, `inner_w`, `wall`, `corner_r` | Both shells' outlines, the lid lip, the hinge length and the tray grid |
| `inner_h`, `lip_h` | Bottom shell depth, the parting plane and hinge axis, the latch heights and the tray height |
| `knuckle_od`, `hinge_gap`, `knuckle_gap`, `pin_d` | Both halves of the hinge and the pin |
| `beam_len`, `hook_depth`, `slot_clear`, `snap_gap`, `latch_w` | The arms on the lid and the catch ridges on the bottom shell together |
| `cols`, `rows`, `insert_clear` | All three trays |

Derived checks: `engagement = hook_depth - slot_clear` (0.7 mm) and `insert_strain_pct = 150*beam_t*engagement/beam_len^2` (1.46 % at the defaults), the snap-fit-latch formula.

## Parameters

| Name | Default | Range | Unit | Source |
| --- | --- | --- | --- | --- |
| `inner_l` | 200 | 120 to 300 | mm | Proposed default |
| `inner_w` | 120 | 80 to 200 | mm | Proposed default |
| `inner_h` | 48 | 30 to 80 | mm | Proposed default |
| `lid_h` | 20 | 12 to 40 | mm | Proposed default |
| `wall` | 2.4 | 2 to 4 | mm | Proposed default |
| `corner_r` | 8 | 8 to 15 | mm | Proposed default |
| `lip_h` | 5 | 3 to 8 | mm | Proposed default |
| `lip_clear` | 0.3 | 0.15 to 0.5 | mm | From [fit-test-coupon](../fit-test-coupon/) |
| `knuckle_od` | 10 | 8 to 12 | mm | hinged-box-with-latch, scaled up |
| `pin_d` | 4 | 3 to 5 | mm | Proposed default |
| `pin_clear` | 0.2 | 0.1 to 0.4 | mm | From fit-test-coupon; hinged-box-with-latch default |
| `pin_hold` | 0.05 | 0 to 0.15 | mm | hinged-box-with-latch default |
| `knuckle_gap` | 0.3 | 0.2 to 0.6 | mm | hinged-box-with-latch default |
| `hinge_gap` | 0.4 | 0.2 to 0.8 | mm | hinged-box-with-latch default |
| `latch_w` | 12 | 8 to 20 | mm | hinged-box-with-latch default |
| `beam_len` | 12 | 10 to 16 | mm | snap-fit-latch arm; 12 mm keeps strain near 1.5 % |
| `beam_t` | 2 | 1.6 to 2.4 | mm | snap-fit-latch default |
| `hook_depth` | 1 | 0.6 to 1.5 | mm | snap-fit-latch default |
| `lead_in_angle` | 30 | 20 to 45 | deg | snap-fit-latch default |
| `slot_clear` | 0.3 | 0.1 to 0.5 | mm | From fit-test-coupon; snap-fit-latch default |
| `snap_gap` | 0.2 | 0.1 to 0.5 | mm | snap-fit-latch default |
| `cols` | 3 | 2 to 5 | | Proposed default |
| `rows` | 2 | 2 to 4 | | Proposed default |
| `insert_clear` | 0.6 | 0.3 to 1 | mm | From fit-test-coupon |
| `insert_wall` | 1.6 | 1.2 to 2.4 | mm | Proposed default |

## Print orientation and splits

- **Split line:** the parting plane at the bottom shell's rim, `box_h` above its underside. The hinge axis lies on it, behind the back wall.
- **Bottom shell:** on its underside. The knuckle webs have a 45 degree underside so they print without supports. The catch ridges' square undersides overhang by `ridge_p` (1.5 mm), which bridges.
- **Lid:** on its top face, open side up, so the lip, the latch arms and the knuckles all grow upward. The arms' length runs along the layers' build direction here; print a test latch first, or print the lid on its back if the arms crack.
- **Pin:** standing on one end.
- **Trays:** on their floors.

## Assembly sequence

1. Drop the trays into the bottom shell, `Insert Back Row` first.
2. Set the lid on the bottom shell with its knuckles between the bottom shell's, lip inside the rim.
3. Push the pin in from one end through all five knuckles. The bottom shell's tight bores hold it; a drop of glue in an end knuckle makes it permanent.
4. Close the lid: the latch arms ride over the catch ridges and snap under them.
5. To open, pull each latch arm's tip outward by about 1 mm and lift the lid.

## Hardware

None. Every part is printed. The pin can be swapped for a 4 mm steel rod of the same length.

## Checks

`python3 tools/check_entry.py --export library/hinged-tool-case-with-inserts`: **PASS** with SolidCraft 0.67.1 on 2026-12-19. The build rebuilds, every parameter was walked to both ends of its range and back with no failing feature and every sketch at 0 dof, and eighteen frozen checks (six bodies at defaults, all-max and all-min) pass.

Expected values are worked out by hand: each shell is its rounded outline times its height less the cavity, plus the hinge cross-section (web plus three quarters of the barrel, less the pin bore) times the knuckles' length, plus the catch ridges, or the lip, tabs and arm profiles. Trays are rounded outlines less their pockets.

| Body | Defaults | All max | All min |
| --- | --- | --- | --- |
| Bottom Shell | 144948.179 mm³ | in entry.json | in entry.json |
| Lid | 104555.213 | | |
| Hinge Pin | 2372.531 | | |
| Insert Single | 20139.101 | | |
| Insert Rest Of Row | 33595.101 | | |
| Insert Back Row | 47051.101 | | |

**Closed assembly.** `inspect.interference` finds no overlap between any two of the six bodies at defaults, all-max and all-min. Nearest gaps at defaults: lip to bottom shell `lip_clear` (0.3 mm; they touch only on the rim), pin to bottom knuckles 0.05 mm, pin to lid knuckles 0.2 mm, trays 0.6 mm apart, trays 1.0 mm below the lip.

**Lid swing.** For this check only, the lid is turned about the hinge axis with `solid.move` after the parameter changes.

| Lid opened | Result |
| --- | --- |
| 1 and 3 degrees, latches engaged | 1 interference, the hooks under the catch ridges: the latches hold the lid shut |
| 0.3, 1 and 3 degrees, latches released (hook pulled back to `slot_clear`) | none; the lip leaves the rim with 0.03 mm, 0.09 and 0.28 mm to spare |
| 6, 15, 90, 135 and 180 degrees | none; nearest 0.3 mm |
| 180 degrees, every parameter at its minimum | none |

So the lid opens once the latches are released and can lie open behind the case.

## Sources and assumptions

- Hinge layout, 45 degree web, `pin_hold` and `pin_clear`, and the catch ridge: library/hinged-box-with-latch.
- Latch arm and hook profile and the strain formula 1.5·t·y/L²: library/snap-fit-latch.
- Clearances: library/fit-test-coupon.
- **Assumed:** the inside size, lid height, grid, wall and tray sizes are proposed defaults, not taken from any datasheet. There are no bought parts to cite.

## Known limits

- The lip leaves the rim with very little room in the first degree of opening at the defaults (0.03 mm). A sharp print may scrape there; raise `lip_clear` or shorten `lip_h` if it does.
- No opening stop: the lid falls back to 180 degrees.
- Not checked: hinge or latch strength, latch wear after many cycles, or the case's stiffness under load.
- Trays are held only by gravity and the lid; they rattle if the case is shaken.

## Reuse

Copy the parting-plane hinge axis for any deep-lidded box, and the grid tray function for any organizer.

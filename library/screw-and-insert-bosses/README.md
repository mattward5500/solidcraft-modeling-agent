# Screw and insert bosses

**Teaches:** sizing printed screw joints from real hardware. The insert boss comes from the insert maker's table, the clearance hole and counterbore from the screw standard, and the hole depths from the screw length so the screw never bottoms out. Real ISO 4762 screws are seated by joints that follow the holes.

![preview](preview.png)

## What it is for

This is the standard M3 joint for every printed part in the library. The base has two bosses and the lid is screwed down onto them:

- **Left boss:** a brass heat-set insert. Use it for anything opened more than a few times, such as battery doors, service lids and enclosures.
- **Right boss:** the screw threads straight into a printed pilot hole. Use it for joints that rarely open.

The lid has ISO 273 normal clearance holes with counterbores for ISO 4762 socket heads. Print the lid top face down so the counterbores need no support.

## Parameters

| Name | Default | Range | Unit | Drives | Source |
| --- | --- | --- | --- | --- | --- |
| `insert_d` | 4.6 | 4.6 to 5.6 | mm | Insert outer diameter D1 | CNC Kitchen M3 Standard (M3 x 5.7) table |
| `insert_len` | 5.7 | 3 to 6 | mm | Insert length L | Same table |
| `insert_hole_d` | 4.0 | 3.8 to 4.4 | mm | Hole the insert is melted into, D3 | Same table |
| `boss_wall` | 2.0 | 1.6 to 3 | mm | Wall around the insert hole | The maker's minimum W is 1.6 mm; 2.0 mm is a proposed default |
| `pilot_d` | 2.5 | 2.3 to 2.8 | mm | Pilot for a screw threaded into plastic | Proposed default; tune it with a test print |
| `screw_len` | 10 | 8 to 12 | mm | Hole depths | ISO 4762 standard lengths |
| `tip_gap` | 0.5 | 0.3 to 1.5 | mm | Space below the screw tip | Proposed default |
| `boss_h` | 10 | 9 to 16 | mm | Boss height above the base | Proposed default |
| `lid_t` | 5 | 4.5 to 8 | mm | Lid thickness, which holds the counterbore | Proposed default |
| `base_t` | 3 | 2 to 5 | mm | Base thickness | Proposed default |
| `pitch` | 24 | 16 to 40 | mm | Distance between the bosses | Proposed default |
| `root_r` | 1 | 0.5 to 1.5 | mm | Fillet where each boss meets the base | Proposed default |

Derived parameters (not edited directly):

- `boss_od = insert_hole_d + 2*boss_wall`
- `cb_depth = 3.3 mm`, which is the M3 head height plus a 0.3 mm gap
- `screw_reach = screw_len - (lid_t - cb_depth)`
- `insert_hole_depth = max(insert_len + 0.5 mm, screw_reach + tip_gap)`
- `pilot_depth = screw_reach + tip_gap`
- `engagement = min(insert_len, screw_reach)`
- `plate_l`, `plate_w` and `z_top`

At the defaults, the screw reaches 8.3 mm below the lid and engages the full 5.7 mm of the insert.

The screws are SolidCraft standard parts with a fixed length. When you change `screw_len`, also resize them with `parts.resize`, or insert a new length.

## How it is built

`generate.py` writes `build.json`, so edit the generator rather than the script.

1. Add the parameters and the derived values above.
2. **Base:** a centre rectangle `plate_l` by `plate_w`, extruded `base_t`.
3. **Bosses:** two `boss_od` circles at `±pitch/2`, joined to the base over `boss_h`, with `root_r` fillets at the root.
4. **Insert Hole** and **Pilot Hole:** simple `solid.hole`s whose positions and depths are expressions, so they follow `pitch` and the screw stack.
5. **Lid:** a rectangle on the boss tops, extruded `lid_t`. Two `solid.hole`s with `clearance: "M3"`, `fit: "normal"`, `head: "ISO 4762"` and `head_gap: 0.3 mm` make the 3.4 mm holes and the 6.1 x 3.3 mm counterbores.
6. **M3 Insert:** a `insert_d` x `insert_len` cylinder with a 3 mm bore, its top flush with the boss.
7. **M3 Screw:** two `parts.insert` `socket_head_cap_screw` M3 x 10. Each is picked on its clearance bore wall, so a rigid joint seats it on its counterbore floor and it moves with the holes.
8. Print faces are set on the bottom of the base and the top of the lid.
9. `inspect.interference` excludes the two intended overlaps, the insert in its hole and the screw in its pilot. It reports 0 others.

Every sketch ends at 0 degrees of freedom.

## Hardware and sources

Part numbers, specs and supplier links are in the [hardware inventory](../../hardware/INVENTORY.md). Supplier STEP files are not in the repo: download them into `hardware/cad/` (see `python3 tools/hardware.py status`).

| Part (inventory id) | Qty | Role | Dimensions used | How it is modelled here |
| --- | --- | --- | --- | --- |
| `m3x5.7-heat-set-insert` (McMaster 94459A140, CNC Kitchen M3 Standard) | 1 | Melted into the left boss | D1 4.6, hole D3 4.0, L 5.7, min wall 1.6 mm from the [CNC Kitchen table](https://3djake.com/cnc-kitchen/threaded-inserts-m3-standard) | Drawing-based: plain D1 envelope with a 3 mm bore, no knurl or D2 lead |
| `m3x10-socket-head-screw` (McMaster 91292A113) | 2 | Clamp the lid | d 3, pitch 0.5, head 5.5 x 3, 2.5 mm hex | SolidCraft ISO 4762 standard part, dimensions match the supplier pages |

The library keeps SolidCraft's own standard parts and drawing-based envelopes so the repo stays shareable. To check against the exact supplier geometry, download the STEP and bring it in with `file.insert_step`.

## Check results

`python3 tools/check_entry.py --export library/screw-and-insert-bosses` passed with SolidCraft 0.67.1 on 2026-12-18. The walk took every parameter to its minimum, its maximum and back to its default. It found no feature errors, every sketch at 0 dof and every body closed.

| Check | Expected | Result |
| --- | --- | --- |
| Base at defaults | 2782.918 mm³, ±20 x ±8 x 0..13 | Pass |
| Lid at defaults | 2976.248 mm³, ±20 x ±8 x 13..18 | Pass |
| M3 Insert at defaults | 54.438 mm³ | Pass |
| Screw (Body1) at defaults | 134.177 mm³, seated 14.7..17.7, tip at 4.7 | Pass |
| Base, `pitch` = 30 | 3070.918 mm³, ±23 | Pass |
| Base, `lid_t` = 6 | 2800.393 mm³ (holes 1 mm shallower) | Pass |
| Lid, `lid_t` = 6 | 3598.09 mm³ | Pass |
| Interference | Only the 2 intended press fits | 0 unintended |

The expected base, lid and insert volumes are hand-computed from the formulas in `entry.json`. The screw volume comes from the reviewed build.

## Print test

Not printed yet.

## Known limits

- This entry is M3 only. For other sizes, change the insert table values and the `clearance` and `head` sizes in `generate.py`.
- The parameter walk moves one parameter at a time. Combining `base_t` 2 with `boss_h` 9 and `screw_len` 12 makes the insert hole break through the base.
- The pilot diameter depends on the material and printer. Check it with a test print.

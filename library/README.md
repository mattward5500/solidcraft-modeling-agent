# Reference library

Our own parametric reference models, built from scratch in SolidCraft. The agent searches [index.json](index.json) in Phase 0 and opens the entries that cover the interfaces it needs.

## Entry format

```
library/RL-001_fit_coupon/
  entry.json     parameters with ranges, frozen checks, hardware, sources, status
  build.json     command script that rebuilds the part from an empty design (the source)
  RL-001.json    SolidCraft design with its full timeline, plain JSON (generated)
  RL-001.step    geometry only, for other tools (generated)
  preview.png    iso view (generated)
  README.md      what it teaches, build steps, check and print-test results, known limits
```

Start an entry from [_template/](_template) with `tools/new_entry.py`. See [CONTRIBUTING.md](../CONTRIBUTING.md).

## Status

| Status | Meaning |
| --- | --- |
| `draft` | Being built. Not for reuse. |
| `validated_cad` | `tools/check_entry.py` passes: rebuilds, every parameter walked to both ends of its range, frozen checks pass. |
| `print_tested` | Also printed and measured. Results in the entry README. |

## Starter set

Fifteen entries, built in three waves. The fit coupon comes first so its measured clearances feed every clearance parameter after it.

| Wave | ID | Entry | Key parameters | Teaches | SolidCraft feature |
| --- | --- | --- | --- | --- | --- |
| 1 | RL-001 | Fit coupon (clearance ladder) | `clearance_start`, `clearance_step`, `step_count`, `peg_d` | Real printer clearances for every other entry | sketch, extrude, pattern |
| 1 | RL-003 | Shelled box with lid lip | `env_l`, `env_w`, `env_h`, `wall`, `corner_r`, `lip_h`, `lid_gap_per_side` | Split plane, lip and ledge from one section | `plastic.lip` |
| 1 | RL-004 | Heat-set insert boss | `insert_hole_d`, `insert_depth`, `boss_od`, `boss_h`, `root_fillet` | Boss sized from an insert datasheet | `plastic.boss` |
| 1 | RL-005 | Through-screw counterbore | `screw_d`, `head_d`, `head_h`, `cbore_clearance`, `engagement_len` | Screw seating, engagement, driver access | `solid.hole` with `head` |
| 1 | RL-006 | PCB standoff layout | `pcb_hole_pitch_x`, `pcb_hole_pitch_y`, `pcb_t`, `standoff_h`, `keepout_top`, `keepout_bottom` | Mounts and keep-outs from one board drawing | sketch, extrude, pattern |
| 2 | RL-007 | Cantilever snap fit | `beam_len`, `beam_t`, `hook_depth`, `lead_in_angle`, `return_angle`, `snap_gap` | Locate, retain and stop as separate features | `plastic.snap_fit` |
| 2 | RL-008 | Keyed peg and socket | `peg_d`, `peg_len`, `key_w`, `socket_clearance`, `lead_in_chamfer` | One-way alignment, separate from retention | sketch, extrude |
| 2 | RL-009 | Tongue and groove seam | `tongue_w`, `tongue_h`, `groove_clearance` | Aligning and hiding a shell split | sweep or extrude |
| 2 | RL-010 | Pin hinge with stops | `knuckle_count`, `pin_d`, `bore_clearance`, `open_angle_max` | Knuckles, bores and stops from one axis, revolute joint | joints |
| 2 | RL-012 | Ribs and gussets | `rib_t`, `rib_h`, `rib_pitch`, `root_fillet`, `wall` | Ribs on a load path, sized from wall thickness | sketch, extrude, pattern |
| 3 | RL-002 | Parametric revolved and lofted shell | `body_height`, `body_dia`, `profile_r1..r3`, `section_count`, `wall` | Rebuilding a freeform silhouette from driven sections | loft, revolve |
| 3 | RL-011 | Vent slot pattern | `slot_w`, `slot_len`, `slot_pitch`, `min_rib_w` | Patterning in a boundary, open area from geometry | `solid.cell_grid` |
| 3 | RL-013 | USB-C panel cutout | `cutout_w`, `cutout_h`, `plug_overmold_w`, `plug_overmold_h`, `panel_t` | Openings sized for the mating plug | sketch, extrude cut |
| 3 | RL-014 | Driver mount ring with gasket land | `driver_cutout_d`, `bolt_circle_d`, `bolt_count`, `gasket_w`, `flange_t` | Mounting a purchased driver from its datasheet | circular pattern |
| 3 | RL-015 | Knob on potentiometer shaft | `shaft_d`, `flat_depth`, `knob_bore_clearance`, `panel_t`, `nut_clearance` | D-shaft fit, panel nut and knob clearance | `solid.hole`, revolve |

Sizes come from the chosen hardware's datasheet when each entry is built. No values are fixed in this table.

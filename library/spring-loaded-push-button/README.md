# Spring-loaded push button

**Teaches:** sizing a spring pocket from a purchased spring's datasheet so the travel stop protects the spring. A Lee Spring LC 022B 05 S is installed 0.5 mm shorter than its free length, the housing's depth follows the travel, and the spring's length on the stop (12.2 mm less the travel) is checked against its solid height plus a margin over the whole travel range. Retention, the stop and the click are three separate features, each placed from the same travel parameter:
- **retention:** two snap hooks on flexing arms rest against the tops of windows in the housing walls;
- **stop:** the cap's underside lands on the flange's top;
- **click:** two more flexing arms carry bumps over ridges half way down.

The flexing arms are strips of the plunger's tube freed by slits, not separate cantilevers.

![preview](preview.png)

![exploded](exploded-preview.png)

| At rest (`press` 0) | Click (`press` 0.5) | On the stop (`press` 1) |
| --- | --- | --- |
| ![rest](poses/rest.png) | ![click](poses/click.png) | ![stop](poses/stop.png) |

Sections through the hooks. Status: `validated_cad` (builds, parameter walk and 13 frozen checks pass, every volume and box worked by hand, the three poses, the stop and the retention checked at four size settings). Not printed yet.

## Saved files

- `spring-loaded-push-button.json` and `build.json`: the native model and its build script, at rest.
- `poses/rest.json`, `poses/click.json`, `poses/stop.json`: the three checked poses as native models, each with its build script and a section view.
- `subassemblies/`: `housing` and `plunger` as editable designs with their build scripts; each carries the full parameter set.
- `generate.py` writes all the scripts.

## Subassemblies

| Subassembly | Parts | Interface |
| --- | --- | --- |
| `housing` | Housing | Flange on the panel; 10.4 mm square bore; spring pedestal and guide post; hook windows in the X walls; bump channels with detent ridges in the Y walls |
| `plunger` | Plunger | Cap; 10 mm square tube; spring guide post under the cap; slit-cut arms with the snap hooks (X) and detent bumps (Y) |

## Parts

| Part | Body | Process | Notes |
| --- | --- | --- | --- |
| Housing | `Housing` | PETG, printed | 18 mm square flange, 14 mm square body, 15.2 mm deep at 3 mm travel |
| Plunger | `Plunger` | PETG, printed | 13 mm square cap, 3 mm thick; 10 mm square tube, 1.6 mm wall |
| Spring | (not modelled) | Lee Spring LC 022B 05 S | Checked as a 4.57 mm OD, 3.45 mm ID tube between its seats |

## Location and retention (kept separate)

| Joint | Located by | Held by |
| --- | --- | --- |
| Plunger in the housing | Its tube in the bore, 0.2 mm each side | The two snap hooks against the windows' tops, under the spring's preload |
| Spring | The guide posts inside its coils, top and bottom | Its own preload between the pedestal and the cap |
| Travel | The cap's underside on the flange | (stop) |
| Housing in the panel | Its body in the panel's hole, the flange on the panel's top | Not modelled (see Known limits) |

## Spring check: the stop protects the spring

The spring at rest is 12.2 mm long (0.5 mm preload). On the stop it is 12.2 mm less the travel. Keeping 1.6 mm over its 4.78 mm solid height (80% of its full 7.92 mm deflection) allows up to 5.82 mm of travel, so the range stops at 5.5 mm.

| `travel` | Spring on the stop | Over solid height | Force at rest | Force on the stop |
| --- | --- | --- | --- | --- |
| 2.5 mm | 9.7 mm | 4.92 mm | 1.02 N | 6.15 N |
| 3 mm (default) | 9.2 mm | 4.42 mm | 1.02 N | 7.17 N |
| 5.5 mm | 6.7 mm | 1.92 mm | 1.02 N | 12.29 N (83% of the 14.82 N at solid) |

Forces are the datasheet's 2.049 N/mm times the deflection; not measured. Changing the travel moves the housing's floor, the tube's length, the windows, the channels and the ridges together. The flange (the panel datum), the bore and the arms' widths stay where they are.

## Pose check

At each pose a reference spring (4.57 mm OD, 3.45 mm ID, from the pedestal to the cap's underside) is added and `inspect.interference` checks everything.

| Pose | Parts clash | Spring clashes |
| --- | --- | --- |
| At rest (0) | none: the hooks touch the windows' tops | no |
| Click (0.5) | the bumps overlap the ridges by 0.25 mm³ each: the 0.3 mm the arms flex | no |
| On the stop (1) | none: the cap touches the flange | no |

Past the limits: pressed 5% past the stop, the cap overlaps the flange (8.41 mm³ at the defaults); pulled 5% above rest, the hooks overlap the windows' tops (0.6 mm³). The same holds at `travel` 2.5 and 5.5 mm with `cap_hw` 5.8 and 8 mm.

## Parameters

| Name | Default | Range | Unit | Source |
| --- | --- | --- | --- | --- |
| `travel` | 3 | 2.5 to 5.5 | mm | Plunger travel; the stop protects the spring up to 5.82 mm |
| `cap_hw` | 6.5 | 5.8 to 8 | mm | Cap half width; it must stay wider than the 5.2 mm bore |
| `press` | 0 | 0 to 1 | | 0, 0.5 and 1 are the checked poses |

## Print orientation

- **Housing:** upside down on the flange's top; the windows and channels print as vertical slots.
- **Plunger:** upside down on the cap's top, tube up. The hooks' flat tops are a 0.6 mm overhang.

## Assembly sequence

1. Drop the spring over the housing's guide post.
2. Line the plunger's bumps up with the channels and push it straight down. The hooks' lead-ins flex the X arms 0.4 mm until the hooks snap into their windows.
3. Push the housing up through the panel from behind. It sits on its flange.

## Hardware

| Part | Qty | Role |
| --- | --- | --- |
| `lee-spring-lc022b05s` | 1 | Return spring |

## Checks

`python3 tools/check_entry.py --export library/spring-loaded-push-button`: **PASS** with SolidCraft 0.67.1 on 2026-12-19. The build rebuilds, every parameter was walked to both ends of its range and back with no failing feature and every sketch at 0 dof, and 13 frozen checks pass (both parts at the defaults, at `travel` 2.5 and 5.5 mm, all-max on the stop and all-min at rest; the plunger at the click, on the stop and at `cap_hw` 8 mm). `inspect.interference` finds nothing between the parts at rest.

Every volume and box is worked by hand (hand.py: the square and round features layer by layer, plus the hooks', bumps' and ridges' prisms from their profiles' areas) and matches the build.

| Part | At rest (mm³) | Box (mm) |
| --- | --- | --- |
| Housing | 1662.36 | x and y -9 to 9, z -15.2 to 0 |
| Plunger | 1076.807 | x and y -6.5 to 6.5, z -9.7 to 6 |

## Sources and assumptions

- [Lee Spring LC 022B 05 S](https://www.leespring.com/product/compression-spring-lc022b05s-stainless-steel): OD 4.57 mm, hole 4.78 mm, rod 3.25 mm, wire 0.56 mm, free length 12.7 mm, rate 2.049 N/mm, solid height 4.78 mm at 14.82 N, squared and ground, stainless steel.
- The 1.6 mm margin over solid height (80% of full deflection) is this entry's design choice, not a Lee Spring rule.
- Clearances from [fit-test-coupon](../fit-test-coupon/); the snap hook pattern from [snap-fit-latch](../snap-fit-latch/). The housing, plunger, hooks, bumps, ridges and stop were designed for this entry and are original.
- **Untested:** the click's feel and force, the arms' flex (0.4 mm for the hooks on assembly, 0.3 mm for the bumps at each click), fatigue of the arms in PETG, and wear on the bumps and ridges.

## Known limits

- The click is checked at half travel only; between the poses the arms flex, which CAD does not show.
- The housing has no panel clip: glue it, or add snap tabs under the panel for a given panel thickness.
- The square cap and tube stop the plunger turning, but nothing seals the gap round the cap.
- Not printed yet.

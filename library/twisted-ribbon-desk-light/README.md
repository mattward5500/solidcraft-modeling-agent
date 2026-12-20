# Twisted ribbon desk light

**Teaches:** bending, tapering and twisting one body with a loft through changing sections, and making a removable part follow the twist. The arm is a single ribbon lofted through twelve elliptical sections of different width and thickness, held square to a spine of a riser line, a 90° arc and a head line. The head's sections turn in step, so the head twists by `twist` from its start to its tip. Under the head, a T-slot holds an LED strip and a printed translucent diffuser. Also shows:
- a slot and a sliding part swept along a straight line with one twist rate, so the slot is a helicoid and the diffuser leaves it by a screw motion (slide along the head while turning at the twist rate), at any twist;
- checking that insertion path by stepping the screw motion with `inspect.clearance`, with a slide-only control that must clash;
- an untwisted 5 mm wire bore swept up the riser and round the bend inside the ribbon;
- keeping the twist off the riser, so the base, its socket and the tenon's insert holes never move.

![preview](preview.png)

![exploded](exploded-preview.png)

| Before: 45° twist | After: 90° twist | 90°, diffuser half out |
| --- | --- | --- |
| ![before](twist-test/before.png) | ![after](twist-test/after.png) | ![half out](twist-test/after-diffuser-half-out.png) |

Status: `validated_cad` (builds, parameter walk and 16 frozen checks pass; the Base, Diffuser and LED Strip are worked by hand, the ribbon from a reviewed build; the screw path, wire path and mounts are checked at 0°, 45° and 90°). Not printed yet. **Light output, heat, the diffuser's retention and the base's stability are untested.**

## Saved files

- `twisted-ribbon-desk-light.json` and `build.json`: the native model and its build script.
- `exploded-build.json`: the ribbon lifted off the base, the diffuser screwed out of the tip and dropped, the strip dropped.
- `subassemblies/`: `base`, `ribbon` (Back and LED Strip) and `diffuser` as build scripts; each carries the full parameter set.
- `twist-test/`: before (45°), after (90°) and after with the diffuser half out, as build scripts and images.
- `generate.py` writes the scripts (edit it, not them); `hand.py` works the hand checks.

## Layout

Z up from the base's bottom face; the spine lies in the XZ plane. The riser stands at x = −55, from the base's top (z 16) to z 186; the bend turns from +Z to +X on a 50 mm radius; the head runs along +X at z 236 from x −5 to the tip at x 145. Each section's frame has u along +Y (the ribbon's width) and v outward from the bend (−X on the riser, +Z on the head). The lit face is −v: it faces the desk under the head when the twist is 0.

## How it is built

1. **Spine** (0 dof): riser line, a clockwise arc about (`x_r` + `R_b`, `z1`), head line to `x_tip`.
2. **Section Foot, Waist, Riser Top** on the riser, **Section Bend 30 and 60** on the arc, **Section Head Start** and **Section Head 1 to 6** along the head: each a `sketch.ellipse` on a plane square to the spine, its origin an expression of the spine's parameters. The riser waist is narrower than the foot and the riser's top, and the bend sections blend from the riser's top to the head's start. Head sections taper from `w2` × `t2` to `w3` × `t3` and turn by `twist` × k/6 about their centre.
3. **Ribbon Loft**: `solid.loft` through the twelve sections with `centerline` the spine, so the sections between stay square to it. The ribbon's outside is one smooth face from the foot to the tip.
4. **Tenon** (24 × 10 × 10 mm under the foot) joined; **Insert Hole Cut**: two 4.0 × 8 mm holes for M3 inserts at y ±7.
5. **Wire Bore**: a 5 mm circle swept along a copy of the spine from the tenon's bottom to 2 mm past the slot's closed end.
6. **Diffuser Slot**: the T profile (mouth 11, groove 14 × 1.8, seat 10.8 × 3.2) swept along the head line from `e_end` past the tip, `twist` × (length ÷ `L_h`), drawn already turned by `twist` × `e_end` ÷ `L_h`, so its rate matches the head's sections.
7. **LED Strip** and **Diffuser Sweep**: the strip's 10 × 3 envelope and the diffuser's T section, swept the same way. **Diffuser Screw Path** moves the diffuser by `dif_out` × (`L_h` + 2) along the head while turning it by the same amount times `twist` ÷ `L_h`.
8. **Base**: 160 × 100 × 16 mm block with 20 mm corners, the 24.4 × 10.4 × 10 socket, two counterbored M3 holes, a 6 mm cable hole and a 5 × 5 mm groove to the back edge.

## Parts

| Part | Body | Process | Notes |
| --- | --- | --- | --- |
| Back (the ribbon) | `Back` | PETG, printed | 40 × 16 mm at the foot, 30 × 10 at the waist, 26 × 12 at the tip; tenon, insert holes, wire bore, T-slot |
| Diffuser | `Diffuser` | Natural (translucent) PETG, printed | T section 10.6 × 2.3 stem and 13.6 × 1.4 flange, 145.7 mm long, twisted with the head |
| Base | `Base` | PETG or PLA, printed | 160 × 100 × 16 mm |
| LED strip | `LED Strip` | Adafruit 2541, bought | Sleeve removed, 10 mm wide; drawn as a 10 × 3 mm envelope 145 mm long |
| Screws, inserts | (not drawn) | bought | Two M3 × 10 socket head, two M3 × 5.7 heat-set inserts |

## Location and retention (kept separate)

| Joint | Located by | Held by |
| --- | --- | --- |
| Ribbon to base | The tenon in the socket, 0.2 mm a side; the foot on the base's top | Two M3 × 10 from under the base into inserts in the tenon (5.7 mm insert, the screw reaches 7.2 mm into the tenon, 0.8 mm short of the hole's bottom) |
| Diffuser to ribbon | Its flange in the slot's groove and its stem in the mouth, 0.2 mm all round | The T section, in every direction but the screw path; along that path, friction only (see Known limits) |
| LED strip | The slot's roof, between the seat's walls (0.4 mm a side) | Its own adhesive backing |
| Cable | The bore, the socket floor's hole and the base's groove | Nothing; it lies in the groove |

## Twist test: what moves and what stays

`twist` 45° before, 90° after, and 0° as a third case. Measured with `inspect.clearance`, `model.faces` and `document.inspect` (fit script in the work notes):

| Check | 0° | 45° | 90° |
| --- | --- | --- | --- |
| Diffuser screwed out, `dif_out` 0 to 1 | Clear at 11 positions | Clear at 21 positions | Clear at 21 positions |
| Closest approach, diffuser to the ribbon | 0.200 mm | 0.200 mm | 0.199 mm |
| Diffuser to the LED strip | 0.400 mm | 0.400 mm | 0.399 mm |
| Control: slide out 15 mm without turning | (the same as the screw path) | Clashes, 121.6 mm³ | Clashes |
| 3.5 mm cable in the wire bore | 0.75 mm clear of the ribbon, 1.25 of the base, 0.3 of the diffuser | The same | The same |
| Insert holes in the tenon | r 2.0 at (−55, ±7), from z 6 | The same | The same |
| Base (socket, holes, groove) | 247007.207 mm³ | The same | The same |
| Ribbon wall, ball thickness away from edges | 2.44 mm thinnest sampled | 2.47 mm | 2.30 mm |
| Tightest curve on the ribbon's outside | 1.60 mm | 1.60 mm | 1.60 mm |

**Moves:** the head's sections and the slot, diffuser and strip, which turn together. The screw path's turn per millimetre follows `twist` ÷ `L_h`.

**Stays:** the base, the socket, the tenon and its insert holes, and the foot section, exactly. The wire bore is round and follows the untwisted spine, so it is the same at every twist; the 3.5 mm cable drawn in it touches nothing but the strip's end, where its leads are soldered.

The riser and bend are not twisted, but the ribbon is one loft, and a loft blends all its sections together: going from 0° to 90° changes the riser below z 180 by 6.7 mm³ in 45327 (0.015%) and the bend by 18 mm³ (0.08%), with no change to the foot section, the tenon or the holes. Splitting the loft at the head's start would stop that, at the cost of a seam between the bend and the head.

The thickness analysis samples about 70 points over the ribbon's faces, so it can miss a smaller spot between them. The tightest curve, 1.6 mm, is the ribbon's own edge where the riser is thinnest (an ellipse 30 × 10 mm has a 1.67 mm radius at its ends); it does not change with the twist.

## Parameters

| Name | Default | Range | Unit | Source |
| --- | --- | --- | --- | --- |
| `twist` | 45 | 0 to 90 | deg | Twist test runs 0, 45 and 90 |
| `dif_out` | 0 | 0 to 1 | | Screw path checked at 11 to 21 positions |
| `L_r` | 170 | 140 to 200 | mm | Riser length |
| `R_b` | 50 | 40 to 70 | mm | Bend radius |
| `L_h` | 150 | 120 to 180 | mm | Head length; 8 LED segments (136 mm) fit 150 |
| `w0`, `t0` | 40, 16 | 36 to 44, 14 to 18 | mm | Foot |
| `w_m`, `t_m` | 30, 10 | 28 to 34, 9 to 12 | mm | Waist; 2 mm walls round the bore at 9 |
| `w1`, `t1` | 32, 11 | 30 to 36, 10 to 13 | mm | Top of the riser |
| `w2`, `t2` | 32, 13 | 30 to 36, 12.5 to 15 | mm | Head's start |
| `w3`, `t3` | 26, 12 | 25 to 30, 12 to 14 | mm | Tip; above the 14 mm groove, 2 mm under it |

Fixed: base 160 × 100 × 16 mm with 20 mm corners; riser at x −55; tenon 24 × 10 × 10 with 0.2 mm socket gap; M3 parts from the inventory (4.0 mm insert hole 8 deep, 3.4 mm clearance, 6 × 3.2 counterbore); 5 mm bore; strip 10 × 3; slot closed end 4 mm.

## Print orientation

- **Back:** standing on the tenon's bottom face, with tree supports under the bend and the head. The slot opens downward at 0° twist and sideways as the head turns, so supports reach into the slot; clean them out, or print the head on its side. Untested.
- **Diffuser:** standing on its tip end in translucent PETG, with a brim: its faces are helicoids, so it has no flat side. Untested.
- **Base:** on its bottom face.

## Assembly order

1. Heat-set the two M3 inserts into the tenon's bottom face.
2. Cut the LED strip to 8 segments (136 mm), peel off its sleeve, and solder three leads to its input end.
3. Feed the leads into the slot's closed end and down the bore until they come out of the tenon's bottom.
4. Stick the strip to the slot's roof, input end against the closed end.
5. Screw the diffuser in from the tip: push it in while turning it with the head's twist, until it reaches the closed end.
6. Pass the leads through the base's socket hole, seat the tenon in the socket, and screw the base on from underneath with two M3 × 10.
7. Lay the cable in the groove to the base's back edge.

To take the diffuser out, turn and pull it from the tip along the same path. The strip and the cable don't move.

## Hardware

| Part | Qty | Role |
| --- | --- | --- |
| `adafruit-2541-neopixel-strip-60` | 1 | LED strip, 8 segments (new to the inventory with this entry) |
| `m3x10-socket-head-screw` | 2 | Base to the tenon |
| `m3x5.7-heat-set-insert` | 2 | In the tenon |

M3 is the size for this joint: it closes printed structure and holds the arm's weight and leverage. Not in the inventory: three 24 AWG leads or a 4 mm cable, and a 5 V supply (eight segments draw up to 0.48 A at full white, by the product page's 60 mA a segment).

## Checks

`python3 tools/check_entry.py --export library/twisted-ribbon-desk-light` passed with SolidCraft 0.67.1 on 2026-12-20. It rebuilds the model, walks every parameter to both ends of its range and back with no failing feature and every sketch at 0 dof, and runs 16 frozen checks: every body at the defaults, at 0° and at 90°, the diffuser screwed out, and every parameter at its maximum and its minimum. `inspect.interference` finds nothing between parts at the defaults.

| Body | How it was worked |
| --- | --- |
| Base | Hand (`hand.py`): block less corners, socket, counterbores, holes and groove, 247007.207 mm³ |
| Diffuser | Hand: 43.42 mm² × its length (145.7 mm at the defaults, 175.7 and 115.7 at the ends of `L_h`); at 0° its box too |
| LED Strip | Hand: 30 mm² × its length (145 mm at the defaults); at 0° its box too |
| Back | Reviewed build; the tenon's box by hand |

A profile swept along a straight line with a twist has its full area in every plane square to the line, so its volume is area × length whatever the twist: the build matches that to 0.001 mm³ at 0°, 45° and 90°.

## Print test

Not printed yet.

## Known limits

- **Diffuser retention:** nothing but friction holds the diffuser along its screw path. Untested; a drop of removable adhesive at the tip, or a cap, may be needed.
- **Strip thickness:** the bare strip's thickness isn't on the product page; the 3 mm envelope is assumed. Measure a strip before printing.
- **Light and heat:** no light output, colour or diffusion is claimed, and the strip's heat at full white in a closed slot is unchecked.
- **Stability:** the head reaches 65 mm past the base's front edge; whether the base keeps the light upright is untested.
- **One loft:** the twist changes the riser by 0.015% (see the twist test). The foot, tenon, holes and base do not change.
- **Edge picks:** the base's corner rounds use fixed picks, so the base size is fixed.
- Printing the Back and the Diffuser needs supports or care (see Print orientation).

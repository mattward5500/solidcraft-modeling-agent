# Soft-square-to-round lamp diffuser

**Teaches:** blending two unlike profiles without a kink. A printed pendant diffuser's rounded-square opening blends into a circular mounting collar. The same parameters build it twice: the **Diffuser** (curvature continuous, G2, the part to print) and the **Diffuser Tangent** study beside it (tangent only, G1), so the two kinds of transition can be compared by measurement. The collar's circle is drawn as eight arcs whose joints sit at the same angles as the opening's eight joints, so the loft pairs them and its seams run straight. G2 corners are degree-5 Bezier corners on expressions, so every sketch stays at 0 dof.

![preview](preview.png)

![exploded](exploded-preview.png)

Status: `validated_cad` (builds, parameter walk and 23 frozen checks pass; the opening test passes at 10 settings, with the collar and rim matching hand values exactly). Not printed yet.

## Saved files

- `soft-square-to-round-lamp-diffuser.json` and `build.json`: the native model and its build script. `exploded-build.json`: the exploded view.
- `subassemblies/`: `diffuser`, `tangent-study` and `plate` as build scripts.
- `opening-test/`: the before and after scripts and pictures (driver paths in red, with an interference check) and the zebra scripts and pictures.
- `generate.py` writes every script; `hand.py` works the hand values; `fit.py` runs the opening test.

## Parts

| Part | Body | Process | Notes |
| --- | --- | --- | --- |
| Diffuser | `Diffuser` | Translucent PETG or PLA, printed | G2 everywhere: Bezier corners and loft continuity g2 at both ends. 130 mm opening, 128 mm tall at the defaults |
| Tangent study | `Diffuser Tangent` | Study body, 220 mm along X | G1: arc corners of radius `corner_s` and loft continuity g1. Same sizes |
| Mounting Plate | `Mounting Plate` | PETG, printed | 84 mm across, 8 mm thick, 41 mm hole over the lampholder's shade thread; three M3 inserts in its underside |
| Screws | `Flange Screw 1` to `3` | M3 x 8 socket head | Up through the flange into the plate's inserts |
| Lampholder thread | `Ref Lampholder Thread` | Reference | 40 mm, the 40 x 2.5 shade thread. Its length is assumed |
| Shade ring | `Ref Shade Ring` | Reference | 55 mm across, 15 mm tall, on the thread under the plate |

Each diffuser has a straight collar 84 mm across and 12 mm tall with a 3 mm inward flange at the top (63 mm hole), the lofted transition, and a 6 mm straight rim at the opening. The inside is the same construction moved in by `wall` and cut away. World: Z up, Z = 0 the flange's top face, where the Diffuser meets the plate. The lamp hangs below.

## How it is built

1. Parameters: four driving ones, fixed constants and derived values (`phi`, the angle of the opening's side-to-corner joints from the axes, is `atan((open_w/2 - corner_s)/(open_w/2))`).
2. **Collar** sketch at `z_c` = -`collar_h`: eight `sketch.arc.three_point` arcs of radius `Rc`, joints at ±`phi` from each axis, every point an expression.
3. **Opening** sketch at `z_o` = -(`collar_h` + `trans_h`): four lines and four corners. G2: a degree-5 `sketch.spline.control_point` per corner whose first three and last three control points lie on the two sides (at 0, 0.3 and 0.62 of `corner_s` from the side's end), so its curvature is zero where it meets each side. G1: a three-point arc of radius `corner_s`.
4. Extrude the collar up to Z = 0, `solid.loft` collar to opening with `continuity` [g2, g2] (or [g1, g1]), extrude the rim down `rim_h`. Loft continuity is set against the straight extrusion of each end section, which is exactly the collar's and the rim's walls.
5. Repeat at the inside sizes (`Rc - wall`, `open_w/2 - wall`, `corner_s - wall`, its own joint angle), up to the flange's underside and 1 mm past the rim, and cut it away. Cut the 63 mm flange hole and three 3.4 mm screw holes on a 36 mm radius at 90°, 210° and 330°.
6. The tangent study is built first the same way and moved `study_dx` along X.
7. Mounting Plate: a cylinder with the 41 mm hole and three 4.0 mm insert holes 6.5 mm deep from its underside. Three M3 x 8 screws as SolidCraft standard parts.

## Assembly order

1. Press the three M3 x 5.7 inserts into the Mounting Plate's underside.
2. Pass the lampholder's threaded skirt down through the plate's 41 mm hole and screw the shade ring up under it to clamp the plate against the holder's flange.
3. Screw in the bulb.
4. Offer the Diffuser up over the bulb and shade ring: its 63 mm flange hole clears the 60 mm bulb and the 55 mm ring. Line the flange holes up with the inserts.
5. Drive the three M3 x 8 screws up through the flange with a 2.5 mm hex key from below, through the opening. Each driver path (a 6 mm cylinder straight down from each screw head past the rim) is clear of the Diffuser at every test setting.

Changing the bulb means taking the Diffuser off (steps 5 and 4), unless a hand fits through the opening; that was not checked.

## Opening test: what moves and what stays fixed

`fit.py` set `open_w` and `corner_s` alone and together: the defaults, `open_w` 100 and 160, `corner_s` 10 and 40, all four corners of the two ranges, and the "after" setting of 150 and 35 mm. At each it cut probes out of both diffusers: the collar region (z -11.5 to 0) and a 5.5 mm slab of the rim (`z_o` - 5.75 to `z_o` - 0.25).

| Check | Result at all 10 settings |
| --- | --- |
| Collar region, both versions | 10712.454 mm³ every time; `hand.py`: flange annulus less three holes plus the collar wall = 3409.88π = 10712.454 mm³ |
| Mounting Plate | 33527.077 mm³ every time (hand: 10672π) |
| Flange holes, screws, plate | Built from fixed constants only; screw boxes unchanged |
| Rim slab | Matches `hand.py` to 0.001 mm³ in every case, for both versions (G1: (2h)² - (4-π)r²; G2: Green's theorem over the Bezier outline, exact with 10-point Gauss-Legendre). Defaults: G2 4229.392 mm³, G1 4154.067 mm³ |
| Opening | Box ±`open_w`/2 exactly (the straight rim sides) |
| Interference | None between any bodies or the three driver paths |
| Thinnest wall | 1.600 mm on both diffusers (`inspect.thickness`), so the G2 inside, which is not an exact offset at the corners, nowhere thins below `wall` |
| Failing features | None |

`corner_s` changes only the corners, and `open_w` only the sides' length: at `open_w` 130 the rim slab goes from 4409.323 mm³ (`corner_s` 10) to 4049.461 mm³ (40), and at `corner_s` 25 from 3173.392 mm³ (`open_w` 100) to 5285.392 mm³ (160).

## Seams, measured

`inspect.continuity` on every edge of both diffusers at every test setting, with the curvature tolerance tightened from the default 0.01 to 0.0005 per mm (the default calls a 0.009 per mm jump "smooth"). Max over the 10 settings:

| Seam | Diffuser (G2) | Diffuser Tangent (G1) |
| --- | --- | --- |
| Collar to transition (z = -12) | Gap and angle 0, curvature jump 0: G2 or better | Angle 0, curvature jump 0.0059 to 0.0239 per mm (0.0171 at defaults): G1 |
| Transition to rim (z = `z_o`) | Curvature jump 0: G2 or better | Curvature jump 0.0060 to 0.100 per mm (0.0427 at defaults): G1 |
| Rim, side to corner | Curvature jump 0: G2 | Jump 1/`corner_s` or 1/(`corner_s` - `wall`): G1 |
| Inside the transition, between loft faces (vertical) | Angle ≤ 0.21°, curvature jump 0.00013 to 0.0061 per mm (0.0011 at defaults): G1 at 0.0005 per mm, G2 only at `corner_s` 40 | Angle ≤ 0.24°, jump 0.026 to 0.142 per mm (0.0429 at defaults): G1 |

So the G2 version is curvature continuous at both ends and around the rim, and its loft-face seams carry 40 times less curvature jump than the tangent study's at the defaults, but they are not exactly G2: the loft's skinning between eight-curve sections leaves a small jump, largest with the sharpest corners. A single-face loft (both sections one closed curve) would remove those seams; it is not done here.

## Zebra pictures (visual only)

`opening-test/zebra-before.png` (defaults) and `zebra-after.png` (`open_w` 150, `corner_s` 35), both diffusers labelled, drawn with `inspect.zebra` at 20 stripes through Mesa's llvmpipe software renderer (the CPU rasterizer draws no surface analysis). These are pictures only: the measured verdicts are the table above.

![zebra before](opening-test/zebra-before.png)

![zebra after](opening-test/zebra-after.png)

## Parameters

| Name | Default | Range | Unit | Drives | Source |
| --- | --- | --- | --- | --- | --- |
| `open_w` | 130 | 100 to 160 | mm | Opening width across the flats, outside | Proposed default |
| `corner_s` | 25 | 10 to 40 | mm | Corner softness: how far each corner curve runs along the sides (the arc radius on the study) | Proposed default |
| `trans_h` | 110 | 90 to 140 | mm | Transition height | Proposed default |
| `wall` | 1.6 | 1.2 to 2.4 | mm | Wall | Proposed default (four 0.4 mm perimeters) |

Fixed constants: collar `Rc` 42, `collar_h` 12, `flange_t` 3, `flange_id` 63, `rim_h` 6, `bolt_r` 36, `plate_t` 8, `plate_hole` 41, `thread_d` 40, `ring_d` 55, `ring_h` 15, `ins_hole` 4.0, `ins_len` 5.7, `clear_d` 3.4 mm; Bezier shares `f1` 0.3 and `f2` 0.62; `study_dx` 220 mm.

## Print orientation

- **Diffuser and study:** on the flange's top face (print face set), opening up. The walls flare outward as they rise. `inspect.overhang.report` from that face, steepest wall from vertical:

| Setting | Diffuser (G2) | Diffuser Tangent (G1) |
| --- | --- | --- |
| Defaults | 42.3° | 29.1° |
| `open_w` 100 / 160 | 22.2° / 57.3° | 14.1° / 41.8° |
| `corner_s` 10 / 40 | 46.6° / 37.6° | 33.1° / 25.0° |
| 150 / 35 ("after") | 50.3° | 35.4° |
| 160 / 10 | 60.4° | 45.0° |

  The G2 version is steeper because its corners reach further out on the diagonal. The report could not measure 4 of the Diffuser's trimmed faces (8 at `corner_s` 10), so its figures are the steepest of the faces it could measure. Above about 45°, print with supports, use a longer `trans_h`, or print the study instead.
- **Mounting Plate:** on its top face, insert holes up.

## Checks

`python3 tools/check_entry.py --export library/soft-square-to-round-lamp-diffuser`: **PASS** with SolidCraft 0.67.1 on 2026-12-20, with no failing feature, every sketch at 0 dof and every body closed. The walk takes every parameter to both ends of its range and back. The 23 frozen checks cover both diffusers at the defaults, `open_w` 100 and 160, `corner_s` 10 and 40, 150/35, `trans_h` 90 and 140 and `wall` 1.2 and 2.4 (volumes from the reviewed build, boxes by hand), the Mounting Plate at the defaults and at 160/10 (by hand), and one screw.

## Hardware and sources

- 3 × M3 x 8 socket head screws (`m3x8-socket-head-screw`) and 3 × M3 x 5.7 heat-set inserts (`m3x5.7-heat-set-insert`): a printed-to-printed joint, so M3.
- E27 lampholder, type 64601 (`e27-lampholder-40x2.5-shade-thread`): catalogue sheet ([PDF](https://res.cloudinary.com/sonepar-fr/raw/upload/s--05GAZsFa--/v1/documents/1106/0184.pdf)): "External thread 40x2.5 IEC 60399, with flange". The sheet names no maker; its type and reference numbers are Vossloh-Schwabe's E27 series.
- Shade ring (`e27-shade-ring-55`): Vimar 02109 ([PDF](https://www.vimar.com/en/int/catalog/product/download-pdf/code/02109?type=.pdf)): diameter 55 mm, height 15 mm.
- Bulb (`a60-e27-led-bulb`): Philips CorePro LEDbulb ND 7.5-60W A60 E27 940, Signify 929003543502 ([leaflet](https://www.signify.com/api/assets/v1/file/Signify/content/929003543502_EU.en_AA.PROF.FP/Localized_commercial_leaflet_929003543502_en_AA.pdf)): D 60 mm, C 107 mm.
- **Assumed:** the lampholder's thread length and flange (neither sheet gives them; the reference thread runs from the ring's foot to 3 mm above the plate), and that the 15 mm ring leaves enough thread to clamp an 8 mm plate. The bulb is not modelled, because its seating depth isn't on either sheet; the 128 mm diffuser is longer than the bulb's 107 mm, but whether the bulb's tip stays inside depends on that depth.
- The diffuser's form, the corner shape and the plate are original to this entry.

## Known limits and what is untested

- Not printed. Untested: light spread and hot spots through a 1.6 mm wall, the lamp's heat at the collar (use an LED bulb; PETG or PLA near an incandescent lamp is not checked), the plate's clamp on a real lampholder, and printability of walls past 45°.
- The loft-face seams inside the G2 transition are G1 with a small curvature jump (table above), not exact G2.
- The G2 inside is not an exact offset of the outside at the corners: the measured thinnest wall is still `wall`, but the thickest was not reported.
- Fixed collar: an 84 mm collar suits openings from 100 mm. Smaller openings would need a smaller collar and plate.

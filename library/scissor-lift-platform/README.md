# Scissor lift platform

**Teaches:** driving a scissor's height through its span. Links of length `L` at angle `th` put the sliding pivots at `L cos th` and the top pivots `L sin th` above the bottom ones, so one angle places every part. `ht` (0 to 1) takes `th` from 15 to 55 degrees, and the slots in the Base and the Platform are derived as long as the stroke `L (cos 15 - cos 55)` plus the slider and 1 mm at each end, so they cover the full stroke at every `L`. Turning the Knob turns an M5 rod in a nut captive in the Base Slider, which moves the bottom sliding pivots; the Top Slider follows in its own slot. Also shows:
- two link planes a side, 0.5 mm apart, with each fixed ear and slider borrowing the other link's plane at the end that link never reaches;
- every pivot one M3 x 10 through a link into an M3 insert.

![preview](preview.png)

![exploded](exploded-preview.png)

Status: `validated_cad` (builds, parameter walk and 81 frozen checks pass, every volume and box worked by hand, the fit checked with reference screws, rod and nuts at the lowest and highest positions for 80, 120 and 160 mm links). Not printed yet. **Load and stability are untested.**

## Saved files

- `scissor-lift-platform.json` and `build.json`: the native model and its build script, assembled.
- `exploded-build.json`: the Platform lifted 60 mm, the Top Slider 35 mm, each side's links pulled out 40 mm and the Knob 30 mm.
- `poses/`: front views at the lowest and highest positions (120 mm links).
- `subassemblies/`: `base` (Base, Base Slider, Knob), `platform` (Platform, Top Slider) and `links` (the four links) as build scripts; each carries the full parameter set.

## Subassemblies

| Subassembly | Parts | Interface |
| --- | --- | --- |
| `base` | Base, Base Slider, Knob | Two ears with inserts at X 0 for Link A; the slider's end inserts for Link B; the M5 rod through the end block |
| `platform` | Platform, Top Slider | Two ears with inserts at X 0 for Link B; the slider's end inserts for Link A; four payload inserts |
| `links` | Link A1, Link A2, Link B1, Link B2 | 12 x 6 mm capsules, `L` between end holes; Link A has an M3 insert at its middle |

## Parts

| Part | Body | Process | Notes |
| --- | --- | --- | --- |
| Base | `Base` | PETG, printed | 6 mm plate, 90 mm wide, ears, end block |
| Base Slider | `Base Slider` | PETG, printed | 16 x 66 x 14 mm with a 10 mm tongue and a drop-in M5 nut pocket |
| Platform | `Platform` | PETG, printed | 6 mm plate, 90 mm wide, ears below |
| Top Slider | `Top Slider` | PETG, printed | 16 x 53 x 14 mm with a 10 mm tongue |
| Link A1, A2 | `Link A1`, `Link A2` | PETG, printed | Inner links: Base ear to Top Slider |
| Link B1, B2 | `Link B1`, `Link B2` | PETG, printed | Outer links: Base Slider to Platform ear |
| Knob | `Knob` | PETG, printed | 24 x 12 mm with a hex pocket for an M5 nut |

## Location and retention (kept separate)

| Joint | Located by | Held by |
| --- | --- | --- |
| Each pivot | An M3 x 10 through the link's 3.4 mm hole (`piv_c`) | The screw in an M3 insert in the ear, slider or Link A, snug, not tight |
| Sliders | Their 10 mm tongues in the slots (`tg_c`); their flat faces on the plates | The links |
| Rod | The end block's 5.5 mm hole and the slider's nut | The jam nut inside the block and the Knob's nut outside |
| Slider nut | A drop-in pocket, flats against its walls | The pocket (it cannot turn) |

## Link length test: what follows and what stays

`L` sets the links, the span, the height, the slots, the plates' length, the end block's place and the rod's length. The link section (12 x 6 mm), the planes they run in, the pivots' height above the Base and the sliders stay the same.

| `L` | Pivots apart, lowest | Pivots apart, highest | Stroke | Slot length | Knob turns, full stroke | Rod | Clash at either end |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 80 | 20.71 mm | 65.53 mm | 31.39 mm | 49.39 mm | 39.2 | 78.9 mm | none |
| 120 (default) | 31.06 mm | 98.30 mm | 47.08 mm | 65.08 mm | 58.9 | 94.6 mm | none |
| 160 | 41.41 mm | 131.06 mm | 62.78 mm | 80.78 mm | 78.5 | 110.3 mm | none |

The Platform's top is that gap plus 28 mm above the table (48.71 to 93.53 mm at 80 mm, 59.06 to 126.30 mm at 120 mm, 69.41 to 159.06 mm at 160 mm). Reference bodies were added for the ten M3 x 10 (shank and head), the M5 rod and its three nuts (8 mm across flats), and `inspect.clearance` run at the lowest and highest positions for each `L`: no printed part overlaps another or the hardware; each link sits 0.5 mm from its neighbours along Y; each screw clears its link by `piv_c`/2; the sliders' tongues stop 3 mm short of the slots' ends. The only overlaps are the rod in its nuts (threads).

| Lowest | Highest |
| --- | --- |
| ![lowest](poses/lowest.png) | ![highest](poses/highest.png) |

## Parameters

| Name | Default | Range | Unit | Source |
| --- | --- | --- | --- | --- |
| `L` | 120 | 80 to 160 | mm | Link length test |
| `ht` | 0.5 | 0 to 1 | | Lowest (15 deg) and highest (55 deg) positions checked |
| `piv_c` | 0.4 | 0.2 to 0.6 | mm | fit-test-coupon running fit; 3.4 mm is ISO 273 medium clearance |
| `tg_c` | 0.3 | 0.2 to 0.6 | mm | fit-test-coupon sliding fit |

## Print orientation

- **Base:** underside down. **Platform:** top face down, the ears rising.
- **Base Slider:** top face down, the tongue up. **Top Slider:** underside down, the tongue up.
- **Links:** flat. **Knob:** inner face down, the nut pocket open upward.

## Assembly sequence

1. Heat-set M3 x 5.7 inserts in the four ears, the four sliders' ends and each Link A's middle; four M3 x 3.4 inserts in the Platform's top.
2. Pin Link A1 and Link B1 together at their middles with an M3 x 10 through Link B; the same for A2 and B2.
3. Drop an M5 nut in the Base Slider's pocket and set the slider's tongue in the Base's slot.
4. Run the M5 rod through the end block, a jam nut and the slider's nut; fix the Knob's nut on its outer end, the Knob over it, and snug the jam nut against the block.
5. Pin each pair's Link A to the Base's ear and Link B to the Base Slider; set the Top Slider in the Platform's slot and pin Link A to it and Link B to the Platform's ear.
6. Snug every pivot screw just short of binding.

## Hardware

| Part | Qty | Role |
| --- | --- | --- |
| `m3x10-socket-head-screw` | 10 | Pivots |
| `m3x5.7-heat-set-insert` | 10 | Ears, sliders' ends, Link A's middles |
| `m3x3.4-heat-set-insert-short` | 4 | Payload |
| `m5-threaded-rod` | 1 | Lead screw, cut to length (new in the inventory) |
| `m5-hex-nut` | 3 | Slider, jam nut, Knob (new in the inventory) |

## Checks

`python3 tools/check_entry.py --export library/scissor-lift-platform`: **PASS** with SolidCraft 0.67.1 on 2026-12-20. The build rebuilds, every parameter was walked to both ends of its range and back with no failing feature and every sketch at 0 dof, and 81 frozen checks pass (all nine parts at the defaults, at the lowest and highest positions for 80, 120 and 160 mm links, all-max and all-min). `inspect.interference` finds nothing between the parts.

Every volume and box is worked by hand (hand.py): blocks less slots, pockets and holes; each link a capsule (`L` x 12 mm plus a 12 mm circle) less its holes; each part's place from `L` and the links' angle.

## Sources and assumptions

- M5 rod: [McMaster-Carr 99055A115](https://www.mcmaster.com/99055A115/), M5 x 0.8, class 8.8 steel, DIN 975.
- M5 nut: [Zoro M51080.050.0001](https://www.zoro.com/zoro-select-hex-nut-m5-080-a2-stainless-steel-not-graded-plain-4-mm-ht-50-pk-m510800500001/i/G5337832/), 8 mm across flats, 4 mm high, DIN 934.
- M3 screws and inserts (standard and short) from hardware/INVENTORY.md; fits from fit-test-coupon.
- **Assumed:** 12 x 6 mm links, 15 and 55 degrees as the lowest and highest angles, 0.5 mm gaps between neighbours along Y, 6 mm plates; the sliders, ears and end block are original.

## Known limits

- **Untested:** load (the links in bending, the inserts in shear), stability (side sway and tilt at full height), the pivots' play once snug, the rod's friction against the end block.
- The pivots run on the screws' threads; a shoulder screw would wear better.
- Not printed yet.

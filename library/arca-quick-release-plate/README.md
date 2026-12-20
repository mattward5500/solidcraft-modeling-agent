# Arca quick-release plate

**Teaches:** building a standard interface from its published profile, so it mates with other makers' parts. The Dovetail Plate is one section extruded to `plate_l`: 38.1 mm across its underside (RRS's 1.5 in), straight for 1.5 mm, a 45° bevel in to 35 mm, then straight to its 10 mm top. The clamp's jaws have 45° faces on exactly the same lines as the plate's bevels, with clearance (`jaw_c`) only on the straight faces beside them, so the jaws wedge the plate down onto the Clamp Body. `plate_l` changes the plate's length; the profile, the jaws' engagement and the clamp stay fixed. Also shows:
- safety stops: two M3 x 6 screws under the plate's ends whose heads catch on the clamp's end faces, so a loosened plate slides but can't fall out;
- captive 1/4-20 nuts in drop-in pockets, one for the clamp screw and one for a tripod.

![preview](preview.png)

![exploded](exploded-preview.png)

Status: `validated_cad` (builds, parameter walk and 15 frozen checks pass, every volume and box worked by hand, the fit checked with reference screws and nuts centred and slid to each stop at 50, 60 and 120 mm). Not printed yet. **Load is untested.**

## Saved files

- `arca-quick-release-plate.json` and `build.json`: the native model and its build script, clamped.
- `exploded-build.json`: the plate lifted 30 mm and the Moving Jaw pulled 25 mm off.
- `subassemblies/`: `plate` and `clamp` (Clamp Body and Moving Jaw) as build scripts; each carries the full parameter set.

## Subassemblies

| Subassembly | Parts | Interface |
| --- | --- | --- |
| `plate` | Dovetail Plate | The profile; a counterbored 1/4-20 camera slot; two M3 inserts underneath for the stops |
| `clamp` | Clamp Body, Moving Jaw | Fixed jaw on the body, Moving Jaw on the clamp screw; a captive nut for the screw and one for a tripod |

## Parts

| Part | Body | Process | Notes |
| --- | --- | --- | --- |
| Dovetail Plate | `Dovetail Plate` | PETG or nylon, printed | `plate_l` x 38.1 x 10 mm |
| Clamp Body | `Clamp Body` | PETG or nylon, printed | 34 x 50 mm, 16 mm under the plate, the fixed jaw 5.5 mm above |
| Moving Jaw | `Moving Jaw` | PETG or nylon, printed | 34 mm long, a lip over the plate's bevel and a 5.8 mm leg down the body's end |

## Location and retention (kept separate)

| Joint | Located by | Held by |
| --- | --- | --- |
| Plate in the clamp | Its underside on the Clamp Body; its bevels on the jaws' 45° faces | The clamp screw pulling the Moving Jaw in, which wedges the plate down |
| Plate along the clamp | Friction | The safety stops' heads against the clamp's end faces |
| Moving Jaw | Its lip on the body's top, its leg beside the body's end face (0.2 mm travel) | The 1/4-20 x 3/4 in screw into the captive nut |
| Nuts | Drop-in hex pockets | The screw's pull (clamp nut); the tripod screw (tripod nut) |
| Camera on the plate | The slot | A 1/4-20 camera screw from underneath, its head in the counterbore |

## Plate length test: what follows and what stays

`plate_l` sets the plate's length, the camera slot's length (`plate_l` - 28 mm between end centres) and the stops' places (4 mm in from each end). The profile, the jaws and the clamp stay the same, so the jaws' engagement is the same at every length.

| `plate_l` | Dovetail Plate (mm³) | Clamp Body (mm³) | Slide between the stops | Jaws on the bevels |
| --- | --- | --- | --- | --- |
| 50 | 15027.242 | 27216.294 | 2.5 mm | touching, no overlap |
| 60 (default) | 17691.167 | 27216.294 | 12.5 mm | touching, no overlap |
| 120 | 33674.717 | 27216.294 | 72.5 mm | touching, no overlap |

Reference bodies were added for the clamp screw (shank and head), both nuts, the two M3 x 6 stops and a 1/4-20 x 3/8 in camera screw, and `inspect.clearance` run between the plate, the body and the jaw groups. Centred, at 50, 60 and 120 mm and at `jaw_c` 0.1 and 0.4 mm: the plate's underside sits on the body, each bevel touches its jaw, the jaw's lip sits on the body, the screw's head on the jaw and the clamp nut on its pocket's face, with no overlap but the screw in the nut (its thread). Slid each way, the stop's head meets the clamp's end face (0.001 mm) and nothing overlaps. The camera screw's head sits 0.5 mm above the clamp.

## Parameters

| Name | Default | Range | Unit | Source |
| --- | --- | --- | --- | --- |
| `plate_l` | 60 | 50 to 120 | mm | Plate length test runs 50, 60 and 120 mm; 50 mm is the least that keeps the stops' heads clear of the 34 mm clamp |
| `jaw_c` | 0.2 | 0.1 to 0.4 | mm | fit-test-coupon sliding fit; other makers' plates vary by about this much |

## Print orientation

- **Dovetail Plate:** top face down. The sides rise straight, then the bevels overhang at 45°; the counterbored slot and the insert holes open upward.
- **Clamp Body:** underside down; both nut pockets open to the bed.
- **Moving Jaw:** on its outer face, so the 45° face and the lip print sideways.

## Assembly sequence

1. Heat-set two M3 x 5.7 inserts in the plate's underside and screw in the two M3 x 6 stops.
2. Fix the plate to the camera with a 1/4-20 camera screw through the slot.
3. Drop the two 1/4-20 nuts into their pockets in the Clamp Body.
4. Put the Moving Jaw on and run the 1/4-20 x 3/4 in screw through it into the clamp nut, leaving it about 2 mm open.
5. Drop the plate in between the jaws (its stops beyond the clamp's ends) and tighten the screw.

## Hardware

| Part | Qty | Role |
| --- | --- | --- |
| `1-4-20x3-4-socket-head-screw` | 1 | Clamp screw (new in the inventory) |
| `1-4-20-hex-nut` | 2 | Captive: clamp screw and tripod screw |
| `m3x6-socket-head-screw` | 2 | Safety stops |
| `m3x5.7-heat-set-insert` | 2 | For the safety stops |

Plus a 1/4-20 camera screw, 3/8 in long, of your own.

## Checks

`python3 tools/check_entry.py --export library/arca-quick-release-plate`: **PASS** with SolidCraft 0.67.1 on 2026-12-20. The build rebuilds, every parameter was walked to both ends of its range and back with no failing feature and every sketch at 0 dof, and 15 frozen checks pass (all three parts at the defaults, at 50 and 120 mm, all-max and all-min). `inspect.interference` finds nothing between the parts.

Every volume and box is worked by hand (hand.py): each part's section area by the shoelace formula times its length, less the slots (two straight sides and two half circles), nut pockets, insert and screw holes.

## Sources and assumptions

- [Really Right Stuff: What is the RRS dovetail standard](https://kb.reallyrightstuff.com/knowledge/what-is-the-rrs-dovetail-standard-1): a 35 mm base width and a 45° dovetail.
- [IDS: Arca-Swiss standard and cross-brand compatibility](https://idsworks.store/pages/arca-swiss-standard-and-across-brand-competibility): 38.1 mm width per RRS, 45°, and 1.5 mm (RRS-type) or 1.905 mm (traditional Arca) of straight edge before the bevel.
- 1/4-20 x 3/4 in socket head screw: [McMaster-Carr 92196A540](https://www.mcmaster.com/92196A540/), head 3/8 x 1/4 in. The 1/4-20 hex nut, M3 x 6 screws and M3 x 5.7 inserts from hardware/INVENTORY.md.
- **Assumed:** RRS's 35 mm read as the width at the bevel's top (so the bevel is 1.55 mm high); a 10 mm plate; the clamp's own dimensions are original.

## Known limits

- **Untested:** load, holding against a turning load, wear of printed jaws, and fit with other makers' plates and clamps. Their widths vary by about 1.5 mm, and the published profiles disagree on the straight edge (1.5 or 1.905 mm), so check a commercial clamp before trusting a heavy camera to it.
- The clamp's jaws are 34 mm long, so plates shorter than 50 mm leave the stops inside the clamp.
- Not printed yet.

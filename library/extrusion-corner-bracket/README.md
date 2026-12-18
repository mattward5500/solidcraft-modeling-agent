# 2020 extrusion corner bracket

**Teaches:** placing fastener holes from a vendor's slot drawing. The bracket is as wide as the extrusion face, every hole sits on the slot centreline, the holes are patterned along each leg with a parameter count, and the first hole is set far enough from the corner that the two legs' screw heads clear each other.

![preview](preview.png)

## What it is for

Joining two 20 x 20 mm aluminium extrusions with a 6 mm slot (MISUMI 5 series and the many 2020 profiles that share its slot) at a right angle: a beam to a post, or two frame members at a corner. One leg sits on the beam's top face and the other on the post's side face. M3 socket head screws go through each leg into M3 slot nuts in the slot. The side gussets stiffen the corner against the joint opening.

## Dimensions from the extrusion maker

| Dimension | Value | Source | Used for |
| --- | --- | --- | --- |
| Frame size | 20 x 20 mm | MISUMI nut catalogue P.557-558, 5 series | `face_w`, the bracket's width |
| Slot width | 6 mm | Same page; HNTAJ5 page "5 series (groove width 6 mm)" | Reference extrusion in the check; the screws must fall inside it |
| Slot depth | 6 mm (h) | Same catalogue table, row "6 20 6" | Range of `t`: an M3 x 8 tip sits 8 - `t` = 3 to 5 mm in, short of the slot bottom |
| Screws for the M3 nut | M3-6 to M3-18 | Same catalogue, nut 5-3 | M3 x 8 is in the listed range |
| Slot nut | HNTAJ5, M3 | MISUMI HNTAJ5 product page | `m3-slot-nut-2020`, added to the hardware inventory |
| Centre hole | 4.2 mm | MISUMI HFS5-2020 (US 2019 catalogue p.2686) | Reference extrusion only |
| M3 head 5.5 x 3 mm, clearance hole 3.4 mm | | hardware/inventory.json (ISO 4762), ISO 273 normal | `head_d`, `head_h`, the holes |

The slot centreline is the middle of the 20 mm face: Y = 0 in this model. MISUMI's drawing gives the slot's width and depth but the T cavity behind the opening is not taken from it; the check treats the slot as a plain 6 x 6 mm channel, which is the smaller envelope.

**Why M3:** 5 series slot nuts are usually M5 or M4, but MISUMI offers the HNTAJ5 in M3, and the library's standard is M3. An M3 joint is weaker than the usual M5; see Known limits.

## Parameters

| Name | Default | Range | Unit | Drives | Source |
| --- | --- | --- | --- | --- | --- |
| `leg_l` | 25 | 25 to 40 | mm | Leg length from the outside corner | Proposed default: the shortest leg that fits two heads at `t` 5 |
| `screws_n` | 1 | 1 to 2 | | Screws in each leg | Proposed default. Two stop the bracket turning on its screw |
| `t` | 4 | 3 to 5 | mm | Leg thickness | Keeps the M3 x 8 tip 3 to 5 mm into the 6 mm slot |
| `gusset_t` | 3 | 2 to 4 | mm | Side gusset thickness | Proposed default. At 4 the gussets still clear the heads by 3.25 mm |

Derived parameters (not edited directly): `face_w = 20 mm`, `head_d = 5.5 mm`, `head_h = 3 mm`, `e1 = t + head_h + head_d/2 + 0.5 mm` (closest a hole comes to the inside corner, so each head clears the other leg and its head), `sp = (leg_l - e1)/screws_n` (hole spacing), `x1 = e1 + sp/2` (first hole).

Why these defaults: 25 mm legs with one screw each make a compact bracket like a stock 2020 angle bracket; 4 mm legs with 3 mm gussets are stiff in PLA or PETG and leave the screw tip 4 mm into the slot.

## How it is built

`generate.py` writes `build.json`; edit the generator, not the script. The beam runs along +X with its top face at Z = 0, the post stands on +Z with its side face at X = 0, and both faces are centred on Y = 0.

1. Four driving parameters and six derived ones.
2. **Bracket Profile** on XZ: the L section, legs `leg_l` long and `t` thick, extruded `face_w` symmetric along Y. This makes the body Corner Bracket.
3. **Gusset Right / Left**: a triangle from the inside corner to both leg ends, `gusset_t` thick, at each edge of the face, joined.
4. **Beam Hole** and **Post Hole**: M3 normal clearance holes (3.4 mm) at `x1` on Y = 0, through each leg. **Beam Holes** and **Post Holes** pattern them along their legs, `screws_n` copies at `sp`.
5. M3 x 8 socket head screws seated on the first hole of each leg.
6. Print face: the underside of the beam leg. The post leg and gussets stand up from it, so it prints with no supports and the layers run across the corner's bend.
7. `inspect.interference`: the screws touch the bracket only under their heads.

Every sketch ends at 0 degrees of freedom.

## Hardware and sources

| Part | Quantity | Inventory id | Role |
| --- | --- | --- | --- |
| M3 x 8 socket head screw | 2 x `screws_n` | `m3x8-socket-head-screw` | Through each leg into a slot nut |
| M3 slot nut for 6 mm slot | 2 x `screws_n` | `m3-slot-nut-2020` (new, MISUMI HNTAJ5 M3) | In the slot; not modelled as a body |

## Check results

`python3 tools/check_entry.py --export library/extrusion-corner-bracket`: **PASS** with SolidCraft 0.67.1 on 2026-12-18. The build rebuilds, every parameter was walked to both ends of its range and back with no failing feature and every sketch at 0 dof, and the four frozen checks below pass.

Expected volume, by hand: `face_w*t*(2*leg_l - t) + gusset_t*(leg_l - t)^2 - 2*screws_n*pi*1.7^2*t`, the L section times the face width, two gussets, less the holes.

| Check | Expected | Measured | Result |
| --- | --- | --- | --- |
| Defaults | 4930.366 mm³, (0, -10, 0) to (25, 10, 25) | same | pass |
| `leg_l` 40, `screws_n` 2, `t` 5, `gusset_t` 4 | 12218.416 mm³, to (40, 10, 40) | same | pass |
| `leg_l` 25, `screws_n` 2, `t` 5 (tightest hole spacing, 6.875 mm) | 5518.416 mm³ | same | pass |
| `leg_l` 40, `t` 3, `gusset_t` 2 | 7303.525 mm³ | same | pass |
| Also matched by hand, not frozen: `screws_n` 2, `t` 3 | 4163.05 mm³ | same | pass |

**Screw holes stay on the slot centreline (the extra check).** For this check only, after each set of parameter changes, `inspect.holes` lists every hole, and two reference 2020 extrusions are added: a beam below Z = 0 and a post behind X = 0, each with the cited 6 mm wide, 6 mm deep slot on the face the bracket sits on and the 4.2 mm centre hole. An M3 x 8 screw is seated in every hole and `inspect.interference` is run. None of this is committed.

| Case | Holes | Hole centres off Y = 0 | Screw hits extrusion |
| --- | --- | --- | --- |
| Defaults; `leg_l` 40; `t` 3; `t` 5; `gusset_t` 2; `gusset_t` 4 | 2 | none | none |
| `screws_n` 2; `screws_n` 2 with `t` 3; `leg_l` 32, `screws_n` 2 | 4 | none | none |
| `leg_l` 40, `screws_n` 2, `t` 5, `gusset_t` 4 | 4 | none | none |
| `leg_l` 25, `screws_n` 2, `t` 5 | 4 | none | none |
| `leg_l` 40, `screws_n` 2, `t` 3, `gusset_t` 2 | 4 | none | none |
| Control: slot moved 2 mm off centre | 2 | | every screw hits, so the check catches an off-centre hole |
| Control: M3 x 16 screws (tip 12 mm deep) | 2 | | both hit the slot bottom, so the check catches a screw that bottoms |

The bracket itself only touches the extrusion faces (no overlap) in every case, and every hole axis is square to its face.

## Print test

Not printed yet. When printed: printer, material, nozzle, layer height, the slot nuts used, whether the joint holds square under load, and whether a hex key reaches both screws.

## Known limits

- M3 in a 5 series slot is light duty. Not checked: the joint's load or torque capacity, the pull-out strength of an M3 slot nut, or creep of the printed legs under the screw heads.
- The slot nut is not modelled as a body, because MISUMI's page gives its dimensions only as a drawing image. Not checked: whether the nut's thread fully engages the 3 to 5 mm of screw in the slot. Take the nut from the supplier CAD and check it before relying on the joint.
- The check models the slot as a plain 6 x 6 mm channel. Other makers' 2020 profiles with a 6 mm slot have different lips and cavities; check yours against the screw length.
- Not checked: hex key access to the post-leg screw between the gussets (the gap is `face_w - 2*gusset_t`, 12 to 16 mm wide).
- The bracket assumes the beam's end butts the post's face; it does not locate the beam itself.

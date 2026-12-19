# Over-ear headphones

**Teaches:** fitting a product to a person. Head breadth, ear length and ear breadth are named parameters. A new head width moves the cups out and reshapes only the headband arc, while the cups, pads and driver mounts keep their exact shape and their place relative to each other. A cup swivel pose, a pocketed 40 mm driver with a screwed retainer and a clip-in replaceable pad are reusable patterns too.

![preview](preview.png)
![exploded](exploded-preview.png)

Status: `validated_cad` (it builds, every parameter walks to both ends of its range, interference is clean beyond declared overlaps, the frozen checks pass). Nothing is print tested. No acoustic, comfort, clamp-force, durability or fit-on-a-head claim is made.

## Parts

| Part | Body | Process | Notes |
| --- | --- | --- | --- |
| Headband | `Headband` | printed | Arc derived through the crown and the two slider axes, 28.4 mm wide, with a channel block (and an M3 clamp insert) at each end |
| Yoke with slider | `Yoke R`, `Yoke L` | printed | Crossbar, two pivot arms with counterbored holes, and the slider bar in one body (the slider is not a separate part: one body avoids a joint under bending load) |
| Ear cup | `Cup R`, `Cup L` | printed | Stadium shell, ear cavity, driver pocket, vent, wire passage, pad groove, two pivot bosses, two retainer insert holes |
| Driver retainer | `Retainer R`, `Retainer L` | printed | Ring over the driver rim with two counterbored lugs |
| Pad | `Pad R`, `Pad L` | printed in TPU | Cushion ring with an ear opening and a tongue that clips into the cup groove |
| Driver | `Driver R`, `Driver L` | bought, envelope only | 40 mm x 9.1 mm, Ole Wolff OWR-4009T-38E |
| Heat-set inserts | 10 bodies | bought, envelopes | `Pivot Insert RF/RB/LF/LB`, `Retainer Insert RT/RB/LT/LB`, `Clamp Insert R/L` |
| Screws | `Body1`..`Body6` | bought | SolidCraft ISO 4762 parts: `Body1`/`Body2` retainer, `Body3`/`Body4` pivot, `Body5`/`Body6` clamp |

## Location and retention (kept separate)

| Joint | Located by | Held by |
| --- | --- | --- |
| Slider in headband | Channel (`sl_fit` diametral) in the end block, `chan_d` floor | One M3 x 8 clamp screw through a block wall into an insert, tip on the slider face. Friction only; the clamp is the retention and sets `slide_out` |
| Yoke to cup | Pivot bosses between the yoke arms (`pivot_gap` each side) | Two M3 x 8 through the arms into inserts in the bosses. Screw preload sets swivel friction (untested) |
| Driver in cup | Pocket (`drv_clear` diametral), pocket floor | Retainer ring over the driver rim (`drv_lip`), two M3 x 6 into inserts in the baffle |
| Pad on cup | Tongue in the rim groove (`pad_fit` radial) | Friction of the TPU tongue only. **Not tested**: add a dab of adhesive or a snap bead if it walks |

## Head-to-product chain (what makes it fit)

`head_w/2` is the head surface at ear height. The pad stands `pad_t` off it, the cup rim sits at the pad's outer face, the baffle `cav_d` behind that, and the pivot axis `x_c` in the cup's mid depth. The slider axis `x_s` is `head_w/2 + slider_off`. The headband centre line is the circle through the crown (`head_h + top_clear + band_t/2`) and the slider axis at `z_end` (set by the slider reach), so `band_R` and `band_zc` are derived and the arc always passes over the head.

- Ear cavity = `ear_len` and `ear_br` plus `ear_clear` each side. The default is sized for the 95th percentile man's ear (72 x 41 mm); smaller ears sit with more room.
- Retainer lugs sit at 23.75 mm from the driver axis, so the cavity must be at least 44 mm wide: keep `ear_br + 2*ear_clear` at 44 or more.

## Shared parameters

- `head_w`, `pad_t`, `cav_d`, `drv_h`, `back_t` set every X position of the cup, pad, retainer, driver and pivot.
- `ear_len`, `ear_br`, `ear_clear`, `cup_wall` set the cavity, the cup, the pad and the yoke arm spacing.
- `drv_d`, `drv_clear`, `drv_lip` set the pocket, the retainer ring and the retainer screw circle.
- `slide_out`, `sl_len`, `blk_h` and `yoke_gap` set the crossbar and block heights; `eng = sl_len - slide_out` must stay at least 15 mm and below `chan_d - 1 mm` (`chan_d = blk_h - 2.4 mm`).
- `swivel_angle` poses both cups by the same angle (opposite sides mirror). Positive tilts the cup top toward the head on the right.

## Head width before/after test

Frozen in `entry.json` checks and re-measured with `tools/check_entry.py`:

| Case | Cup R volume | Driver R volume | Cup R rim X | Driver R front X | Headband half width |
| --- | --- | --- | --- | --- | --- |
| `head_w = 152 mm` (default) | 55206.7 | 11435.4 | 90.0 | 100.0 | 91.2 |
| `head_w = 138 mm` | 55206.7 | 11435.4 | 83.0 | 93.0 | 84.2 |
| `head_w = 165 mm` | 55206.7 | 11435.4 | 96.5 | 106.5 | 97.7 |

The cup and driver are identical to the cubic millimetre, and both move by exactly half the head-width change. Driver position inside the cup (10.0 mm behind the rim) does not change. The headband is the only part that reshapes; the yoke keeps its shape and moves with the cup.

## Print orientation and splits

- Headband: lay it on its side (`print_face` on the -Y face) so layer lines run along the arc. The blocks are 28.4 mm wide and print without support; the channel mouths face down.
- Yoke: crossbar underside down, arms and slider up. The slider's layers are across its length: **a weak direction**. Print the slider with 100 percent perimeters, or split it to a separate printed bar later. No strength claim.
- Cup: back face down, cavity up. The bosses and the wire passage are small horizontal stubs and bridges.
- Retainer: face down, flat.
- Pad: head face down, tongue up. TPU needs a slow, direct-drive print.
- Split lines: band / slider at the block channel, yoke / cup at the pivot, driver / cup at the retainer, pad / cup at the rim groove.

## Assembly sequence

1. Heat-set the ten inserts: four in the pivot boss ends, four in the baffle faces, two in the headband block +Y walls.
2. Solder the driver wires and feed them through the wire passage in the cup top. Seat the driver in its pocket, wires first.
3. Lay the retainer ring over the driver rim and fasten with two M3 x 6.
4. Press the pad tongue into the rim groove.
5. Set the cup between the yoke arms and fasten the two M3 x 8 pivot screws through the arms into the boss inserts.
6. Slide each yoke slider into its headband block to the wanted `slide_out`, then tighten the M3 x 8 clamp screw.
7. Wiring: the wires leave the cup top, run up behind the slider and through the headband is NOT designed. A cable clip or a hollow headband is open work.

Removal path: pads pull off, retainers and drivers come out from the ear side, sliders pull out of the blocks.

## Hardware and sources

| Part (inventory id) | Qty | Role | Dimensions used | How it is modelled here |
| --- | --- | --- | --- | --- |
| `owr-4009t-38e-40mm-driver` | 2 | Driver | 40.00 mm diameter, 9.10 mm seated height | Envelope cylinder. The listing has no frame outline |
| `m3x6-socket-head-screw` | 4 | Retainer ring | ISO 4762 M3 x 6 | `parts.insert` on counterbore picks |
| `m3x8-socket-head-screw` | 6 | 4 pivots, 2 clamps | ISO 4762 M3 x 8 | `parts.insert`; clamp screws placed by point and moved by `Follow Clamp Screw` |
| `m3x5.7-heat-set-insert` | 10 | Pivots, retainer, clamps | CNC Kitchen M3 Standard table | Plain 4.6 x 5.7 mm envelope with 3 mm bore |

Head and ear dimensions are ANSUR II percentiles from a secondary summary (see `entry.json` sources): head breadth 140 (5th women) to 163 (95th men), ear length 53 to 72, ear breadth 29 to 41 mm. The ANSUR II report itself was not readable from the build environment.

## Check results

See the tables above and `entry.json`. `python3 tools/check_entry.py --export library/over-ear-headphones` result and the swivel and extreme-case interference runs are recorded in the pull request.

Swivel: at both ends (+-12 deg, `yoke_gap` 6 mm) `inspect.interference` reports nothing beyond the declared insert overlaps. At -12 deg with the original `yoke_gap` of 3 mm the pad corner hit the crossbar, which is why the default is 6 and its range starts at 5.

## Print test

Not printed yet. When printed: printer, material, nozzle, layer height, orientation, measured fit of the pad tongue, driver pocket and slider.

## Known limits

- Not modelled: a head or ear envelope (clearance to the head is by the numbers above), ear pad compression (at swivel the pad rim passes into the head surface: TPU or foam gives), cable routing along the headband, any acoustic seal.
- Driver outline beyond 40 mm x 9.1 mm is unknown: no flange, magnet or terminal shape was in the listing.
- `head_h` (crown above the ear canal) is an assumption.
- The slider's weak print direction and the pad tongue retention are untested.
- The retainer screws and the clamp screws are placed at the default pose. Retainer and pivot screws follow their holes; the clamp screws follow `x_s` and `z_blk0` through a move that uses the default numbers.

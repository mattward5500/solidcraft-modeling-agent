# Handheld drawing toy

**Teaches:** placing every control from the one part whose size may change. The encoders, button and toggle are placed from the display board's size, and each opening in the face is cut from the same placement. So a bigger or smaller display moves each control and its opening together. It also shows [snap-fit-latch](../snap-fit-latch/) arms rising from one shell into windows in the other, with the parting plane set from the latch so the arm always fits under the face. The knobs are [knob-on-shaft](../knob-on-shaft/) knobs.

![preview](preview.png)

![exploded](exploded-preview.png)

Status: `validated_cad` (builds, parameter walk and 20 frozen checks pass, controls and display fit checked). Not printed yet.

## Subassemblies

Each is saved as an editable design in `subassemblies/` (`<name>.json`) with its build script (`<name>.build.json`). Every script carries the full parameter set.

| Subassembly | Parts | Interface |
| --- | --- | --- |
| `top-shell` | Top Shell | Face with the display window and four control holes; posts and pins under the face for the display; a latch window in each end wall |
| `bottom-shell` | Bottom Shell | Battery cradle, four clamp posts for the display board, a latch arm on each end wall |
| `knobs` | Knob Left, Knob Right | knob-on-shaft knobs on the encoders' D-shafts |

## Parts

| Part | Body | Process | Notes |
| --- | --- | --- | --- |
| Top shell | `Top Shell` | PETG or PLA, printed | Face, walls down to the parting plane |
| Bottom shell | `Bottom Shell` | PETG, printed | Floor and walls; the latch arms bend, so print it in PETG |
| Knobs | `Knob Left`, `Knob Right` | printed | knob-on-shaft at its defaults |
| Adafruit 2.4 in TFT FeatherWing (3315), Feather (for example Feather M4, 3857), two Bourns PEC11R encoders (Adafruit 377), 16 mm pushbutton (1503), mini toggle (3221), 1200 mAh LiPo (258) | (reference only) | bought | The pushbutton, toggle and encoders mount with their own nuts |

## Location and retention (kept separate)

| Joint | Located by | Held by |
| --- | --- | --- |
| Top shell on bottom shell | The latch arms in their windows (X and Y) and the rims (Z) | Two snap-fit-latch hooks under the windows' lower edges, `snap_gap` of play |
| Display board | Four pins from posts under the face, through its holes | Four posts from the bottom shell, `clamp_gap` under it |
| Encoders, button, toggle | Their bushings in their face holes, `ctrl_clear` round | Their own panel nuts |
| Knobs | The encoders' D-shafts | Push fit (knob-on-shaft's `bore_clear`) |
| Battery | The ribbed cradle | The Feather above it, `batt_gap` over it |

## Parameter test: changing the display size

| Case | Display board | Each control's bushing to its hole | Interference |
| --- | --- | --- | --- |
| Small display | 58 x 46 mm | 0.2, 0.2, 0.2, 0.2 | none |
| Defaults | 64.77 x 52.58 mm | 0.2, 0.2, 0.2, 0.2 | none |
| Large display | 75 x 60 mm | 0.2, 0.2, 0.2, 0.2 | none |

The gaps are measured with `inspect.clearance` between the top shell and each control's reference bushing: both encoders, the pushbutton and the toggle. Each one equals `ctrl_clear` in every case, so every control stays centred in its opening. The shells grow with the display and the knobs follow their encoders. The small and large cases are frozen in entry.json. The module and active area keep their margins from the board (60.26 and 42.72 mm module, 48.96 and 36.72 mm active area on the default board), so the window follows too.

## Parameters

| Name | Default | Range | Unit | Source |
| --- | --- | --- | --- | --- |
| `wing_l`, `wing_w` | 64.77, 52.58 | 58 to 75, 46 to 60 | mm | TFT FeatherWing V2 fab print; the display-size test |
| `face_t` | 2 | 1.6 to 2.5 | mm | The encoder's 5 mm bushing takes the face and its 2 mm nut |
| `ctrl_clear` | 0.2 | 0.1 to 0.4 | mm | From [fit-test-coupon](../fit-test-coupon/) |
| `beam_len`, `beam_t`, `hook_depth`, `lead_in_angle`, `slot_clear`, `snap_gap` | 10, 1.8, 0.8, 30°, 0.3, 0.2 | see entry.json | mm, deg | snap-fit-latch |
| `clamp_gap`, `pin_clear`, `pin_proud` | 0.2, 0.2, 1 | see entry.json | mm | As raspberry-pi-4-case-with-fan |
| Walls, margins, gaps | | see entry.json | mm | Proposed defaults |

`insert_strain_pct` (the latch arm's root strain as the wall rides over the hook) is 2.16 % at the defaults. Keep it under your material's allowable strain.

## Print orientation

- **Top shell:** face down; the window and holes print as plain openings, and the posts and walls build upward.
- **Bottom shell:** on its floor. The latch arms then print upright and bend across their layers; for a stronger arm, print a test and consider a thicker `beam_t`.
- **Knobs:** on their tops, as knob-on-shaft.

## Assembly sequence

1. Fit the encoders, pushbutton and toggle through the face from inside and tighten their nuts.
2. Plug the Feather under the TFT FeatherWing, wire the controls and the battery.
3. Press the display board onto the pins under the face.
4. Set the battery in the bottom shell's cradle.
5. Close the shells: the end walls ride over the hooks and snap into place.
6. Push the knobs onto the encoder shafts.

To open, press each hook in through its window.

## Hardware

None from hardware/INVENTORY.md. The controls come with their own nuts.

## Checks

`python3 tools/check_entry.py --export library/handheld-drawing-toy`: **PASS** with SolidCraft 0.67.1 on 2026-12-19. The build rebuilds, every parameter was walked to both ends of its range and back with no failing feature and every sketch at 0 dof, and 20 frozen checks pass (four parts at defaults, all-max, all-min, small display and large display). `inspect.interference` finds nothing between the parts.

Every bounding box is worked by hand (hand.py) and matches the build. The knobs' volume is knob-on-shaft's hand-worked default (5910.395 mm³), which has the same parameters. The shell volumes are frozen from the build.

| Part | Defaults (mm³) | Box (mm) |
| --- | --- | --- |
| Bottom Shell | 28686.949 (build) | x ±65.385, y ±30.79, z 0 to 23.6 |
| Top Shell | 21336.514 (build) | x ±65.385, y ±30.79, z 11.614 to 26.9 |
| Knob Left, Knob Right | 5910.395 each | x ±(36.385 to 60.385), y -26.29 to -2.29, z 29.4 to 45.4 |

**Fit.** For this check only, reference bodies are added after the parameter changes: the display board with its holes, the module, the Feather (50.8 x 22.86 mm) and the battery. Each encoder gets its body, bushing and D-shaft, the pushbutton its body, bushing and bezel, and the toggle its body and bushing.

| Case | Interference | Nearest |
| --- | --- | --- |
| Defaults, small and large display | none | each bushing 0.2 round in its hole; each knob 0.1 over its shaft's flat; module 0.267 from the display posts; display board 0.2 over the bottom posts |
| Every parameter at its maximum | none | bushings 0.4 round |
| Every parameter at its minimum | none | bushings 0.1 round; bottom posts touch the board (`clamp_gap` 0) |
| Top shell lifted 0.25 mm | the hooks, 0.4 mm³ | the latches hold it |
| Display board lifted 0.25 mm | top shell and board, 11 mm³ | the posts hold it |
| Control: pushbutton 0.3 mm larger radius | top shell and button | the check catches a control that doesn't fit |

While building, the first layout put four latches on the long walls; at the smallest display the arms reached the display board, so there are now two on the end walls, clear of every control. And at the largest settings the arm rose into the face, so the parting plane is now set from the latch's height.

## Sources and assumptions

- Adafruit 2.4 in TFT FeatherWing V2 fab print: board 2.07 x 2.55 in, holes 1.88 x 2.36 in apart.
- YX240QV29-T module spec: module 42.72 x 60.26 x 3.5 mm, active area 36.72 x 48.96 mm.
- Bourns PEC11R datasheet: M7 bushing, 6 mm shaft, the 15 mm shaft length (Adafruit 377 is a PEC11-4215F); its drawing gives 12.5 and 13.4 mm for the body.
- Adafruit 1503: 16 mm panel mount, body 15.56 x 18.7 mm, 18 mm overall. Adafruit 3221: fits a 6 mm hole, 13.1 x 12 mm. Adafruit 258: 34 x 62 x 5 mm.
- The Adafruit Sketch Drawing Toy guide was used only for which parts such a toy has and how they go together. No geometry or files were taken from it. It used potentiometers; the brief asked for encoders.
- **Assumed:** the module and active area centred on the board; the board 1.6 mm thick with 2.5 mm holes; the module 4.5 mm over the board; the Feather stack 10 mm; the encoder body 6.5 mm deep and which body size runs which way; the toggle body 15 mm deep.

## Known limits

- No wiring channels, USB access or charging port opening are modelled; add a cutout for the Feather's USB on the end wall that suits your layout.
- Latch arm strength and the number of open and close cycles are not tested.
- Not print tested.

# Electronics enclosure

**Teaches:** the construction pattern, in one or two sentences.

![preview](preview.png)

## Parameters

| Name | Default | Range | Unit | Drives | Source |
| --- | --- | --- | --- | --- | --- |
| `example_length` | 40 | 20 to 80 | mm | What it drives | Datasheet, measurement or proposed default |

## How it is built

1. Parameters, then the master sketch on a named plane, fully constrained.
2. Primary feature.
3. Interfaces and attachment features.
4. Finishing features.

## Hardware and sources

List each purchased part by its id in [hardware/inventory.json](../../hardware/INVENTORY.md); add it there first if it is new.

| Part (inventory id) | Qty | Role | Dimensions used | How it is modelled here |
| --- | --- | --- | --- | --- |

## Check results

`python3 tools/check_entry.py library/electronics-enclosure` output, the SolidCraft version, and the date.

| Check | Expected | Measured | Result |
| --- | --- | --- | --- |

## Print test

Not printed yet. When printed: printer, material, nozzle, layer height, orientation, measured fit.

## Known limits

What breaks outside the parameter ranges, and what has not been checked.

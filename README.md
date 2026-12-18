# SolidCraft Parametric Modeling Agent

A SolidCraft-first workflow for turning a sketch and a product brief into editable CAD for DFM and 3D printing. The library is original work built from sketches and features, not converted Fusion files. Native `design.sc` files are the editable masters; STEP and 3MF are downstream deliverables.

## Start here

1. Read the [workflow](docs/WORKFLOW.md), [modeling standards](docs/STANDARDS.md), and [validation checklist](docs/VALIDATION.md).
2. Open a native file in SolidCraft. Use Change Parameters and inspect the sketches and timeline. Try `plate_l = 100 mm` on the rear plate; the stock grows but the port and four mounting holes stay put.
3. For an agent, open this checkout in Claude Code or another coding agent and paste:

   > Read AGENTS.md and the three workflow documents in this repo. Use my sketch and brief as the styling source. Find applicable design patterns in the reference library, but build a new native SolidCraft feature tree around verified components. Before building, show the design constraints, component keep-outs, and any unresolved tradeoffs. Work in a clean design and provide native, STEP and per-part 3MF outputs plus a validation report.

Optional Claude Code MCP setup with the [official SolidCraft CLI](https://github.com/tangency-labs/solidcraft/releases/tag/v0.66.0):

```sh
solidcraft-cli mcp setup --client claude-code --dry-run
solidcraft-cli mcp setup --client claude-code
```

The second command changes the local client configuration. The CLI build scripts do not require MCP. A link in a chat does not install SolidCraft or grant CAD access. See the [official MCP guide](https://docs.solidcraft.io/guide/mcp.html) for headless versus live desktop modes.

## Starter library

| Model | Pattern | Native file | Preview |
|---|---|---|---|
| [Rear I/O plate](library/rear-io-plate/) | Fixed connector and screw datums as stock changes | [design.sc](library/rear-io-plate/design.sc) | [PNG](library/rear-io-plate/preview.png) |
| [Electronics tray](library/electronics-tray/) | Floor, wall ring, cover towers, board standoffs and cable exit | [design.sc](library/electronics-tray/design.sc) | [PNG](library/electronics-tray/preview.png) |
| [Electronics lid](library/electronics-lid/) | Matching fastener pattern and split locating rails | [design.sc](library/electronics-lid/design.sc) | [Underside PNG](library/electronics-lid/underside.png) |

Each folder includes the original command script, STEP/3MF exports, a CAD snapshot, dimensional notes and measured geometry. The tray/lid use generic mounting interfaces, not a specific PCB or a validated production enclosure.

## Reproduce and verify

Tested headless with SolidCraft CLI 0.66.0 on Apple silicon. Requires Python 3 and a POSIX shell. Set `SOLIDCRAFT_CLI` to the absolute binary path if it is not on PATH.

```sh
sh scripts/build.sh
python3 scripts/validate.py
```

These are CAD-verified examples, not physically printed or fit-tested parts. Verify process clearances, screw engagement, and component fit before fabricating. No vendor CAD, original Fusion files or third-party executables are redistributed here.

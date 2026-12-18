# SolidCraft reference for this agent

What the agent needs to drive SolidCraft, checked against SolidCraft 0.67.1. SolidCraft's own docs and agent skills are the authority: when they disagree with this page, they win, and this page gets fixed.

- Repository and docs: [github.com/tangency-labs/solidcraft](https://github.com/tangency-labs/solidcraft) · [docs.solidcraft.io](https://docs.solidcraft.io/)
- Agents and MCP: [docs/mcp.md](https://github.com/tangency-labs/solidcraft/blob/main/docs/mcp.md)
- Command scripts: [docs/scripts.md](https://github.com/tangency-labs/solidcraft/blob/main/docs/scripts.md) · every command: [docs/features.md](https://github.com/tangency-labs/solidcraft/blob/main/docs/features.md)
- Official agent skills: [skills/](https://github.com/tangency-labs/solidcraft/tree/main/skills)

## Setup

1. Install the desktop app (macOS Apple silicon or Intel, Windows, Linux) from [solidcraft.io/download](https://solidcraft.io/download).
2. Install the official modeling skills for Claude Code:
   ```sh
   git clone --depth 1 https://github.com/tangency-labs/solidcraft /tmp/solidcraft
   cp -r /tmp/solidcraft/skills/solidcraft-{modeling,editing,checking,mechanisms} ~/.claude/skills/
   ```
   Agents without file access can read the same documents through the MCP `skill_reference` tool.
3. Add the MCP server: `claude mcp add solidcraft -- solidcraft-cli mcp` when `solidcraft-cli` is on PATH, or `claude mcp add solidcraft -- uvx solidcraft mcp` without it. Any MCP client takes command `uvx`, args `["solidcraft", "mcp"]`.
4. To let the agent model in the open app where you can watch, turn on **Preferences → Assistant → Agents through MCP → Let AI agents connect**. Otherwise the server runs headless.
5. For scripts and CI: `pip install solidcraft` gives the `solidcraft` command (`solidcraft <args>` is `solidcraft-cli <args>`) and the Python API. It downloads its matching CLI once.

## First run on a new machine

Prove the route works before real work: `python3 tools/check_entry.py tests/smoke` builds a small plate from its script, walks its four parameters to both ends of their ranges and checks two frozen volumes. Over MCP, do the same by hand: build a box from a parameter, `measure` it, change the parameter, `measure` again, and confirm the change matches the arithmetic.

## Execution routes

| Route | Use it for |
|---|---|
| MCP bridged to the desktop app | Interactive work the user watches. Ask before `file.new` or `doc.open`: both discard unsaved work. |
| MCP headless (`solidcraft-cli mcp --headless`) | Deterministic builds with no window. |
| Command script (`solidcraft-cli run build.json`) | Anything that is kept: library entries, deliverables. The script rebuilds the design from scratch every run. |
| Python (`import solidcraft as sc`) | Loops, computed positions and checks that become tests. |

Default MCP tools: `find_commands`, `call_command`, `batch`, `inspect_design`, `measure`, `body_topology`, `screenshot`, `pending`, `skill_reference`. Long builds with loops go in one `run_script` call (TypeScript; see the modeling skill's `code-mode.md`).

## Command scripts

A script is `{"commands": [{"command": "<id>", "params": {...}}, ...]}`, the same steps a `batch` takes.

```sh
solidcraft-cli eval build.json                                   # build and measure, write nothing
solidcraft-cli run build.json --save part.json --out part.step   # build, save the design, export STEP
solidcraft-cli run walk.json --in part.json --results            # run steps on a saved design
solidcraft-cli run --in part.json --param plate_l=120 --out long.step
solidcraft-cli snapshot build.json --out preview.png --view iso --no-axes
solidcraft-cli commands --id solid.hole                          # one command's parameters
```

- A failing step stops the run and writes nothing. A failing timeline feature or an unmeasurable body also fails the run.
- `--param` on a saved design changes its parameters. On a script it replays every step with the new value, so fixed pick points can miss: change parameters on the saved design instead.
- `timeline.export_script` writes an existing design's history as a script.
- Save designs for git with `file.save {"path": "part.json", "format": "json", "cache": false}`: plain JSON, readable diffs, no cached model.

## Building

- **Units:** lengths in mm; expressions take units (`"16 in"`, `"30 deg"`). Any numeric field can be an expression of parameter names.
- **Parameters:** `parameters.add {"name", "expression", "unit"?, "comment", "favorite"}`; change with `parameters.change {"name", "expression"}`. Names can use a group namespace (`boss.od`). SolidCraft enforces no ranges: the comment states the range.
- **Sketch planes:** `XY` maps sketch (x, y) to world (+X, +Y). `XZ` maps sketch y to world **-Z**. `YZ` maps to (+Y, +Z). `offset: "expr"` moves the plane along its normal and follows parameters.
- **Fully constrained sketches:** `sketch.draw.dimensioned` creates a shape and its dimensions in one step. Dimension positions from `"origin"` with expressions. Check `dof` is 0.
- **Ids** are numbered per sketch (`l1`, `c1`, `p1`, `c1.center`) and predictable within a batch.
- **Edge picks** for fillets and chamfers are points at an edge's midpoint, never a corner. A pick snaps to the nearest edge; read `picks` in the reply.
- **Order:** fillet outside edges before shelling, except edges of the face the shell removes. `solid.shell` refuses lofted or swept faces: hollow a loft with a smaller loft cut.
- **Holes:** `solid.hole` with `clearance: "M3"`, `type: "counterbore"` and `head: "ISO 4762"` sizes the recess from the screw head. Personal Hole presets keep thread and fit settings.
- **Patterns and mirrors** take expression spacing and counts and follow parameters. Put every join before the cuts that must stay open.
- **Plastic features:** `plastic.boss`, `plastic.lip`, `plastic.snap_fit`, `plastic.rest`, with defaults from Plastic Rules.
- **Variants:** `config.configure`, `config.row`, `config.activate` hold named rows of parameter, suppression and material values.
- **Feature edits:** `timeline.inspect {"feature"}` shows stored field names, then `timeline.edit {"feature", "set"}`. Parameters are only for user parameters.

## Checking

- `batch` with `report: true` (or `call_command` with `delta: true`) shows what each step changed. A cut that changed no body missed.
- `measure {}` for bounding boxes and volumes; `body_topology {"body", "faces": "cylinders"}` for hole and boss radius and axis; `inspect.holes` for depths.
- `inspect.interference {}` across all bodies before any screenshot or save of a multi-body design.
- `check_parameters {"set": {...}}` tries values and restores the design; `inspect.parameter_variants` compares named sets.
- `document.inspect {"measure": true}` inside a script reports timeline errors, sketch `dof` and body measurements at that point. `tools/check_entry.py` is built on it.

## Known limits that affect this agent

- No .f3d import. STEP comes in as an Import base feature with no history; use it only as a reference body, never as final geometry.
- A dimension driven to 0 keeps its side, and the next value can flip the geometry. Choose origins so no dimension reaches 0 within range.
- A repeated `body_name` is renamed silently (`Body1`), so later `targets` reach only the first body. Keep body names unique.
- Counts must be whole numbers from 1 to 1000. A count of 0 fails the rebuild.

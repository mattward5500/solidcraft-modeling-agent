# SolidCraft modeling agent

Instructions, workflow docs, tools and a reference library for an AI agent that builds parametric, manufacturing-aware 3D models in [SolidCraft](https://github.com/tangency-labs/solidcraft), the open-source parametric CAD app.

The agent turns a brief, a sketch or a freeform reference into an editable SolidCraft design: named parameters, fully constrained sketches, a clean timeline, real hardware, and checks that pass across each parameter's range.

## What is here

| Path | Contents |
| --- | --- |
| [AGENTS.md](AGENTS.md) | The agent's role, rules and phases 0 to 6. Use it as the project instructions. |
| [docs/](docs) | Modeling workflow, standards, design patterns, manufacturing, validation checklist, SolidCraft reference, rendering handoff |
| [library/](library) | Our own parametric reference models, one folder per entry, indexed in `library/index.json` |
| [tools/](tools) | Scaffold an entry, check entries, rebuild the index |
| [tests/smoke/](tests/smoke) | A small plate that proves the toolchain works |

## Setup on a Mac

1. Install SolidCraft from [solidcraft.io/download](https://solidcraft.io/download) and turn on **Preferences → Assistant → Agents through MCP → Let AI agents connect**.
2. Add the MCP server to Claude Code: `claude mcp add solidcraft -- solidcraft-cli mcp` when `solidcraft-cli` is on PATH, or `claude mcp add solidcraft -- uvx solidcraft mcp` without it.
3. Install SolidCraft's official modeling skills (see [docs/solidcraft-reference.md](docs/solidcraft-reference.md#setup)).
4. For the tools: `pip install -r requirements.txt`.
5. Check everything works: `python3 tools/check_entry.py tests/smoke`.

## The reference library

Every entry is modeled from scratch in SolidCraft from written specs and supplier datasheets, so the library carries no third-party geometry. Each entry's `build.json` is the source: it rebuilds the part from an empty design, and the committed design file, STEP and preview are regenerated from it. See [library/README.md](library/README.md) for the format and the build plan.

CI rebuilds every entry on each push, walks each parameter to both ends of its range, and runs its frozen checks.

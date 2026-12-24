# SolidCraft modeling agent

Instructions, workflow docs, tools and a reference library for an AI agent that builds parametric, manufacturing-aware 3D models in [SolidCraft](https://github.com/tangency-labs/solidcraft), the open-source parametric CAD app.

The agent turns a brief, a sketch or a freeform reference into an editable SolidCraft design: named parameters, fully constrained sketches, a clean timeline, real hardware, and checks that pass across each parameter's range.

## What is here

| Path | Contents |
| --- | --- |
| [AGENTS.md](AGENTS.md) | The agent's role, rules and phases 0 to 6. Use it as the project instructions. |
| [docs/](docs) | Modeling workflow, standards, design patterns, manufacturing, [human factors and ergonomics](docs/human-factors.md), validation checklist, SolidCraft reference, rendering handoff |
| [library/](library) | Our own parametric reference models, one folder per entry. [CATALOG.md](library/CATALOG.md) says which models fit which kinds of build. |
| [hardware/](hardware) | Inventory of purchased parts (screws, inserts) with supplier part numbers and links. [INVENTORY.md](hardware/INVENTORY.md); supplier STEP files are downloaded locally into `hardware/cad/`, never committed. |
| [tools/](tools) | Set up, scaffold an entry, check entries, rebuild the catalogue, package the release zip |
| [tests/smoke/](tests/smoke) | A small plate that proves the toolchain works |

## Set it up with any coding agent

Paste this into Claude Code, Codex, Cursor or any other coding agent:

> Set up https://github.com/mattward5500/solidcraft-modeling-agent for me by following its SETUP.md.

The agent clones the repo, installs the SolidCraft CLI, installs SolidCraft's agent skills, connects SolidCraft's MCP server to your AI client, downloads the reference model files and runs a smoke test. It asks before changing your AI client's settings. The steps are in [SETUP.md](SETUP.md).

To do it yourself instead: clone the repo and run `python3 tools/setup.py`.

The repository has to be public, or shared with the person, for their agent to clone it.

## Stay up to date

The agent checks for newer official revisions at the start of modeling sessions, at most daily where a prior check is recorded. If one is available, it offers to update; your approval is required and your models are protected. See [safe update instructions](docs/agent-updates.md). For older installations, pull the latest agent instructions once using the safe update steps to enable this check.

## The reference library

Every entry is modeled from scratch in SolidCraft from written specs and supplier datasheets, so the library carries no third-party geometry. Each entry's `build.json` is the source: it rebuilds the part from an empty design, and the committed design file, STEP and preview are regenerated from it. See [library/README.md](library/README.md) for the format and the build plan.

Model exports (STEP and 3MF) ship as `library-assets.zip` on each GitHub release rather than in git, so the repo stays small. CI rebuilds every entry on each push, walks each parameter to both ends of its range, and runs its frozen checks.

## Contribute a model

When a modeling job is complete, the agent offers to submit an original example to the separate [AiD CAD Reference Library](https://github.com/mattward5500/aid-cad-reference-library). Contributions are optional public review requests, not automatic additions. Follow [community contribution instructions](docs/community-contribution.md).

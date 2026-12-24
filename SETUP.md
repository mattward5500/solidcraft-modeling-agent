# Setup instructions for coding agents

You are a coding agent (Claude Code, Codex, Cursor, Copilot, Gemini CLI, OpenCode or similar) and someone gave you this repository's link to set up. Do the steps below in order, tell the user what each one did, and stop to ask only where it says so.

## 1. Get the repository

Clone it into the folder the user wants (ask if they haven't said; large model files go wherever they choose):

```sh
git clone https://github.com/mattward5500/solidcraft-modeling-agent
cd solidcraft-modeling-agent
```

## 2. Run the setup script

Needs Python 3.10 or newer. Before running it, tell the user that step 3 below adds a `solidcraft` MCP server to their AI client's settings, and ask which client they use if that isn't clear. Then run:

```sh
python3 tools/setup.py --client claude-code   # or claude-desktop, cursor, opencode
python3 tools/setup.py                        # every installed client
python3 tools/setup.py --no-mcp               # leave client settings alone
```

On Windows use `py tools/setup.py`. The script is safe to run again. It:

1. Finds the SolidCraft CLI, or installs the pinned version from `requirements.txt` into `.venv/` (the first run downloads the CLI, about 160 MB).
2. Writes SolidCraft's official agent skills (modeling, editing, checking, mechanisms) into `.claude/skills/` from that CLI, so they match its version.
3. Adds SolidCraft's MCP server to the AI client (`solidcraft-cli mcp setup`).
4. Gets the model files (STEP and 3MF) for every library entry: downloads `library-assets.zip` from the latest GitHub release, or rebuilds them from each entry's `build.json` when there is no release.
5. Lists the hardware inventory's supplier STEP files and which are missing from `hardware/cad/`. These are not downloaded automatically, because supplier terms forbid it.
6. Runs the smoke test (`tests/smoke`), which builds a small plate, walks its parameters and checks its volumes.

It ends with `done: read AGENTS.md next` when everything worked.

## 3. Finish

- Tell the user to restart their AI client so it loads the SolidCraft MCP server.
- Optional: the SolidCraft desktop app ([solidcraft.io/download](https://solidcraft.io/download)) lets the user watch the agent model live. In the app, turn on **Preferences → Assistant → Agents through MCP → Let AI agents connect**.
- Read [AGENTS.md](AGENTS.md). It is the agent's instructions from now on. If your tool doesn't read AGENTS.md by itself, load it as the project or system instructions.
- Tell the user that supplier CAD for screws and inserts is optional. They can download a part's STEP from the link in [hardware/INVENTORY.md](hardware/INVENTORY.md) and save it under the name it gives in `hardware/cad/`. The models work without it.
- Read [library/CATALOG.md](library/CATALOG.md) to see which reference models exist and what each is for.

## Existing installations

For an installed copy, do not clone over the current project. Follow [docs/agent-updates.md](docs/agent-updates.md) to check for updates and apply an approved safe fast-forward (or install to a separate folder). Once the latest AGENTS.md is loaded, future sessions check periodically and offer updates. Older copies need a one-time update first.

## If something fails

| Problem | Fix |
| --- | --- |
| `pip install` fails | Check the internet connection and Python version, then run the script again. |
| `tools/setup.py` hangs (seen in cloud containers) | Skip it and install the pinned CLI by hand: `python3 -m venv .venv && .venv/bin/pip install solidcraft==0.67.1` (match `requirements.txt`). The binary there is `.venv/bin/solidcraft`, not `solidcraft-cli`. The first run downloads the CLI once (about 159 MB). |
| MCP setup did not complete | Add it by hand: command `solidcraft-cli` (full path from the setup output), args `["mcp"]`. |
| No release download | Normal before the first release, or for a private repo without the `gh` CLI signed in. The script rebuilds the files instead. |
| Smoke test fails | Run `python3 tools/check_entry.py tests/smoke` and report its output to the user. Do not continue to model until it passes. |

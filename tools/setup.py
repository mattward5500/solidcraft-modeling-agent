#!/usr/bin/env python3
"""Set up this repo for a coding agent: one command, safe to run again.

  python3 tools/setup.py                      everything, MCP added to every installed AI client
  python3 tools/setup.py --client claude-code MCP added to that client only
  python3 tools/setup.py --no-mcp             leave AI client settings alone

Steps:
  1. Find the SolidCraft CLI, or install it into .venv/ from requirements.txt (the pinned version).
  2. Write SolidCraft's official agent skills, from that CLI, into .claude/skills/ in this repo.
  3. Add SolidCraft's MCP server to your AI client (solidcraft-cli mcp setup), unless --no-mcp.
  4. Get the model files (STEP and 3MF) for every library entry: download the latest release's
     library-assets.zip, or rebuild them from each entry's build.json if there is no release.
  5. Run the smoke test to prove the toolchain works.

Needs Python 3.10 or newer and an internet connection for the first run.
"""

from __future__ import annotations

import argparse
import io
import json
import os
import shutil
import subprocess
import sys
import urllib.request
import venv
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
VENV = ROOT / ".venv"
SKILLS = ("solidcraft-modeling", "solidcraft-editing", "solidcraft-checking", "solidcraft-mechanisms")
ASSET = "library-assets.zip"
CLIENTS = ("claude-code", "claude-desktop", "cursor", "opencode")


def say(message: str) -> None:
    print(f"[setup] {message}", flush=True)


def venv_bin() -> Path:
    return VENV / ("Scripts" if os.name == "nt" else "bin")


def find_cli() -> str | None:
    """The SolidCraft CLI: on PATH, in .venv, or named by SOLIDCRAFT_CLI."""
    named = os.environ.get("SOLIDCRAFT_CLI")
    if named and Path(named).exists():
        return named
    for name in ("solidcraft-cli", "solidcraft"):
        for folder in (venv_bin(), None):
            found = shutil.which(name, path=str(folder) if folder else None)
            if found:
                return found
    return None


def ensure_cli() -> str:
    cli = find_cli()
    if cli is None:
        say("SolidCraft CLI not found: installing it into .venv/ from requirements.txt")
        if not VENV.exists():
            venv.create(VENV, with_pip=True)
        python = venv_bin() / ("python.exe" if os.name == "nt" else "python")
        subprocess.run([str(python), "-m", "pip", "install", "-q", "-r", str(ROOT / "requirements.txt")], check=True)
        cli = find_cli()
        if cli is None:
            sys.exit("[setup] the solidcraft package installed but its command was not found")
    # The first call of the PyPI wrapper downloads its matching CLI once.
    done = subprocess.run([cli, "--version"], capture_output=True, text=True)
    if done.returncode:
        sys.exit(f"[setup] {cli} --version failed: {done.stderr.strip()}")
    say(f"SolidCraft CLI: {done.stdout.strip().splitlines()[-1]} ({cli})")
    os.environ["PATH"] = str(Path(cli).parent) + os.pathsep + os.environ.get("PATH", "")
    return cli


def skill_files(cli: str, name: str) -> list[str]:
    listing = subprocess.run([cli, "skill"], capture_output=True, text=True, check=True).stdout
    lines = listing.splitlines()
    for index, line in enumerate(lines):
        if line.strip() == name:
            for follow in lines[index + 1:]:
                if follow.strip().startswith("files:"):
                    return [f.strip() for f in follow.split(":", 1)[1].split(",")]
    return ["SKILL.md"]


def install_skills(cli: str) -> None:
    for name in SKILLS:
        target = ROOT / ".claude" / "skills" / name
        for file in skill_files(cli, name):
            args = [cli, "skill", name] if file == "SKILL.md" else [cli, "skill", name, file]
            text = subprocess.run(args, capture_output=True, text=True, check=True).stdout
            path = target / file
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(text)
    say(f"skills written to .claude/skills/: {', '.join(SKILLS)}")


def setup_mcp(cli: str, client: str | None) -> None:
    args = [cli, "mcp", "setup"] + (["--client", client] if client else [])
    done = subprocess.run(args, capture_output=True, text=True)
    output = (done.stdout + done.stderr).strip()
    if done.returncode:
        say(f"MCP setup did not complete: {output}")
        say("add it by hand: command `solidcraft-cli`, args `[\"mcp\"]` (see docs/solidcraft-reference.md)")
    else:
        say("MCP server added:\n" + output)


def repo_slug() -> str | None:
    done = subprocess.run(["git", "-C", str(ROOT), "remote", "get-url", "origin"], capture_output=True, text=True)
    url = done.stdout.strip().removesuffix(".git")
    for prefix in ("https://github.com/", "git@github.com:"):
        if url.startswith(prefix):
            return url[len(prefix):]
    return None


def download_assets() -> bool:
    """Unzip the latest release's library-assets.zip over library/. False when there is none."""
    slug = repo_slug()
    if not slug:
        return False
    if shutil.which("gh"):
        done = subprocess.run(["gh", "release", "download", "--repo", slug, "--pattern", ASSET, "--dir", str(ROOT),
                               "--clobber"], capture_output=True, text=True)
        if done.returncode == 0 and (ROOT / ASSET).exists():
            data = (ROOT / ASSET).read_bytes()
            (ROOT / ASSET).unlink()
            return unzip(data)
    try:
        with urllib.request.urlopen(f"https://api.github.com/repos/{slug}/releases/latest", timeout=30) as reply:
            release = json.load(reply)
        url = next(a["browser_download_url"] for a in release.get("assets", []) if a["name"] == ASSET)
        with urllib.request.urlopen(url, timeout=120) as reply:
            return unzip(reply.read())
    except Exception:  # no release, a private repo without gh, or no network
        return False


def unzip(data: bytes) -> bool:
    library = (ROOT / "library").resolve()
    with zipfile.ZipFile(io.BytesIO(data)) as archive:
        for member in archive.namelist():
            target = (library / member).resolve()
            if library not in target.parents:
                raise RuntimeError(f"refusing to unzip outside library/: {member}")
        archive.extractall(library)
    say(f"model files unzipped into library/ from the latest release's {ASSET}")
    return True


def get_assets() -> None:
    entries = sorted(p.parent for p in (ROOT / "library").glob("[!_]*/entry.json"))
    if not entries:
        say("the library has no entries yet: no model files to fetch")
        return
    if download_assets():
        return
    say("no release download available: rebuilding STEP and 3MF files from each build.json")
    subprocess.run([sys.executable, str(ROOT / "tools" / "check_entry.py"), "--export", "--all"], check=False)


def smoke_test() -> bool:
    done = subprocess.run([sys.executable, str(ROOT / "tools" / "check_entry.py"), str(ROOT / "tests" / "smoke")])
    return done.returncode == 0


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--client", choices=CLIENTS, help="add MCP to this AI client only (default: every one installed)")
    parser.add_argument("--no-mcp", action="store_true", help="do not change any AI client's settings")
    parser.add_argument("--no-assets", action="store_true", help="skip fetching the model files")
    args = parser.parse_args()
    if sys.version_info < (3, 10):
        sys.exit("[setup] needs Python 3.10 or newer")

    cli = ensure_cli()
    install_skills(cli)
    if args.no_mcp:
        say("MCP: skipped (--no-mcp)")
    else:
        setup_mcp(cli, args.client)
    if not args.no_assets:
        get_assets()
    subprocess.run([sys.executable, str(ROOT / "tools" / "hardware.py"), "status"], check=False)
    say("supplier STEP files are optional: download any listed above from its link into hardware/cad/")
    ok = smoke_test()
    say("done: read AGENTS.md next" if ok else "the smoke test failed: see the lines above")
    if not args.no_mcp:
        say("restart your AI client so it loads the SolidCraft MCP server")
    say("optional: install the SolidCraft desktop app from https://solidcraft.io/download to watch the agent model live")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())

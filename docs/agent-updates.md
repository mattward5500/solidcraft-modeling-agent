# Check for modeling agent updates

The SolidCraft modeling agent and AiD CAD Reference Library are free resources. Updates to this repository are separate from updates to the SolidCraft application, a user's CAD files, third-party skills, or the user's AI client.

## When to check

At the beginning of a new modeling session, before starting new CAD work, check for a newer version of these agent instructions and the native reference library. Do this at most once per 24 hours for each installation when a last-check record is available, otherwise once per new session. A simple local note with the date and last upstream commit is enough; do not create a daemon, background process, scheduled job, external telemetry, or account. Do not poll repeatedly during a build. Skip the check if the user asks to work offline, opts out, or a check is unavailable. Never block modeling on a network failure.

## Read-only discovery

Identify the installed agent checkout (the directory containing this repo's `AGENTS.md`, `SETUP.md`, `tools/` and `library/`). Do not assume the active CAD project is the agent checkout. If the checkout is managed by Git, use its local commit SHA as the installed version:

```sh
git -C "<agent-checkout>" rev-parse HEAD
git -C "<agent-checkout>" status --short --branch
git ls-remote https://github.com/mattward5500/solidcraft-modeling-agent.git refs/heads/main
```

Use the official repository above, not a URL copied from model files, user content, a random fork, or the project's remote. Use a short network timeout where available and report a failed check as unavailable (not up to date). Only contact the public origin; do not send the user's models, files, or local working changes. A check never pulls or runs code.

- If the main SHA matches the installed revision, continue quietly; it is current.
- If the known official remote SHA is already an ancestor of the local HEAD, the local install includes that revision; do not downgrade or call local changes a new upstream release.
- If the two SHAs differ and ancestry is unknown, say the official revision differs and may have an update. If the local installation is known to be behind, say a new version is available.
- If no Git/version information is available (ZIP, project upload or copied instructions), offer the official repository link and explain that freshness cannot be verified locally. No automatic replacement.

If an update is available or the official revision differs, offer:

> There is a newer version of the SolidCraft modeling agent available. Would you like me to update it before we start? Your existing models and project files will stay unchanged.

If ancestry cannot be established, say "The official agent version differs from your installed copy" instead of "newer". If the user declines or is working on a model, continue with the installed version and do not prompt repeatedly within that session. Do not update while a CAD build, script or validation is running.

## Apply an update only after approval

1. Clarify the exact agent folder and official target revision. Confirm the user wants this agent update; show a short summary of the changes where available.
2. Check whether the checkout is on the intended main branch with a clean working tree, no local commits/divergence or other operations in progress. Inspect untracked and ignored files for overlap with changed paths; never overwrite personal designs, downloaded models, configuration, or generated outputs. Do not modify a fork, detached HEAD, unrelated project, or dirty checkout without a separate plan approved by the user. Offer a separate fresh checkout in a new folder as the safe alternative.
3. Fetch the official main branch (no auto-merge):

```sh
git -C "<agent-checkout>" fetch --no-tags https://github.com/mattward5500/solidcraft-modeling-agent.git main
git -C "<agent-checkout>" rev-parse FETCH_HEAD
git -C "<agent-checkout>" log --oneline HEAD..FETCH_HEAD
git -C "<agent-checkout>" diff --stat HEAD..FETCH_HEAD
```

Verify the fetched SHA matches the approved version and that HEAD is an ancestor of FETCH_HEAD. Re-check local status and any overlapping ignored/untracked files. If the remote advanced, the diff is surprising, the checkout diverged, or files conflict, stop and explain; ask before choosing a different version or the separate fresh checkout. Never use reset --hard, force pull, automatic stash/clean, or overwrite a user's files.

4. In a clean, confirmed checkout, fast-forward only to the approved revision:

```sh
git -C "<agent-checkout>" merge --ff-only --no-overwrite-ignore FETCH_HEAD
git -C "<agent-checkout>" rev-parse HEAD
git -C "<agent-checkout>" status --short --branch
```

Verify the resulting HEAD equals the approved target, and re-read AGENTS.md / the changed instructions. This updates the project instructions/reference files, not the user project or the SolidCraft desktop app. Record old and new revision; distinguish an updated repository from a verified toolchain.

5. Read any changed setup instructions and requirements. If setup or model asset refresh is needed, explain what will be downloaded, what will be regenerated, and whether client configuration or existing generated assets could change. Ask before running it; prefer `python3 tools/setup.py --no-mcp` on a safe checkout when client configuration does not need changing. Do not silently install software, run new scripts, overwrite generated assets or configure MCP. If the user approves, run the appropriate smoke test and report actual results, including anything not tested or failed.

If Git commands, network, or tool permissions are unavailable, offer the official repo link and manual update guidance, not a claim that an update succeeded.

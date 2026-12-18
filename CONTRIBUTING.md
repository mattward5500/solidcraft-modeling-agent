# Working on this repo

## Add a library entry

```sh
python3 tools/new_entry.py screw-and-insert-bosses "Screw and insert bosses"
# write library/screw-and-insert-bosses/build.json from scratch
# fill entry.json: use_for build types, take_from_it, parameters with ranges, checks, hardware, sources
python3 tools/check_entry.py --export library/screw-and-insert-bosses
python3 tools/build_index.py
```

Rules:

- Name each entry for what it is, in plain lower-case words joined by hyphens (`screw-top-jar`, not a code or number). The folder name is the entry's `id` and the stem of its design files.
- Model from scratch. Never copy geometry, files or feature sequences from third-party datasets or other people's models. Cite every datasheet used in `entry.json` `sources`.
- `build.json` is the source. Never hand-edit the committed `<folder name>.json`, `.step` or `preview.png`: regenerate them with `--export`.
- Every parameter has `min`, `max` and `default` in `entry.json`, and the same range in its SolidCraft comment.
- Every check's expected value is worked out by hand or from a reviewed build, with a `note` saying how.
- Status moves `draft` → `validated_cad` (check_entry passes) → `print_tested` (a print was measured; record the results in the README). Never skip a step.
- Record the SolidCraft version in `built_with`. After a SolidCraft upgrade, run `python3 tools/check_entry.py --all` and fix what breaks.

## Change the agent docs

Keep `AGENTS.md` and `docs/` consistent: a rule lives in one place and the others link to it. Check a SolidCraft command against `solidcraft-cli commands --id <command>` before documenting it.

## Release the model files

STEP and 3MF exports are kept out of git and shipped as one zip per release:

```sh
python3 tools/check_entry.py --export --all
python3 tools/package_assets.py        # writes dist/library-assets.zip
```

Create a GitHub release (for example `library-v1`) and attach `dist/library-assets.zip`. `tools/setup.py` downloads the latest release's copy.

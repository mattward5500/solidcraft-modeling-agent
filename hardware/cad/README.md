# Supplier CAD (local only)

Downloaded supplier STEP files go here, named `<part number>.step` as `hardware/inventory.json` lists them. Everything in this folder except this file is ignored by git, because supplier CAD terms (McMaster-Carr's among them) do not allow redistributing the files.

Run `python3 tools/hardware.py status` to see which files you have and where to download the rest.

# Rendering handoff

Use this only when the user asks for images of a built model. Rendering never replaces validation: a clean image is not evidence for any check.

## Before rendering

- Render from a named, saved revision of the design, or from a separate visual copy. Do not change the engineering design to get a better picture.
- Record the revision, the configuration row that is active, the validation status (draft, validated in CAD, print-tested) and any finish requirements the user gave (color, material, texture).
- Assign looks with `appearance.assign` or the render library (`render.library.appearance.apply`). Appearance changes are not geometry changes, but keep them in the visual copy when the engineering file must stay clean.

## Quick views

For review images, `solidcraft-cli snapshot <design> --out view.png --view iso` (or `front`, `back`, `top`, a saved view, or `--camera`) renders the CAD view. `--section z=27` cuts the model to show the inside, and `--labels bodies` names the parts.

## Product images

SolidCraft's Render workspace makes product images with materials, studio lights and HDR environments. Over MCP the render jobs run through `execute`:

1. `render.preflight` checks the request and its settings.
2. `render.start` starts a job and returns a job id `{session, serial, generation}`. Keep all three fields.
3. `render.status` reports progress without waiting.
4. `render.export` writes the finished PNG for that exact job.

Set the camera with `render.camera.fit` or `render.camera.set`, the environment with `render.environment.set` or `render.library.environment.apply`, and lights with `render.library.studio.apply` or `render.lights.add`. Each command's parameters: `solidcraft-cli commands --id <command>`. Details: [render jobs](https://github.com/tangency-labs/solidcraft/blob/main/docs/render-jobs.md).

## Delivery

Confirm what was actually exported: file names, pixel size, the design revision and configuration rendered, and the camera views. Look at each image before handing it over.

# Optional contribution after delivery

After every completed model, finish the normal delivery and validation report first, then offer:

> Would you like to contribute this model to the AI Design Studio CAD Reference Library to help other designers? This is and will remain a free resource.

The contribution is voluntary. The destination is the separate public [AiD CAD Reference Library](https://github.com/mattward5500/aid-cad-reference-library), not the working SolidCraft project. Read its current [contribution guide](https://github.com/mattward5500/aid-cad-reference-library/blob/main/CONTRIBUTING.md). Nothing is submitted unless the user explicitly agrees. Never send private models or drawings, or ask users to contribute if they have declined for this job.

## Prepare locally

If the user is interested, create a separate sanitized package following the library's required file list: original editable SolidCraft design, rebuildable command recipe, STEP, 3MF where relevant, preview, design intent, dimensions and ranges, reusable pattern, references, component and assembly notes, and real validation evidence/limitations. Do not alter their working model. Separate hardware envelopes from printable parts, exclude supplier CAD and third-party models, strip unnecessary embedded metadata, secrets, personal details, source images and machine paths. Check licensing and provenance. Mark failures or unrun checks clearly; do not fabricate results or label a pending candidate validated.

Show the user the exact model, files, destination, preferred attribution, and explain that a public PR or public issue and fork can be read by anyone before acceptance. Ask them to confirm that they have the rights, that the listed files can be published, and that their original contribution can be shared under **CC BY-NC 4.0**. This is a separate permission for this model; their earlier request to build or export it is not sufficient. If they decline, stop and keep the model local.

## Open a review request after approval

Preferred: use the user's existing GitHub authentication and `gh` CLI (or equivalent authorized GitHub tools). Use a separate scratch checkout; do not push their model to their normal working repository or add it to the SolidCraft agent's native catalog.

1. Run `gh auth status`. If not signed in, ask the user to sign in; do not enter or expose credentials. If a suitable fork already exists, reuse it.
2. Fork `mattward5500/aid-cad-reference-library` into the user's own GitHub account, using the approved public destination, and clone into the scratch location. Start a uniquely named `contribution/<model-id>` branch from current upstream `main` (not an old fork branch).
3. Copy only approved files to `submissions/<model-id>/`; stage only that directory. Inspect the staged file list and diff, verify hashes/exports and size, and commit. Do not include unrelated files, scripts that access secrets, or catalog changes.
4. Push that branch to the contributor's fork; create a PR targeting `mattward5500/aid-cad-reference-library:main`, subject `[Model submission] <name>`. Fill the PR template with reusable pattern, CAD version, actual check results, limitations, credit, and rights/CC BY-NC declaration explicitly approved by the user. Use a descriptive body and link to the files. For example, after staging and committing approved content, run `gh pr create --repo mattward5500/aid-cad-reference-library --base main --head <github-user>:contribution/<model-id> --title "[Model submission] <name>" --body-file <reviewed-pr-body.md>`.
5. Verify the PR URL and state, then tell the user the contribution is pending maintainer review. No auto-merge, acceptance or publication into the library.

If authenticated PR creation isn't possible, offer to prepare a local ZIP and take the user to the [GitHub submission form](https://github.com/mattward5500/aid-cad-reference-library/issues/new?template=model-submission.yml). The user can attach that ZIP or approve an existing public package link. Submit the form only with their explicit permission. A prepared ZIP or opened form without a created issue/PR is not a submitted model.

## Review boundary

The AiD library maintainers review the request and decide whether the candidate is useful, original, reproducible and appropriately licensed. Pending submissions never affect the accepted CAD library, the searchable native reference index, or published model exports. Only maintainers curate accepted entries, credit contributors, and release a new library version. The separate AiD library is CC BY-NC; submissions do not automatically become commercially reusable native SolidCraft examples.

# Portfolio project and workbench integration

Use `projects/<id>/` for a named project. Its directory contains its own source, build entry points, tests, licenses, and evidence. Register each import in [the project catalog](projects/catalog.json) using `portfolio.project-catalog.v1`.

| Field | Meaning |
| --- | --- |
| `id` | Stable, human-recognizable project ID used in the launcher URL |
| `label` | A short description of the project |
| `path` | Project directory relative to the destination repository root |
| `source` | Public destination source URL |
| `workbench` | Verified browser entry point, or null for a source-only project |

The [shared launcher](https://giodl73-repo.github.io/NETWORK/) uses the catalog to route browsers to independently built project workbenches. Keep the project's inputs, Rust/WASM module, evidence, and outputs together. A browser release needs an accessible title, a readiness or error state, and reproducible scenario or build provenance. Preserve existing workspace boundaries, source access rules, share URLs, and downloads.

For a cutover, pin the source tree, exercise the original project checks from the new directory, and verify the public route and one representative interaction. For a reusable crate, also exercise an existing downstream consumer. Record exceptions before declaring the cutover complete.

## Shared operating rules

Follow the [portfolio project-hosting standard](https://github.com/giodl73-repo/giodl73-repo/blob/main/docs/project-hosting-standard.md). Keep the [project index](projects/README.md), [catalog data](projects/catalog.json), and [review roles](.roles/ROLE.md) in sync. Record the validation command, source revision, result, and outstanding evidence for changed public contracts.

## Workbench and research acceptance

Apply [CHARTER's workbench contract](https://github.com/giodl73-repo/CHARTER/blob/main/contracts/workbenches.md)
to browser releases. Record the public route, fixture, expected finding,
tested revision, build receipt, commands, and observed evidence.

- Open the launcher and standalone route at mobile width. Use the keyboard
  to run a representative validation or comparison with the published runtime.
- Exercise an invalid input and recovery. Check that stale downloads are
  unavailable and compare the recovered export with the native result.
- Record the origin and publication scope of the fixture and output.
  For a historical claim, trace the relevant citation and reuse terms through
  the owning source record. Report what the validator established and what
  remains a matter for source and editorial review.

The [LUCIA record](projects/acceptance/lucia.md) demonstrates the browser
workflow. For a source-only project, use a reproducible claim, record
inspection, or artifact build with its owning entry point and source rights.

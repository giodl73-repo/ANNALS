# DUCHY membership and acceptance

This host-owned record points to the [project entry point](../duchy/README.md) and
retains the project's own review and verification responsibilities.

| Requirement | Fixture and exact steps | Expected outcome | Observed outcome and evidence |
|---|---|---|---|
| One useful task | Run the documented manifest inspection against data/staging/example.manifest. | The command reports the supplied import manifest. | Passed. The manifest reported three candidates, one pending, one reviewed, one rejected, and zero promoted. |
| One failure and recovery | Use a missing manifest path, then rerun with the documented example. | The corrected path produces an inspection result for the example. | Passed. A missing path returned an error. The documented manifest returned the identical summary on retry. |

Tested revision: ANNALS `cca249e0b0b9292286f423f98da6c21ae73ffd4b`, project tree `eb591632c11baa84336ca83c17ca8cb663c75176`.
Reviewer and review date: Automated portfolio replay, 2026-12-15 on Windows.
Decision and open evidence: The read-only fixture verifies manifest inspection and recovery.

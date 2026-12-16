# RUINS membership and acceptance

This host-owned record points to the [project entry point](../ruins/README.md) and
retains the project's own review and verification responsibilities.

| Requirement | Fixture and exact steps | Expected outcome | Observed outcome and evidence |
|---|---|---|---|
| One useful task | From `projects/ruins`, run `pwsh -NoProfile -File scripts/validate-publication-package.ps1 -Path research/publications/panel-epistemology-of-ruins`. | The retained package passes the required-file check. | Exit 0, `valid: true`, 12 required files and zero findings. |
| One failure and recovery | Run the same validator on `fixtures/proof-depth/incomplete-publication`, then rerun the retained package. | The incomplete package yields structured diagnostics and the retained package remains valid. | Exit 1 with `valid: false` and 11 `missing-package-file` findings. The restored selection reproduced the original valid JSON byte for byte. |

Tested revision: ANNALS `904dff54e62e0818fb29a0e5d56ca05805294d26`, RUINS tree `f7de7c70feddd7f8f23efc28a2b5c5a127d6b326`.
Reviewer and review date: Automated PowerShell replay, December 16, 2026 UTC.
Decision and open evidence: The retained package meets the documented
structural requirements. Historical claims, source interpretation, and
publication approval remain with the RUINS review panel.

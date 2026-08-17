# RUINS proof-depth validation

The validator checks only the publication-package files already required by
`skills\ruins-paper\SKILL.md`. It does not score research claims or replace the
RUINS role panel.

```powershell
.\scripts\validate-publication-package.ps1 -Path research\publications\panel-epistemology-of-ruins
.\scripts\validate-publication-package.ps1 -Path fixtures\proof-depth\incomplete-publication
```

The publication-ready method package returns `valid: true`. The intentionally
incomplete fixture exits 1 with structured `missing-package-file` findings.

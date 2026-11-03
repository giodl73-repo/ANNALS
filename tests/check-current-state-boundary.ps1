$ErrorActionPreference = "Stop"

$repoRoot = Split-Path -Parent $PSScriptRoot

function Read-RepoFile {
    param([string]$Path)
    $fullPath = Join-Path $repoRoot $Path
    if (-not (Test-Path -LiteralPath $fullPath)) {
        throw "Missing required file: $Path"
    }
    Get-Content -LiteralPath $fullPath -Raw
}

function Assert-Contains {
    param(
        [string]$Content,
        [string]$Needle,
        [string]$Label
    )
    $normalizedContent = ($Content -split '\s+') -join ' '
    $normalizedNeedle = ($Needle -split '\s+') -join ' '
    if (-not $normalizedContent.Contains($normalizedNeedle)) {
        throw "$Label missing expected text: $Needle"
    }
}

$agents = Read-RepoFile "AGENTS.md"
$readme = Read-RepoFile "README.md"
$current = Read-RepoFile "docs/vtrace/CURRENT_STATE.md"
$vtraceReadme = Read-RepoFile "docs/vtrace/README.md"
$review = Read-RepoFile "docs/vtrace/REVIEW.md"
$stage = Read-RepoFile "docs/vtrace/STAGE_EXECUTION.md"
$evidence = Read-RepoFile "docs/vtrace/EVIDENCE.md"
$sourceCustody = Read-RepoFile "source-custody/README.md"
$report = Read-RepoFile "reports/candidate-latin-english-100/README.md"
$pitfalls = Read-RepoFile ".pitfall/lexis-pitfalls.md"
$invariants = Read-RepoFile ".pitfall/lexis-invariants.md"
$roles = Read-RepoFile ".roles/ROLE.md"
$boundaries = Read-RepoFile "docs/pitfall-boundaries.v1.json"

Assert-Contains $agents "docs/vtrace/CURRENT_STATE.md" "AGENTS current-state route"
Assert-Contains $agents "current-status bridge" "AGENTS current-state route"
Assert-Contains $readme "Treat older settled VTRACE foundation statements" "README historical boundary"
Assert-Contains $readme "not current repo status" "README current-state warning"

Assert-Contains $current "This note closes the historical-governance/current-implementation gap" "current bridge purpose"
Assert-Contains $current "LEXIS now has a Rust workspace" "current implementation state"
Assert-Contains $current "lexis-cli" "current implementation state"
Assert-Contains $current "implementation scaffold" "current implementation state"
Assert-Contains $current "The first" "current source state"
Assert-Contains $current "scribere" "current source state"
Assert-Contains $current "source pointers are accepted for bounded pointer-only slice use" "current source state"
Assert-Contains $current "Chronicle output is a review preview, not publication" "current chronicle boundary"
Assert-Contains $current "Do not delete those historical statements" "current historical custody"
Assert-Contains $current "Current implementation evidence does not make LEXIS release-ready" "current release boundary"

Assert-Contains $vtraceReadme "historical docs-first foundation" "VTRACE README historical claim"
Assert-Contains $vtraceReadme "CURRENT_STATE.md" "VTRACE README current bridge"
Assert-Contains $review "Historical-status note" "review historical note"
Assert-Contains $review "Do not use this paragraph alone as current repo status" "review current-state warning"
Assert-Contains $stage "Current-State Boundary" "stage current-state boundary"
Assert-Contains $stage "Use" "stage current-state route"
Assert-Contains $stage "CURRENT_STATE.md" "stage current-state route"
Assert-Contains $stage "EVIDENCE.md" "stage current-state route"
Assert-Contains $stage "current repo status" "stage current-state route"

Assert-Contains $evidence "EVID-050" "evidence implementation rows"
Assert-Contains $evidence "lexis-cli" "evidence CLI commands"
Assert-Contains $sourceCustody "accepted_for_slice" "source accepted pointer state"
Assert-Contains $report "validation result: 0 valid, 100 invalid by design" "candidate batch fail-closed report"

Assert-Contains $pitfalls "## LEXIS-PF-05: Historical Governance Text Lags Current Implementation" "pitfall section"
Assert-Contains $pitfalls "**Status:** MITIGATED" "pitfall status"
Assert-Contains $pitfalls "tests/check-current-state-boundary.ps1" "pitfall retained test"
Assert-Contains $invariants "Historical VTRACE Does Not Override Current State" "current-state invariant"
Assert-Contains $roles "Current-state VTRACE bridge" "role PITFALL gate"
Assert-Contains $boundaries '"schema": "pitfall-boundaries.v1"' "boundary schema"
Assert-Contains $boundaries "historical-vtrace-is-not-current-implementation-status" "boundary rule"
Assert-Contains $boundaries "Current onboarding, portfolio scoring, and implementation summaries must use docs/vtrace/CURRENT_STATE.md" "boundary current-state route"

Write-Output "LEXIS current-state boundary checks passed"

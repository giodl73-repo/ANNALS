param(
  [Parameter(Mandatory = $true)]
  [string]$Path
)

$ErrorActionPreference = "Stop"
$repoRoot = Split-Path -Parent $PSScriptRoot
$packagePath = if ([IO.Path]::IsPathRooted($Path)) {
  $Path
} else {
  Join-Path $repoRoot $Path
}
$requiredFiles = @(
  "README.md",
  "_panel.yaml",
  "plan.md",
  "paper.md",
  "source-map.md",
  "chronology.md",
  "claim-audit.md",
  "refusal-register.md",
  "cultural-memory.md",
  "sibling-boundary.md",
  "reviews\ROLE_REVIEW.md",
  "reviews\SCORECARD.md"
)
$findings = [Collections.Generic.List[object]]::new()

if (-not (Test-Path -LiteralPath $packagePath -PathType Container)) {
  $findings.Add([ordered]@{
    code = "missing-package"
    path = $Path
    message = "publication package directory does not exist"
  })
} else {
  foreach ($requiredFile in $requiredFiles) {
    if (-not (Test-Path -LiteralPath (Join-Path $packagePath $requiredFile) -PathType Leaf)) {
      $findings.Add([ordered]@{
        code = "missing-package-file"
        path = $requiredFile
        message = "required RUINS publication file is missing"
      })
    }
  }
}

$report = [ordered]@{
  schema = "ruins.publication-package-validation.v1"
  package = $Path
  valid = $findings.Count -eq 0
  requiredFileCount = $requiredFiles.Count
  findingCount = $findings.Count
  findings = @($findings)
}
$report | ConvertTo-Json -Depth 5
if (-not $report.valid) {
  exit 1
}

# Run the five B-lane gates on one or more packages.
#
#   .\skills\cf-ideation-opt\verify.ps1                          # every package in handoff\algo\stages\b
#   .\skills\cf-ideation-opt\verify.ps1 mapf-dense-formation      # named packages under the stage dir
#   .\skills\cf-ideation-opt\verify.ps1 C:\path\to\pkg            # or explicit package paths
#
# Exit code 0 means every package is ready to submit. Anything else means do not submit.

param([Parameter(ValueFromRemainingArguments = $true)][string[]]$Targets)

$ErrorActionPreference = "Stop"
$root = Resolve-Path (Join-Path $PSScriptRoot "..\..")
$stage = Join-Path $root "handoff\algo\stages\b"
$py = (Get-Command python -ErrorAction SilentlyContinue)
if (-not $py) { throw "no python on PATH" }

if (-not $Targets -or $Targets.Count -eq 0) {
  $Targets = @(Get-ChildItem $stage -Directory |
    Where-Object {
      $_.Name -notin @("accepted", "submitted", "stopped", "held") -and
      (Test-Path (Join-Path $_.FullName "task.toml"))
    } | Select-Object -ExpandProperty FullName)
}
if ($Targets.Count -eq 0) { throw "no package with task.toml under $stage" }

$failed = @()
$ran = 0
foreach ($target in $Targets) {
  $pkg = if (Test-Path $target) { (Resolve-Path $target).Path } else { Join-Path $stage $target }
  if (-not (Test-Path (Join-Path $pkg "task.toml"))) { Write-Host "skip (no task.toml): $target"; continue }
  $ran++
  Write-Host "===== $([System.IO.Path]::GetFileName($pkg)) ====="
  Get-ChildItem $pkg -Recurse -Directory -Filter "__pycache__" -ErrorAction SilentlyContinue |
    ForEach-Object { Remove-Item $_.FullName -Recurse -Force }

  & $py.Source -B (Join-Path $root "tools\tb200b\opt_controls.py") $pkg --strict
  if ($LASTEXITCODE -ne 0) { $failed += $pkg; continue }
  & $py.Source -B (Join-Path $root "tools\tb200b\preflight_package.py") $pkg --json | Out-Null
  if ($LASTEXITCODE -ne 0) { $failed += $pkg; continue }
  & $py.Source -B (Join-Path $root "tools\tb200b\operators.py") lint $pkg | Out-Null
  if ($LASTEXITCODE -ne 0) { $failed += $pkg; continue }
  & $py.Source -B (Join-Path $root "tools\tb200b\visibility_check.py") $pkg --quiet | Out-Null
  if ($LASTEXITCODE -ne 0) { $failed += $pkg; continue }
  & $py.Source -B (Join-Path $root "tools\tb200b\check_gate_consistency.py") $pkg | Out-Null
  if ($LASTEXITCODE -ne 0) { $failed += $pkg; continue }
}

if ($failed.Count) {
  Write-Host ("RED: " + (($failed | ForEach-Object { Split-Path $_ -Leaf }) -join ", "))
  exit 1
}
Write-Host "green: $ran package(s)"
exit 0

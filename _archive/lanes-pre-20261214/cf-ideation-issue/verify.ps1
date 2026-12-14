# Run the seven E-line gates on one or more packages.
#
#   .\skills\cf-ideation-issue\verify.ps1                       # every package in the stage dir
#   .\skills\cf-ideation-issue\verify.ps1 rtd-lead-cache         # named packages only
#   .\skills\cf-ideation-issue\verify.ps1 -Quick rtd-lead-cache  # one replay per route instead of 20
#
# Exit code 0 means every package is ready to submit. Anything else means do not submit.

param([switch]$Quick, [Parameter(ValueFromRemainingArguments = $true)][string[]]$Names)

$ErrorActionPreference = "Stop"
$root = Resolve-Path (Join-Path $PSScriptRoot "..\..")
$stage = Join-Path $root "handoff\sysdebug\stages\e"
$gate = Join-Path $stage "_notes\e_gate.py"
if (-not (Test-Path $gate)) { throw "e_gate not found: $gate" }

$python = (Get-Command python -ErrorAction SilentlyContinue)
if (-not $python) { throw "no python on PATH" }

if (-not $Names -or $Names.Count -eq 0) {
  $Names = @(Get-ChildItem $stage -Directory |
    Where-Object { $_.Name -notlike "_*" -and (Test-Path (Join-Path $_.FullName "task.toml")) } |
    Select-Object -ExpandProperty Name)
}
if ($Names.Count -eq 0) { throw "no package with task.toml under $stage" }

$failed = @()
$ran = 0
foreach ($name in $Names) {
  $pkg = if (Test-Path $name) { (Resolve-Path $name).Path } else { Join-Path $stage $name }
  if (-not (Test-Path (Join-Path $pkg "task.toml"))) { Write-Host "skip (no task.toml): $name"; continue }
  $ran++
  $arguments = @("-B", $gate, $pkg)
  if ($Quick) { $arguments += "--quick" }
  & $python.Source @arguments
  if ($LASTEXITCODE -ne 0) { $failed += $name }
}

if ($failed.Count) { Write-Host ("RED: " + ($failed -join ", ")); exit 1 }
Write-Host "green: $ran package(s)"
exit 0

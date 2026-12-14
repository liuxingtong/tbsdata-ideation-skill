# Run the four D-line gates on one or more packages.
#
#   .\skills\cf-ideation-bench\verify.ps1                          # every package in handoff/algo/stages/d
#   .\skills\cf-ideation-bench\verify.ps1 xl-cvrp-1800-bottleneck  # named packages only
#
# Exit code 0 means every package passed controls / preflight / operators / visibility.

param([Parameter(ValueFromRemainingArguments = $true)][string[]]$Names)

$ErrorActionPreference = "Stop"
$root = Resolve-Path (Join-Path $PSScriptRoot "..\..")
$pipe = Join-Path $root "tools\tb200b\pipe_d.py"
$stage = Join-Path $root "handoff\algo\stages\d"
if (-not (Test-Path $pipe)) { throw "pipeline not found: $pipe" }

$python = (Get-Command python -ErrorAction SilentlyContinue)
if (-not $python) { throw "no python on PATH" }

$env:TB200_LEDGER = Join-Path $root "handoff\algo\ledger-d.json"
$targets = if ($Names) { $Names } else { Get-ChildItem $stage -Directory | ForEach-Object Name }

$fail = 0
foreach ($target in $targets) {
    $pkg = if (Test-Path $target) { (Resolve-Path $target).Path } else { Join-Path $stage $target }
    & $python.Source -B $pipe check $pkg
    if ($LASTEXITCODE -ne 0) { $fail = 1 }
}
exit $fail

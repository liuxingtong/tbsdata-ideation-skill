# Run the five gates on one or more packages.
#
#   .\skills\cf-ideation-record\verify.ps1                        # every package in the stage dir
#   .\skills\cf-ideation-record\verify.ps1 steel-coil-storage     # only the named packages
#
# Exit code 0 means every package is ready to submit. Anything else means do not submit.

param([Parameter(ValueFromRemainingArguments = $true)][string[]]$Names)

$ErrorActionPreference = "Stop"
$root = Resolve-Path (Join-Path $PSScriptRoot "..\..")
$pipeline = Join-Path $root "handoff\algo\stages\c\_shared\pipeline.py"
if (-not (Test-Path $pipeline)) { throw "pipeline not found: $pipeline" }

$python = (Get-Command python -ErrorAction SilentlyContinue)
if (-not $python) { throw "no python on PATH" }

$arguments = @("-B", $pipeline, "check") + $Names
& $python.Source @arguments
exit $LASTEXITCODE

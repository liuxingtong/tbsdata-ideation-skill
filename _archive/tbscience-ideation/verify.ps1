param(
    [Parameter(Mandatory = $true)][string]$Package
)
$ErrorActionPreference = "Continue"
$here = $PSScriptRoot
$env:PYTHONIOENCODING = "utf-8"
$py = if ($env:PYTHON) { $env:PYTHON } else { "python" }
$fail = 0

function Step($name, $script, $extra) {
    Write-Host "--- $name" -ForegroundColor Cyan
    & $py "-B" (Join-Path $here "tools\$script") $Package @extra
    if ($LASTEXITCODE -ne 0) {
        Write-Host "    FAILED: $name" -ForegroundColor Red
        $script:fail = 1
    }
}

Step "preflight (structure, toml, artifacts, leaks)" "preflight_package.py" @()
Step "visibility (agent-visible boundary, both directions)" "visibility_check.py" @("--quiet")
Step "calibration table (must be byte-stable)" "render_docs.py" @("--check")

if ($fail -ne 0) {
    Write-Host "VERDICT: do not submit until the failing step is fixed" -ForegroundColor Red
    exit 1
}
Write-Host "VERDICT: all three gates pass; safe to send" -ForegroundColor Green

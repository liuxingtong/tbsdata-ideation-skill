#!/usr/bin/env bash
# Run the three gates on one package. Exit 1 means: do not submit.
set -u
here="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
pkg="${1:?usage: verify.sh <package-dir>}"
py="${PYTHON:-python3}"
fail=0

run() {
    echo "--- $1"
    shift
    if ! "$py" -B "$@" "$pkg"; then
        echo "    FAILED"
        fail=1
    fi
}

run "preflight (structure, toml, artifacts, leaks)" "$here/tools/preflight_package.py"
run "visibility (agent-visible boundary, both directions)" "$here/tools/visibility_check.py" --quiet
run "calibration table (must be byte-stable)" "$here/tools/render_docs.py" --check

if [ "$fail" -ne 0 ]; then
    echo "VERDICT: do not submit until the failing step is fixed"
    exit 1
fi
echo "VERDICT: all three gates pass; safe to send"

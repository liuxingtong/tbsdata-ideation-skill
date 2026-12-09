#!/bin/sh
# Run the seven E-line gates on one or more packages.
#
#   sh skills/cf-ideation-issue/verify.sh                       # every package in the stage dir
#   sh skills/cf-ideation-issue/verify.sh rtd-lead-cache        # named packages only
#   sh skills/cf-ideation-issue/verify.sh --quick rtd-lead-cache
#
# Exit code 0 means every package is ready to submit.
set -eu
root="$(cd "$(dirname "$0")/../.." && pwd)"
stage="$root/handoff/sysdebug/stages/e"
gate="$stage/_notes/e_gate.py"
[ -f "$gate" ] || { echo "e_gate not found: $gate" >&2; exit 2; }

quick=""
if [ "${1:-}" = "--quick" ]; then quick="--quick"; shift; fi
if [ "$#" -eq 0 ]; then
  set -- $(cd "$stage" && ls -d */ 2>/dev/null | sed 's#/$##' | grep -v '^_')
fi
[ "$#" -gt 0 ] || { echo "no package with task.toml under $stage" >&2; exit 2; }

failed=""
ran=0
for name in "$@"; do
  pkg="$name"
  [ -d "$pkg" ] || pkg="$stage/$name"
  [ -f "$pkg/task.toml" ] || { echo "skip (no task.toml): $name"; continue; }
  ran=$((ran + 1))
  python3 -B "$gate" "$pkg" $quick || failed="$failed $name"
done

[ -z "$failed" ] || { echo "RED:$failed" >&2; exit 1; }
echo "green: $ran package(s)"

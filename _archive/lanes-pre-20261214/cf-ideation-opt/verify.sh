#!/bin/sh
# Run the four B-lane gates on one or more packages.
#
#   sh skills/cf-ideation-opt/verify.sh                          # every package in handoff/algo/stages/b
#   sh skills/cf-ideation-opt/verify.sh mapf-dense-formation      # named packages under the stage dir
#   sh skills/cf-ideation-opt/verify.sh /path/to/pkg             # or explicit package paths
#
# Exit code 0 means every package is ready to submit.
set -eu

root="$(cd "$(dirname "$0")/../.." && pwd)"
stage="$root/handoff/algo/stages/b"

if [ "$#" -eq 0 ]; then
  set -- $(find "$stage" -maxdepth 2 -name task.toml -printf '%h\n' 2>/dev/null || true)
fi
if [ "$#" -eq 0 ]; then
  echo "no package with task.toml under $stage" >&2
  exit 2
fi

failed=""
ran=0
for target in "$@"; do
  case "$target" in
    /*) pkg="$target" ;;
    *) pkg="$stage/$target" ;;
  esac
  if [ ! -f "$pkg/task.toml" ]; then
    echo "skip (no task.toml): $target"
    continue
  fi
  ran=$((ran + 1))
  echo "===== $(basename "$pkg") ====="
  find "$pkg" -type d -name __pycache__ -prune -exec rm -rf {} + 2>/dev/null || true

  if ! python -B "$root/tools/tb200b/opt_controls.py" "$pkg" --strict; then
    failed="$failed $(basename "$pkg")"; continue
  fi
  if ! python -B "$root/tools/tb200b/preflight_package.py" "$pkg" --json >/dev/null; then
    failed="$failed $(basename "$pkg")"; continue
  fi
  if ! python -B "$root/tools/tb200b/operators.py" lint "$pkg" >/dev/null; then
    failed="$failed $(basename "$pkg")"; continue
  fi
  if ! python -B "$root/tools/tb200b/visibility_check.py" "$pkg" --quiet >/dev/null; then
    failed="$failed $(basename "$pkg")"; continue
  fi
done

if [ -n "$failed" ]; then
  echo "RED:$failed"
  exit 1
fi
echo "green: $ran package(s)"
exit 0

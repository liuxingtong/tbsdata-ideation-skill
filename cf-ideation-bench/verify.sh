#!/bin/sh
# Run the four D-line gates on one or more packages.
#
#   sh skills/cf-ideation-bench/verify.sh                          # every package in handoff/algo/stages/d
#   sh skills/cf-ideation-bench/verify.sh xl-cvrp-1800-bottleneck  # named packages only
#
# Exit code 0 means every package passed controls / preflight / operators / visibility.
set -u

root=$(CDPATH= cd -- "$(dirname -- "$0")/../.." && pwd)
stage="$root/handoff/algo/stages/d"
export TB200_LEDGER="$root/handoff/algo/ledger-d.json"

if [ "$#" -gt 0 ]; then
    targets="$*"
else
    targets=$(ls "$stage")
fi

fail=0
for target in $targets; do
    if [ -d "$target" ]; then
        pkg="$target"
    else
        pkg="$stage/$target"
    fi
    python3 -B "$root/tools/tb200b/pipe_d.py" check "$pkg" || fail=1
done
exit "$fail"

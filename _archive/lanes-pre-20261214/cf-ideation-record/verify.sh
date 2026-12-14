#!/bin/sh
# Run the five gates on one or more packages.
#
#   sh skills/cf-ideation-record/verify.sh                     # every package in the stage dir
#   sh skills/cf-ideation-record/verify.sh steel-coil-storage  # only the named packages
#
# Exit code 0 means every package is ready to submit.
set -eu
root="$(cd "$(dirname "$0")/../.." && pwd)"
exec python3 -B "$root/handoff/algo/stages/c/_shared/pipeline.py" check "$@"

#!/bin/bash
set -euo pipefail
args=(--task /tests --output /logs/verifier)
if [ -f /tests/definition/references/reference.mp4 ]; then
    args+=(--reference /tests/definition/references/reference.mp4)
elif [ -f /tests/definition/reference.mp4 ]; then
    args+=(--reference /tests/definition/reference.mp4)
fi
clay-harbor-verify "${args[@]}"

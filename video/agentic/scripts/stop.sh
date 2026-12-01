#!/usr/bin/env bash
set -euo pipefail
if [[ $# -ne 1 ]]; then echo "Usage: bash scripts/stop.sh RUN_DIR"; exit 2; fi
mkdir -p -- "$1"
touch -- "$1/STOP_REQUESTS"
echo "Stop requested. New API calls will stop; already in-flight calls may finish. Remove STOP_REQUESTS only when explicitly resuming."

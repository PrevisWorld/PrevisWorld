#!/usr/bin/env bash
set -euo pipefail
package_dir="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/.." && pwd)"
venv_dir="${V2V_VENV_DIR:-$package_dir/.venv}"
python3 -m venv "$venv_dir"
"$venv_dir/bin/python" -m pip install -r "$package_dir/requirements.txt"
echo "Python environment ready: $venv_dir"
echo "Also required on PATH: ffmpeg, ffprobe, curl; a TrueType font."

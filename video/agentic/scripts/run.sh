#!/usr/bin/env bash
set -euo pipefail
package_dir="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/.." && pwd)"
venv_dir="${V2V_VENV_DIR:-$package_dir/.venv}"
python_bin="${V2V_PYTHON:-$venv_dir/bin/python}"
exec "$python_bin" -u "$package_dir/scripts/evaluate.py" run "$@"

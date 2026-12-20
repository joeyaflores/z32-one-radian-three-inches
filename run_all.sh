#!/usr/bin/env bash
# Usage: ./run_all.sh [script ...]   e.g. ./run_all.sh geometry
# Runs each script in scripts/ (all of them by default) and writes its output to results/<name>.txt.
set -euo pipefail
cd "$(dirname "$0")"
[ -d .venv ] || { uv venv -q && uv pip install -q -r requirements.txt; }
SCRIPTS=(check_fit filler_search geometry declination crosshair chance_test z13_carryover)
[ $# -gt 0 ] && SCRIPTS=("$@")
mkdir -p results
for s in "${SCRIPTS[@]}"; do
  echo "$s -> results/$s.txt"
  (cd scripts && uv run python "$s.py") > "results/$s.txt" 2>&1
done

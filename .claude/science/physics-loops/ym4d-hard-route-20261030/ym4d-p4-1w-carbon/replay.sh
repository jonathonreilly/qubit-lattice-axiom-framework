#!/bin/sh
set -eu

export OPENBLAS_NUM_THREADS=1
export OMP_NUM_THREADS=1

SCRIPT_DIR="$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)"

python3 -IB "$SCRIPT_DIR/verify_p4_1w.py"

if command -v lean >/dev/null 2>&1; then
  lean "$SCRIPT_DIR/OneWallExitP4.lean"
else
  echo "LEAN_STATUS: lean executable not found locally; Mac mini Lean 4.36.0 replay pending"
fi

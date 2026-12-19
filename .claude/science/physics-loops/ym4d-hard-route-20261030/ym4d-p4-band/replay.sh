#!/bin/sh
set -eu
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
python3 -IB check.py
compiler=${LEAN:-lean}
if ! command -v "$compiler" >/dev/null 2>&1; then
    echo 'Lean 4.36.0 unavailable. Kernel cross-check pending.' >&2
    exit 1
fi
case "$("$compiler" --version)" in
    'Lean (version 4.36.0,'*) ;;
    *) echo 'This replay uses Lean 4.36.0.' >&2; exit 1 ;;
esac
exec python3 -IB - "$compiler" <<'PY'
import subprocess
import sys

try:
    result = subprocess.run([sys.argv[1], "-j1", "-M", "700", "Band.lean"], timeout=45)
except subprocess.TimeoutExpired:
    sys.exit("Kernel replay exceeded the short-run time limit.")
sys.exit(result.returncode)
PY

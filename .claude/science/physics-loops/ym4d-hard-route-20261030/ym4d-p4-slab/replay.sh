#!/bin/sh
set -eu
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
python3 -IB check_conditional.py
compiler=${LEAN:-lean}
if ! command -v "$compiler" >/dev/null 2>&1; then
    echo 'Lean 4.36.0 unavailable. Kernel replay pending.' >&2
    exit 1
fi
version=$("$compiler" --version)
case "$version" in
    'Lean (version 4.36.0,'*) ;;
    *) echo 'Kernel replay requires Lean 4.36.0.' >&2; exit 1 ;;
esac
printf '%s\n' "$version"
exec python3 -IB - "$compiler" <<'PY'
import subprocess
import sys
try:
    replay = subprocess.run([sys.argv[1], "-j1", "-M", "700", "SlabP4.lean"], timeout=50)
except subprocess.TimeoutExpired:
    sys.exit("Short replay timed out. Use the lane numeric lock for a longer replay.")
sys.exit(replay.returncode)
PY

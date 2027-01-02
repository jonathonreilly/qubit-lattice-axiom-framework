#!/bin/sh
set -eu
cd "$(dirname "$0")"

export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
python3 -I verify.py

compiler=${LEAN:-lean}
if ! command -v "$compiler" >/dev/null 2>&1; then
    echo 'Kernel replay pending. Set LEAN to the Lean 4.36.0 executable.' >&2
    exit 1
fi
version=$("$compiler" --version)
case "$version" in
    'Lean (version 4.36.0,'*) ;;
    *) echo "Expected Lean 4.36.0. Found $version" >&2; exit 1 ;;
esac
printf '%s\n' "$version"
exec "$compiler" -j1 -M 700 Screen.lean

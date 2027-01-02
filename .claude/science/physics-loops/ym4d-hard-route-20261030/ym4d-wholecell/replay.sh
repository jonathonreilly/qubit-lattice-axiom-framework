#!/bin/sh
set -eu
cd "$(dirname "$0")"
export ELAN_TOOLCHAIN=leanprover/lean4:v4.36.0
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
lean_bin=${LEAN_BIN:-lean}
if ! command -v "$lean_bin" >/dev/null 2>&1; then
    echo 'Lean 4.36.0 was not found. Set LEAN_BIN to the pinned executable.' >&2
    exit 127
fi
version=$("$lean_bin" --version)
case "$version" in
    'Lean (version 4.36.0,'*) ;;
    *) echo "Expected Lean 4.36.0. Found $version" >&2; exit 1 ;;
esac
echo "$version"
exec "$lean_bin" -j1 -M 1024 WholeCell.lean

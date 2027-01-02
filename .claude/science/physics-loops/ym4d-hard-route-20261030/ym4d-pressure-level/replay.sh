#!/bin/sh
set -eu
cd "$(dirname "$0")"
export ELAN_TOOLCHAIN='leanprover/lean4:v4.36.0'
export OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 OMP_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
compiler=${LEAN:-lean}
if ! command -v "$compiler" >/dev/null 2>&1; then
    echo 'Lean 4.36.0 was not found. Set LEAN to the installed executable.' >&2
    exit 127
fi
version=$("$compiler" --version)
case "$version" in
    'Lean (version 4.36.0,'*) ;;
    *) echo "Lean 4.36.0 required. Found $version" >&2; exit 1 ;;
esac
echo "$version"
exec "$compiler" -j1 -M 700 PressureLevel.lean

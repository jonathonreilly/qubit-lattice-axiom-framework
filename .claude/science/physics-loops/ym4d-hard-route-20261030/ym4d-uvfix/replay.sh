#!/bin/sh
set -eu
cd "$(dirname "$0")"
export ELAN_TOOLCHAIN=leanprover/lean4:v4.36.0
export OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 OMP_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
lean_bin=${LEAN:-lean}
version=$("$lean_bin" --version)
case "$version" in
    'Lean (version 4.36.0,'*) ;;
    *) printf '%s\n' "Lean 4.36.0 is required. Found $version" >&2; exit 1 ;;
esac
printf '%s\n' "$version"
exec "$lean_bin" -j1 -M 700 PressureInterval.lean

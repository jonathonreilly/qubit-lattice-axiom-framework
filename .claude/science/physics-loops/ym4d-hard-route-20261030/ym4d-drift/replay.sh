#!/bin/sh
set -eu
cd "$(dirname "$0")"
lean_bin=${LEAN:-lean}
version=$("$lean_bin" --version)
printf '%s\n' "$version"
case "$version" in
    'Lean (version 4.36.0,'*) ;;
    *) echo 'Replay requires Lean 4.36.0.' >&2; exit 1 ;;
esac
export OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 OMP_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
"$lean_bin" -j1 -M 700 DriftBounds.lean
{
    cat ../ym4d-direction-1201/Direction1201.lean
    printf '\n#print axioms purity_sixth\n'
} | "$lean_bin" -j1 -M 700 --stdin

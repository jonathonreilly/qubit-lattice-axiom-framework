#!/bin/sh
set -eu
cd "$(dirname "$0")"

if [ -n "${LEAN:-}" ]; then
    lean_bin=$LEAN
elif command -v lean >/dev/null 2>&1; then
    lean_bin=lean
else
    lean_bin="${ELAN_HOME:-$HOME/.elan}/toolchains/leanprover--lean4---v4.36.0/bin/lean"
fi

version=$("$lean_bin" --version)
printf '%s\n' "$version"
case "$version" in
    'Lean (version 4.36.0,'*) ;;
    *) echo 'Replay requires Lean 4.36.0.' >&2; exit 1 ;;
esac

export OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 OMP_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
"$lean_bin" -j1 -M 700 MarkedVelocity.lean
"$lean_bin" -j1 -M 700 ../ym4d-irx/StripBounds.lean

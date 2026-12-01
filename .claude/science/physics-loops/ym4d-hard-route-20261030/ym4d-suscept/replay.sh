#!/bin/sh
set -eu
cd "$(dirname "$0")"
export ELAN_TOOLCHAIN=leanprover/lean4:v4.36.0
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
lean_bin=${LEAN_BIN:-lean}
if [ "$lean_bin" = lean ] && ! command -v lean >/dev/null 2>&1; then
  lean_bin="$HOME/.elan/bin/lean"
fi
version=$("$lean_bin" --version)
case "$version" in
  *"version 4.36.0,"*) ;;
  *) echo "Expected Lean 4.36.0, found $version" >&2; exit 1 ;;
esac
echo "$version"
exec "$lean_bin" -j1 ActionComparison.lean

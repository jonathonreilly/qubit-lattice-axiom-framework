#!/bin/sh
# Run the two small arithmetic certificates on the shared Mac mini.
set -eu
cd "$(dirname "$0")"
export ELAN_TOOLCHAIN=leanprover/lean4:v4.36.0
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
export VECLIB_MAXIMUM_THREADS=1 LEAN_NUM_THREADS=1

run_lean() {
    pressure=$(memory_pressure | tail -1)
    printf '%s\n' "$pressure"
    percent=${pressure##* }
    percent=${percent%\%}
    case "$percent" in
        ''|*[!0-9]*) exit 75 ;;
    esac
    [ "$percent" -ge 40 ] || exit 75
    /usr/bin/time -l /usr/bin/nice -n 10 "$HOME/.elan/bin/lean" -j1 -M 4000 "$@"
}

run_lean --version
run_lean Falsifier.lean
run_lean Prices.lean

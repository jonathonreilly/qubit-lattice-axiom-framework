#!/bin/sh
set -eu
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 OMP_NUM_THREADS=1 BLIS_NUM_THREADS=1
scratch=$(mktemp -d /tmp/ym4d-2038.XXXXXX)
if [ "${1:-}" = temper ] || [ "${1:-}" = temper-drawn ] || [ "${1:-}" = temper-long ]; then
    clang++ -O3 -std=c++17 temper.cpp -o "$scratch/temper"
else
    clang++ -O3 -std=c++17 slab.cpp -o "$scratch/slab"
fi
lock=../ym4d-strong-planar/lock-source/lab_ops.py
holder=row2038-$$
python3 "$lock" numeric-lock acquire --holder "$holder" --purpose 'centre-neutral slab GUIDE' --ttl-hours 3
trap 'python3 "$lock" numeric-lock release --holder "$holder"' EXIT
trap 'exit 1' INT TERM HUP
nice -n 10 python3 -u run.py "$scratch" "$@"

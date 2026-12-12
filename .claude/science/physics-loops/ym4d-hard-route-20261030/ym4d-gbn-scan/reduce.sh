#!/bin/sh
set -eu
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 OMP_NUM_THREADS=1
lock=../ym4d-strong-planar/lock-source/lab_ops.py
holder=gbn-summarize-2010-$$
python3 "$lock" numeric-lock acquire --holder "$holder" --purpose 'row 2010 held-out reduction and checks' --ttl-hours 1
trap 'python3 "$lock" numeric-lock release --holder "$holder"' EXIT
trap 'exit 1' HUP INT TERM
nice -n 10 python3 -B summarize.py "$@"
if test -f data/b230_L4_e04_test.npz; then
    scratch=$(mktemp -d /tmp/row2010-check.XXXXXX)
    nice -n 10 clang++ -O3 -std=c++17 check.cpp -o "$scratch/check"
    nice -n 10 python3 -B check.py "$scratch/input"
    nice -n 10 "$scratch/check" "$scratch/input"
fi

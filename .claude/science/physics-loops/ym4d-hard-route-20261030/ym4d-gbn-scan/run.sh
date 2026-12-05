#!/bin/sh
set -eu
cd "$(dirname "$0")"
scratch=$(mktemp -d /tmp/row2010.XXXXXX)
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 OMP_NUM_THREADS=1
lock=../ym4d-strong-planar/lock-source/lab_ops.py
holder=gbn-scan-2010-$$
clang++ -O3 -std=c++17 scan.cpp -o "$scratch/scan"
python3 "$lock" numeric-lock acquire --holder "$holder" --purpose 'row 2010 orbit response' --ttl-hours 3
trap 'python3 "$lock" numeric-lock release --holder "$holder"' EXIT
trap 'exit 1' HUP INT TERM
nice -n 10 python3 -u experiment.py "$scratch"

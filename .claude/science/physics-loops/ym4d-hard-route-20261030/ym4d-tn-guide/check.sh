#!/bin/sh
set -eu
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 OMP_NUM_THREADS=1 BLIS_NUM_THREADS=1
lock=../ym4d-strong-planar/lock-source/lab_ops.py
holder=row2038-check-$$
scratch=$(mktemp -d /tmp/ym4d-2038-check.XXXXXX)
clang++ -O3 -std=c++17 check.cpp -o "$scratch/check"
python3 "$lock" numeric-lock acquire --holder "$holder" --purpose 'row 2038 validation and reduction' --ttl-hours 1
trap 'python3 "$lock" numeric-lock release --holder "$holder"' EXIT
trap 'exit 1' INT TERM HUP
nice -n 10 "$scratch/check"
nice -n 10 python3 -u reduce.py
nice -n 10 python3 -u sector_reduce.py
nice -n 10 python3 -u exchange_reduce.py
nice -n 10 python3 -u check_data.py
nice -n 10 python3 -u check_sectors.py
nice -n 10 python3 -u verdicts.py

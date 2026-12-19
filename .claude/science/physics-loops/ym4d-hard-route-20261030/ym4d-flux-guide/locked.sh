#!/bin/sh
set -eu
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 BLIS_NUM_THREADS=1
export VECLIB_MAXIMUM_THREADS=1 NUMEXPR_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
export PYTHONPATH=../ym4d-strong-planar/lock-source
lock=../../../../../scripts/lab_ops.py
holder=gap-flux-guide-2056-$$
python3 "$lock" numeric-lock acquire --holder "$holder" --ttl-hours 3 --purpose 'row 2056 Wilson plaquette force' >&2
trap 'python3 "$lock" numeric-lock release --holder "$holder" >&2' EXIT
trap 'exit 1' HUP INT TERM
nice -n 10 "$@"

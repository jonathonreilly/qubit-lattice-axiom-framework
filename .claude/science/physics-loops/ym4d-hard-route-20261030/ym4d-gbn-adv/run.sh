#!/bin/sh
set -eu
cd "$(dirname "$0")"
scratch=$(mktemp -d /tmp/row2012.XXXXXX)
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 OMP_NUM_THREADS=1
lock=../ym4d-strong-planar/lock-source/lab_ops.py
holder=gbn-adv-2012-$$
python3 build.py "$scratch"
python3 "$lock" numeric-lock acquire --holder "$holder" --purpose 'row 2012 adversarial orbit response' --ttl-hours 3
trap 'python3 "$lock" numeric-lock release --holder "$holder"' EXIT
trap 'exit 1' INT TERM HUP
nice -n 10 python3 -u experiment.py "$scratch"
nice -n 10 python3 -u reduce.py

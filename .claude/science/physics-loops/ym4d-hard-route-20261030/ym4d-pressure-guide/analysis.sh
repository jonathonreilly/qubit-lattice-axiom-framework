#!/bin/sh
# Keep the shared lock during verification and statistical replay.
set -eu
here=$(dirname "$0")
scratch=${1:?supply scratch directory}
data=${2:-"$here/block-means.npz"}
out=${3:-"$here/summary"}
mkdir -p "$out"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 MKL_NUM_THREADS=1 BLIS_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
git show fc5a83f78:scripts/automation_lock.py > "$scratch/automation_lock.py"
export PYTHONPATH="$scratch"
holder="analysis2058-$(basename "$scratch")"
python3 scripts/lab_ops.py numeric-lock acquire --holder "$holder" --ttl-hours 0.4 --purpose 'pressure GUIDE statistical replay'
trap 'python3 scripts/lab_ops.py numeric-lock release --holder "$holder"' EXIT
nice -n 10 python3 "$here/guard.py" "$here/verify.py" > "$out/fixture.csv"
nice -n 10 python3 "$here/guard.py" "$here/analyze.py" "$data" "$out" ${4:+"$4"}

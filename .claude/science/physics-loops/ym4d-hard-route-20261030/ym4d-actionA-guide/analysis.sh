#!/bin/sh
set -eu
scratch=${1:?supply a scratch directory}
here=$(dirname "$0")
export OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
export BLIS_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1 PYTHONPATH="$scratch"
git show fc5a83f78:scripts/automation_lock.py > "$scratch/automation_lock.py"
holder="row2051-analysis-$(basename "$scratch")"
python3 scripts/lab_ops.py numeric-lock acquire --holder "$holder" --ttl-hours 1 --purpose 'row 2051 held-out analysis'
trap 'python3 scripts/lab_ops.py numeric-lock release --holder "$holder"' EXIT
if test "${2:-primary}" = replication; then
    export ACTIONA_REPLICATION=1
    out="$here/replication/summary"
    codes=22
    sizes=2
else
    export ACTIONA_REPLICATION=0
    out="$here/summary"
    codes='22 40 80'
    sizes='2 3'
fi
mkdir -p "$out"
run() { nice -n 10 python3 "$here/analyze.py" "$@" >> "$out/run.log"; }
run cuts
run haar
for code in $codes; do for n in $sizes; do run cell "$code" "$n"; done; done
nice -n 10 python3 "$here/compare.py"
nice -n 10 python3 "$here/replay.py"

#!/bin/sh
# Run from any directory on Darwin. One protected numeric sampler at a time.
set -eu
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
export MKL_NUM_THREADS=1 BLIS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 NUMEXPR_NUM_THREADS=1
export PYTHONPATH=../ym4d-strong-planar/lock-source
lock=../../../../../scripts/lab_ops.py
scratch=${1:-$(mktemp -d /tmp/sa-gap-drift-run.XXXXXX)}
holder=drift-guide-2042-$$
mkdir -p "$scratch/groups"
clang++ -std=c++17 -O3 -Wno-return-type sample.cpp -o "$scratch/sample"
clang++ -std=c++17 -O3 -Wno-return-type checks.cpp -o "$scratch/checks"
# An optional UTC epoch limits time spent waiting and time spent sampling.
deadline=${DRIFT_DEADLINE:-$(($(date +%s)+10800))}
export DRIFT_DEADLINE="$deadline"
test -r "$lock"
while :; do
  if test "$(date +%s)" -ge "$deadline"; then exit 3; fi
  if python3 "$lock" numeric-lock acquire --holder "$holder" --ttl-hours 3 --purpose 'row 2042 Wilson drift guide'; then break
  else rc=$?; test "$rc" = 2 || exit "$rc"; fi
  sleep 30
done
trap 'python3 "$lock" numeric-lock release --holder "$holder"' EXIT
trap 'exit 1' HUP INT TERM
nice -n 10 "$scratch/checks"
# Independent hot/cold halves are kept in separate files. Each move publishes
# one complete half only. No partial group enters the decision.
for l in 4 8 6; do
  for n in 1 2 4; do
    for b in 102 160 230; do
      for h in 0 1; do for half in 0 1; do
        stem=b${b}_n${n}_l${l}_h${h}_g${half}
        if test -s "$scratch/groups/$stem.csv"; then continue; fi
        if test "$(date +%s)" -ge "$((deadline-2))"; then exit 3; fi
        echo "start $stem $(date -u +%FT%TZ)"
        nice -n 10 "$scratch/sample" "$l" "$n" "$b" "$h" "$half" 0 16 > "$scratch/block.csv"
        test "$(wc -l < "$scratch/block.csv")" -eq 64
        mv "$scratch/block.csv" "$scratch/groups/$stem.csv"
        echo "done $stem $(date -u +%FT%TZ)"
      done; done
    done
  done
done
nice -n 10 python3 analyze.py "$scratch/groups"

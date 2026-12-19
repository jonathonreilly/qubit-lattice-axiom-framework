#!/bin/sh
set -eu
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
export MKL_NUM_THREADS=1 BLIS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 NUMEXPR_NUM_THREADS=1
export PYTHONPATH=../ym4d-strong-planar/lock-source
lock=../../../../../scripts/lab_ops.py
scratch=${1:-$(mktemp -d /tmp/sa-gap-drift-temper.XXXXXX)}
mkdir -p "$scratch/repeat"
holder=drift-temper-2042-$$
export DRIFT_DEADLINE=${DRIFT_DEADLINE:-$(($(date +%s)+10800))}
clang++ -std=c++17 -O3 -Wno-return-type temper.cpp -o "$scratch/temper"
clang++ -std=c++17 -O3 -Wno-return-type checks.cpp -o "$scratch/checks"
test -r "$lock"
while :; do
  if test "$(date +%s)" -ge "$DRIFT_DEADLINE"; then exit 3; fi
  if python3 "$lock" numeric-lock acquire --holder "$holder" --ttl-hours 2 --purpose 'row 2042 centre-sector cross-check'; then break
  else rc=$?; test "$rc" = 2 || exit "$rc"; fi
  sleep 30
done
trap 'python3 "$lock" numeric-lock release --holder "$holder"' EXIT
trap 'exit 1' HUP INT TERM
nice -n 10 "$scratch/checks"
for cell in 230_1_8 160_1_6 230_1_4 160_1_8 230_1_6 230_2_6 230_2_8; do
  b=${cell%%_*}; rest=${cell#*_}; n=${rest%%_*}; l=${rest#*_}
  for h in 0 1; do for half in 0 1; do
    stem=b${b}_n${n}_l${l}_h${h}_g${half}
    if test -s "$scratch/repeat/$stem.csv"; then continue; fi
    echo "start $stem $(date -u +%FT%TZ)"
    nice -n 10 "$scratch/temper" "$l" "$n" "$b" "$h" "$half" > "$scratch/raw.csv" 2> "$scratch/steps"
    test "$(wc -l < "$scratch/raw.csv")" -eq 64
    mv "$scratch/steps" "$scratch/repeat/$stem.mix"
    mv "$scratch/raw.csv" "$scratch/repeat/$stem.csv"
    echo "done $stem $(date -u +%FT%TZ)"
  done; done
done
nice -n 10 python3 analyze.py "$scratch/repeat" --temper

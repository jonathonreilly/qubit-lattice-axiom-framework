#!/bin/sh
# Run from checkout root; optional arguments are input and output directories.
set -eu
here=$(dirname "$0")
scratch=$(mktemp -d /tmp/sa-gap-suscept-analysis.XXXXXX)
input=${1:-"$here/data"}
output=${2:-"$here/summary"}
mkdir -p "$output"
export OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
export BLIS_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
git show fc5a83f78:scripts/automation_lock.py > "$scratch/automation_lock.py"
export PYTHONPATH="$scratch"
holder="gap-suscept-guide-2041-$(basename "$scratch")"
python3 scripts/lab_ops.py numeric-lock acquire --holder "$holder" --ttl-hours 0.3 --purpose 'row 2041 checks and analysis'
trap 'python3 scripts/lab_ops.py numeric-lock release --holder "$holder"' EXIT
trap 'exit 1' INT TERM HUP
test "$(sysctl -n kern.memorystatus_level)" -ge 50
clang++ -O3 -std=c++17 -DNDEBUG "$here/check_sampler.cpp" -o "$scratch/check"
nice -n 10 "$scratch/check" > "$output/sampler.txt"
test "$(sysctl -n kern.memorystatus_level)" -ge 50
nice -n 10 python3 "$here/analyze.py" "$input" "$output"
test "$(sysctl -n kern.memorystatus_level)" -ge 50
nice -n 10 python3 "$here/crosscheck.py" "$input" "$output" > "$output/crosscheck.txt"

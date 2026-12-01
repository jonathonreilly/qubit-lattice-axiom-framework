#!/bin/bash
# Run from the repository root on the Mac mini. Use a new, empty scratch directory.
set -euo pipefail
scratch=${1:?supply a new private scratch directory}
if [[ ! -d "$scratch" || -n "$(ls -A "$scratch")" ]]; then
    echo "the scratch directory must exist and be empty" >&2
    exit 1
fi
here=$(cd "$(dirname "$0")" && pwd)
output=${2:-"$scratch/results"}
dest="$scratch/cases"
mkdir -p "$dest" "$output"
export PYTHONDONTWRITEBYTECODE=1 PYTHONPATH="$scratch"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 BLIS_NUM_THREADS=1
git show 8f336d2e9:scripts/automation_lock.py > "$scratch/automation_lock.py"
clang++ -std=c++17 -O3 -mcpu=native -Wall -Wextra -pedantic "$here/boxgap.cpp" -o "$scratch/boxgap"
holder="gap-boxgap-guide-astra62-$$"
lock() { python3 scripts/lab_ops.py numeric-lock "$@" --holder "$holder"; }
lock acquire --purpose "row 2001 reproduction" --ttl-hours 4
trap 'lock release' EXIT
nice -n 10 "$scratch/boxgap" --check > "$output/checks.txt"
run_case() {
    local shape=$1 m=$2 field=$3 beta=$4 reps=$5 burn=$6 length=$7 seed=$8
    local tag="${9:-${shape}_${m}_${field}_${beta}}"
    if test -e "$dest/$tag.csv"; then return; fi
    local start
    start=$(date -u '+%FT%TZ')
    echo "$start start $tag"
    nice -n 10 "$scratch/boxgap" "$shape" "$m" "$field" "$beta" "$reps" "$burn" "$length" "$seed" 0 > "$dest/.$tag.partial"
    mv "$dest/.$tag.partial" "$dest/$tag.csv"
    date -u "+%FT%TZ finish $tag"
}
run_case box 6 zero 0 16 64 512 100000
for m in {9..16}; do
    run_case box "$m" zero 1.02 16 64 512 "$((1000000+m*1000))"
done
for m in 9 12 16; do
    index=0
    for field in uniform a frozen wilson wilson-a surface frustrated; do
        index=$((index+1))
        run_case box "$m" "$field" 1.02 12 64 256 "$((2000000+index*10000+m*100))"
    done
done
for m in 6 8 12; do
    index=0
    for field in zero uniform a surface frustrated sheet; do
        index=$((index+1))
        run_case torus "$m" "$field" 1.02 12 64 256 "$((3000000+index*10000+m*100))"
    done
done

for m in 6 8 12; do
    run_case torus "$m" a 1.02 24 256 2048 "$((4000000+100*m))" "confirm_$m"
done
pack() {
    local tag=$1
    shift
    {
        head -n 1 "$1"
        for f in "$@"; do tail -n +2 "$f"; done
    } | gzip -n > "$output/$tag.csv.gz"
    python3 "$here/analyze.py" "$output/$tag.csv.gz" > "$output/$tag-estimates.csv"
}
pack screen "$dest"/box_*.csv "$dest"/torus_*.csv
pack torus-repeat "$dest"/confirm_*.csv

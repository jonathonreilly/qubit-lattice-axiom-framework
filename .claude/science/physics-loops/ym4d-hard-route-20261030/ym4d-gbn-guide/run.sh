#!/bin/sh
# Run on Darwin. Optional argument names an existing scratch directory for the binary.
set -eu
cd "$(dirname "$0")"
scratch=${1:-$(mktemp -d /tmp/row2008.XXXXXX)}
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 MKL_NUM_THREADS=1
export PYTHONDONTWRITEBYTECODE=1
lock=../ym4d-strong-planar/lock-source/lab_ops.py
holder=gbn-guide-2008-$$
mode=${2:-first}
case "$mode" in first|precision|check) ;; *) exit 2 ;; esac
mkdir -p data precision
clang++ -O3 -std=c++17 guide.cpp -o "$scratch/guide"
python3 "$lock" numeric-lock acquire --holder "$holder" --purpose "row 2008 orbit response" --ttl-hours 3
trap 'python3 "$lock" numeric-lock release --holder "$holder"' EXIT
trap 'exit 1' HUP INT TERM
if test "$mode" = check; then
    nice -n 10 "$scratch/guide" --score-check
    nice -n 10 python3 analyze.py
    nice -n 10 python3 precision.py
    exit
fi
for b in 102 130 160; do
    beta=$(awk -v b="$b" 'BEGIN{print b/100}')
    for L in 4 6; do
        for end in 0 1 2 3; do
            stem=b${b}_L${L}_e${end}
            if test "$mode" = first && test -f "data/$stem.gz"; then continue; fi
            if test "$mode" = precision && test -f "precision/$stem.npz"; then continue; fi
            echo "START $stem $(date -u +%FT%TZ)"
            seed=$((170003+b*1000+L*10+end))
            if test "$mode" = first; then
                nice -n 10 "$scratch/guide" "$L" "$beta" "$end" "$seed" 512 > "$scratch/$stem.blocks"
                gzip -c "$scratch/$stem.blocks" > "$scratch/$stem.gz"
                mv "$scratch/$stem.gz" "data/$stem.gz"
            else
                nice -n 10 "$scratch/guide" "$L" "$beta" "$end" "$seed" 16384 7000001 > "$scratch/precision.blocks"
                nice -n 10 python3 precision.py "$scratch/precision.blocks" "$scratch/precision.npz"
                mv "$scratch/precision.npz" "precision/$stem.npz"
            fi
            echo "DONE $stem $(date -u +%FT%TZ)"
        done
    done
done

#!/bin/sh
# Start at the checkout root. The path argument is an empty scratch directory.
set -eu
scratch=${1:?supply an empty scratch directory}
test -d "$scratch" && test -z "$(ls -A "$scratch")"
here=$(dirname "$0")
export OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
export BLIS_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
# The pinned scripts directory can be sparse. Recover the matching helper.
git show fc5a83f78:scripts/automation_lock.py > "$scratch/automation_lock.py"
export PYTHONPATH="$scratch"
holder="gap-suscept-guide-2041-$(basename "$scratch")"
# Invoke acquire directly so a live holder stops this runner.
python3 scripts/lab_ops.py numeric-lock acquire --holder "$holder" --ttl-hours 3 --purpose 'row 2041 Wilson susceptibility GUIDE'
trap 'python3 scripts/lab_ops.py numeric-lock release --holder "$holder"' EXIT
clang++ -O3 -std=c++17 -DNDEBUG "$here/sample.cpp" -o "$scratch/sample"
out=${DATA_DIR:-"$here/data"}
mkdir -p "$out"
for B in 0 6 8 9 12 16 24 32; do
    for side in 2 4 6 12; do
        for hot in 0 1; do
            burn=4096
            case "$side" in
                2|4) width=8192 ;;
                6|12) width=128 ;;
            esac
            if test "$B" -eq 0; then burn=0; width=32; fi
            seed=$((204100000 + 1000*B + 2*side + hot))
            name="b${side}_B${B}_h${hot}"
            test ! -e "$out/$name.csv"
            nice -n 10 "$scratch/sample" "$side" "$B" "$hot" "$seed" "$burn" 128 "$width" > "$out/$name.partial" 2>> "$out/timing.log"
            mv "$out/$name.partial" "$out/$name.csv"
        done
    done
done

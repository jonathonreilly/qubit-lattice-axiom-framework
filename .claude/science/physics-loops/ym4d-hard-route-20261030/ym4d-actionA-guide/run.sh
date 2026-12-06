#!/bin/sh
# Run from checkout root; supply a fresh scratch folder. Keep the shared lock.
set -eu
scratch=${1:?supply a scratch directory}
test -d "$scratch"
here=$(dirname "$0")
if test "${2:-primary}" = replication; then
    data="$here/replication/data"
    sides='2 3 4 6'
    codes=22
    base=205200000
    factor=8
else
    data="$here/data"
    sides='2 3 4 6 8'
    codes='22 40 80'
    base=205100000
    factor=1
fi
mkdir -p "$data"
export OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
export BLIS_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
git show fc5a83f78:scripts/automation_lock.py > "$scratch/automation_lock.py"
export PYTHONPATH="$scratch"
holder="row2051-$(basename "$scratch")"
python3 scripts/lab_ops.py numeric-lock acquire --holder "$holder" --ttl-hours 3 --purpose 'row 2051 cumulative Wilson action'
trap 'python3 scripts/lab_ops.py numeric-lock release --holder "$holder"' EXIT
clang++ -O3 -DNDEBUG -std=c++17 "$here/sample.cpp" -o "$scratch/sample"
sample() {
    name=$1
    shift
    test ! -e "$data/$name.csv.gz"
    nice -n 10 "$scratch/sample" "$@" > "$scratch/$name.partial" 2>> "$data/timing.csv"
    gzip -c "$scratch/$name.partial" > "$scratch/$name.csv.gz"
    mv "$scratch/$name.csv.gz" "$data/"
    rm "$scratch/$name.partial"
}
if test ! -e "$data/timing.csv"; then
    echo 'side,beta,hot,seed,burn,count,min_free_percent,seconds' > "$data/timing.csv"
fi
for side in $sides; do
    sample "haar_$side" "$side" 0 1 "$((base+side))" 0 2048
done
for code in $codes; do
    case $code in 22) beta=2.2;; 40) beta=4;; 80) beta=8;; esac
    for half in 0 1; do for side in $sides; do
        case $side in 6) count=4096;; 8) count=2048;; *) count=16384;; esac
        for hot in 0 1; do for copy in 0 1; do
            seed=$((base + 10000*code + 1000*half + 10*side + 2*hot + copy))
            sample "B${code}_b${side}_s${hot}_h${half}_c${copy}" "$side" "$beta" "$hot" "$seed" 1024 "$((count*factor))"
        done; done
    done; done
done

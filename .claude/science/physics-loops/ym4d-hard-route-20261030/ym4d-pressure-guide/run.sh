#!/bin/sh
# Run at repo root. Give a fresh scratch directory and optional output directory.
set -eu
here=$(dirname "$0")
scratch=${1:?supply scratch directory}
dest=${2:-"$here"}
mode=${3:-primary}
case "$mode" in primary|repeat|confirm) ;; *) exit 1 ;; esac
unset ROW2058_REPEAT ROW2058_CONFIRM
data="$scratch/chains"
mkdir -p "$data" "$dest"
test ! -e "$dest/timing.csv"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 MKL_NUM_THREADS=1 BLIS_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
git show fc5a83f78:scripts/automation_lock.py > "$scratch/automation_lock.py"
export PYTHONPATH="$scratch"
holder="row2058-$(basename "$scratch")"
while :; do
    if python3 scripts/lab_ops.py numeric-lock acquire --holder "$holder" --ttl-hours 3 --purpose 'unmarked pressure guide' > "$scratch/lock-reply.json"; then
        cat "$scratch/lock-reply.json"
        break
    else
        rc=$?
        if test "$rc" -ne 2 || test ! -f "$scratch/stop_epoch"; then
            cat "$scratch/lock-reply.json"
            exit "$rc"
        fi
    fi
    if test "$(date +%s)" -ge "$(cat "$scratch/stop_epoch")"; then exit 3; fi
    if test -f "$scratch/latest_start" && test "$(date +%s)" -ge "$(cat "$scratch/latest_start")"; then exit 3; fi
    sleep 3
done
trap 'python3 scripts/lab_ops.py numeric-lock release --holder "$holder"' EXIT
# The legacy file contains two main functions; reuse the helpers before its own entry.
sed '/^int main(int argc, char\*\* argv)/,$d' "$here/../ym4d-actionA-guide/sample.cpp" > "$scratch/row2051.inc"
clang++ -O3 -std=c++17 -I"$scratch" -I"$here/../ym4d-actionA-guide" "$here/sample.cpp" -o "$scratch/sample"
echo 'side,beta,field,hot,half,seed,count,min_free_percent,rss_bytes,seconds' > "$dest/timing.csv"
# Finish the four sides of the smaller geometry before the largest allocation.
betalist='1024 16 64 256'
unset ROW2058_SHORT
if test -f "$scratch/stop_epoch"; then
    left=$(( $(cat "$scratch/stop_epoch") - $(date +%s) ))
    if test "$left" -lt 1200; then
        export ROW2058_SHORT=1
        betalist='1024 256 64 16'
    fi
fi
if test "$mode" = repeat; then
    export ROW2058_REPEAT=1
    unset ROW2058_SHORT
    betalist=1024
fi
finish() {
    mkdir -p "$dest/summary"
    nice -n 10 python3 "$here/guard.py" "$here/compact.py" "$data" "$dest/block-means.npz"
    nice -n 10 python3 "$here/guard.py" "$here/verify.py" > "$dest/summary/fixture.csv"
    nice -n 10 python3 "$here/guard.py" "$here/analyze.py" "$dest/block-means.npz" "$dest/summary" "$@"
}
groups='null small large'
if test "$mode" = confirm; then
    export ROW2058_CONFIRM=1
    unset ROW2058_SHORT
    groups='null small'
    betalist='1024 16 64 256'
fi
for group in $groups; do
    case "$group" in
        null) sides='2 3 4 6 8'; betas=0 ;;
        small) sides='2 3 4 6'; betas="$betalist" ;;
        large) sides=8; betas="$betalist" ;;
    esac
for beta in $betas; do
    fields='2 0 1'
    if test "$beta" = 0 || { test "$mode" = confirm && test "$beta" = 1024; }; then fields=2; fi
    for field in $fields; do for side in $sides; do
        for half in 0 1; do for hot in 0 1; do
            key="b${side}_B${beta}_f${field}_h${hot}_s${half}"
            if test -f "$scratch/stop_epoch"; then
                seconds=$(( $(cat "$scratch/stop_epoch") - $(date +%s) ))
                if test "$seconds" -le 2; then finish --partial; exit 3; fi
                export ROW2058_SECONDS="$seconds"
            fi
            if ! nice -n 10 "$scratch/sample" "$side" "$beta" "$field" "$hot" "$half" > "$scratch/sample.part" 2> "$scratch/last-chain.log"; then
                cat "$scratch/last-chain.log" >&2
                if test -f "$scratch/stop_epoch" && test "$(date +%s)" -ge "$(cat "$scratch/stop_epoch")"; then
                    finish --partial
                fi
                exit 3
            fi
            cat "$scratch/last-chain.log" >> "$dest/timing.csv"
            gzip -nc "$scratch/sample.part" > "$data/$key.csv.gz"
        done; done
    done; done
done
done

if test "$mode" = primary; then finish; else finish --partial; fi

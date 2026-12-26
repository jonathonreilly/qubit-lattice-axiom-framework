#!/bin/sh
# Invoke with sh locked.sh sh run.sh SCRATCH, in this directory.
set -eu
scratch=$1
mode=${2:-initial}
# The initial and measured series share one three-hour deadline.
if ! test -f "$scratch/stop_epoch"; then
    echo "$(($(date +%s)+10800))" > "$scratch/stop_epoch"
fi
FLUX_DEADLINE=$(cat "$scratch/stop_epoch")
export FLUX_DEADLINE
mkdir -p "$scratch/blocks" "$scratch/pinfields"
clang++ -std=c++17 -O3 -Wno-return-type pins.cpp -o "$scratch/pins"
clang++ -std=c++17 -O3 -Wno-return-type sample.cpp -o "$scratch/sample"
if test "$mode" = measured; then
    mkdir -p "$scratch/progress"
    python3 analyze.py --available "$scratch/blocks" "$scratch/progress"
    sh full.sh "$scratch"
    python3 full.py "$scratch/full" .
    specs='6,2,2509,128,1024 8,3,2600,128,1024 11,4,2700,48,1024'
else
    specs='3,1,2300,512,2048 3,1,3000,512,2048 3,1,4000,512,2048 3,1,6000,512,2048 6,2,2558,128,1024 8,3,2708,128,1024'
fi
for spec in $specs; do
    set -- $(echo "$spec" | tr ',' ' ')
    n=$1; b=$2; k=$3; width=$4; burn=$5
    pin="$scratch/pinfields/$k"
    if ! test -s "$pin"; then
        "$scratch/pins" "$n" "$k" > "$pin.tmp"
        mv "$pin.tmp" "$pin"
    fi
    if test "$n" = 11 && test -s "$scratch/width11"; then
        width=$(cat "$scratch/width11")
        case "$width" in 16|32|48) ;; *) echo "bad stored width" >&2; exit 2 ;; esac
    elif test "$n" = 11; then
        # No measured sweeps. Budget the identical count for all 16 ladders.
        "$scratch/sample" "$n" "$b" "$k" A 0 0 0 64 unused 2> "$scratch/timing11"
        cat "$scratch/timing11"
        width=$(python3 - "$scratch/timing11" "$FLUX_DEADLINE" <<'PYTIME'
from pathlib import Path
import sys, time
timing = float(Path(sys.argv[1]).read_text().split()[-1]) / 64
left = int(sys.argv[2]) - time.time() - 150
for width in (48,32,16):
    if 1.15*16*timing*(1024+64*width) <= left:
        print(width)
        break
else:
    raise SystemExit("insufficient time for the 11-cube")
PYTIME
)
        echo "$width" > "$scratch/width11.tmp"
        mv "$scratch/width11.tmp" "$scratch/width11"
        echo "11-cube frozen width $width"
    fi
    for family in Z R A D; do
        for half in 0 1; do for hot in 0 1; do
            stem="${k}_${family}_${half}_${hot}"
            if test -s "$scratch/blocks/$stem"; then continue; fi
            echo "start $stem $(date -u +%FT%TZ)"
            if test "$mode" = measured; then
                FLUX_SUMMARY="$scratch/global/$stem.tmp"
                export FLUX_SUMMARY
            fi
            "$scratch/sample" "$n" "$b" "$k" "$family" "$half" "$hot" "$width" "$burn" "$pin" > "$scratch/out.tmp" 2> "$scratch/run.tmp" || { cat "$scratch/run.tmp"; exit 1; }
            test "$(wc -l < "$scratch/out.tmp")" -eq 64
            if test -n "${FLUX_SUMMARY:-}"; then
                mv "$FLUX_SUMMARY" "$scratch/global/$stem"
                unset FLUX_SUMMARY
            fi
            mv "$scratch/run.tmp" "$scratch/blocks/$stem.log"
            mv "$scratch/out.tmp" "$scratch/blocks/$stem"
            cat "$scratch/blocks/$stem.log"
        done; done
    done
    if test -d "$scratch/progress"; then
        python3 analyze.py --available "$scratch/blocks" "$scratch/progress"
    fi
    if test "$mode" = measured; then
        python3 sums.py --available "$scratch" .
    fi
done
if test "$mode" = measured; then
    # Archive and reduce before another campaign can take the machine lease.
    sh replay.sh "$scratch"
fi

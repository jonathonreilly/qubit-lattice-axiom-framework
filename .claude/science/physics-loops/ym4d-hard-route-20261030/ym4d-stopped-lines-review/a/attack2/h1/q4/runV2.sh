#!/bin/zsh
# waits for runB, then the near-uniform test of (1965'), then the one-layer runs
cd "$(dirname "$0")"
until grep -q done runB.out 2>/dev/null; do sleep 3; done
nice ../q5/rp3near 1 60 >> ../q5/exact.out 2>&1
./runV.sh

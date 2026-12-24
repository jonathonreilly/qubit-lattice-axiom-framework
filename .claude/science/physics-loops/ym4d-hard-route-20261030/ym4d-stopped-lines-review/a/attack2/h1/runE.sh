#!/bin/zsh
# waits for the primary job, then the exact tests and the slice tests, one after the other
cd "$(dirname "$0")"
until grep -q done1 q4/runA.out; do sleep 3; done
{ date; nice ./q5/exact3; date; nice ./q5/classes 10; date; nice ./q5/classes 12; date; nice ./q5/rp3z2 150 1500; date; } > q5/exact.out 2>&1
nice ./q4/runS.sh
date >> q5/exact.out

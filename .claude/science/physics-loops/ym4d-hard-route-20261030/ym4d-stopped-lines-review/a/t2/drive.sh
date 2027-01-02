#!/bin/zsh
# one process at a time
cd "$(dirname "$0")"
r(){ nice -n 10 ./mc "$@" >> $OUT; }
# validation: note table 5.3, b=2 D=2 beta=2.5 (Wilson sides 4,8 ; map sides 2,4), and known infinite-volume plaquettes
OUT=val.log; : > $OUT
for b in 0.25 0.5 0.75 1.0 1.25 1.5 1.625 1.75 1.875 2.0 2.125 2.25 2.375 2.5; do r 4 0 $b 1 60000 11; r 8 0 $b 1 6000 12; done
for s in 0 0.125 0.25 0.375 0.5 0.625 0.75 0.875 1; do r 2 2 2.5 $s 100000 13; r 4 2 2.5 $s 20000 14; done
# claim, b=3 D=2
OUT=w6.log; : > $OUT
for b in 1.6 1.7 1.8 1.9 2.0 2.1 2.2 2.3 2.4 2.5 2.6 2.7 2.8 2.9 3.0 3.1 3.2 3.3 3.4; do r 6 0 $b 1 100000 21; r 12 0 $b 1 10000 22; done
OUT=m2.log; : > $OUT
for b in 1.8 2.0 2.2 2.3 2.4 2.5 2.6 2.8 3.0 3.2 3.4; do for s in 0 0.125 0.25 0.375 0.5 0.625 0.75 0.875 1; do r 2 3 $b $s 100000 31; r 4 3 $b $s 20000 32; done; done
echo done > finished

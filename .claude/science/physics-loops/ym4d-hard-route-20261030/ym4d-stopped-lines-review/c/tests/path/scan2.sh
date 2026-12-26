#!/bin/zsh
# D = 3 and D = 4 scans for SU(2), then the U(1) control; the long lattice run is paused meanwhile
pkill -STOP -x th3
for b in 1.8 2.1 2.2 2.3 2.4 2.6 3.0; do for u in 0.25 0.5 1 2 3; do ./slope.sh 0 4 $b $u 250000 16000 31; done; done > scan_su2_D4.txt
for b in 2.0 2.2 2.4; do for u in 0.25 0.5 1 2; do ./slope.sh 0 3 $b $u 300000 30000 41; done; done > scan_su2_D3.txt
for b in 0.98 1.00 1.02 1.05 1.10; do for u in 0.25 0.5 1 2; do ./slope.sh 1 4 $b $u 60000 6000 51; done; done > scan_u1_D4.txt
echo done > scan2.done
pkill -CONT -x th3

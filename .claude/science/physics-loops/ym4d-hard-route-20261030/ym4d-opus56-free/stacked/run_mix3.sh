#!/bin/bash
# 3 x 3^3, mixed action, b = 100, zeta = -50 (z = 1/2) (GUIDE)
while pgrep -f run_mix2.sh > /dev/null; do sleep 2; done
./mcgenr 3 3 3 3 1800 4000000 0123 31 -0.3541666667

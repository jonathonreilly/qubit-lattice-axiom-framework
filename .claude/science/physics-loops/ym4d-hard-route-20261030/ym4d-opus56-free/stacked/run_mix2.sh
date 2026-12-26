#!/bin/bash
# mixed action close to r = -3/8, where the quartic term is a finite perturbation: z = |zeta|/b fixed, b = 100 (GUIDE). First order in z: V^2 b^2 Cov at N/2 = -z X.
while pgrep -f run_mix.sh > /dev/null; do sleep 2; done
./mcgenr 3 2 2 2 1250 4000000 0123 21 -0.345
./mcgenr 3 2 2 2 2366 4000000 0123 22 -0.35915
./mcgenr 3 2 2 2 100 4000000 0123 23 0

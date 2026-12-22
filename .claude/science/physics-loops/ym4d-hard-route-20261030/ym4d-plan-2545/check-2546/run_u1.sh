#!/bin/sh
# usage of u1gauge: NP NG Nl beta L n tau c eig [direct] [beta_s]
export VECLIB_MAXIMUM_THREADS=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
nice ./u1gauge 2 11 7 1.2 5 3 1 0.3 40 1 > u1-B1.log
nice ./u1gauge 2 15 7 1.2 5 3 1 0.3 0 1 > u1-B2.log
nice ./u1gauge 1 61 4 10 16 8 2 0.05 8 1 0.2 > u1-A6a.log
nice ./u1gauge 1 81 4 10 16 8 2 0.05 10 1 0.2 > u1-A6b.log
nice ./u1gauge 1 101 4 30 24 12 2 0.05 20 1 0.05 > u1-A7.log
nice ./u1gauge 1 81 4 8 12 6 2 0.05 10 1 > u1-A5a.log
nice ./u1gauge 1 101 4 8 12 6 2 0.05 20 1 > u1-A5b.log
echo done > u1-rerun.done

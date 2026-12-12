#!/bin/sh
# Rerun of the Lemma D Haar check at phi = pi/2 (and 0) with a new seed and twice the samples (row 2235).
# Reason: the first run was 2.6 standard errors from the claim at phi = pi/2.
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
until [ -f run_checks2.done ]; do sleep 15; done
nice python3 lemmaD_haar_rerun.py 160 > lemmaD_haar_rerun.out 2>&1
echo done > run_checks3.done

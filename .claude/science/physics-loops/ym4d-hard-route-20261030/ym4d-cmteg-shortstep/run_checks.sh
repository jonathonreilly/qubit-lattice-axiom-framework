#!/bin/sh
# Guide checks of Theorem 5 and Lemma D (row 2235). Added AFTER the F0 and F0b plans; not part of them.
# Runs one process at a time, after F0b has finished.
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
until [ -f run_f0b.done ]; do sleep 15; done
: > run_checks.jsonl
nice ./slab 4 1 0.5 5000 2000000 3001 >> run_checks.jsonl
nice ./slab 3 4 1.5 5000 4000000 3002 >> run_checks.jsonl
nice ./slab 3 8 1.5 5000 4000000 3003 >> run_checks.jsonl
nice python3 lemmaD_haar.py 80 > lemmaD_haar.out 2>&1
nice ./slab 3 4 1.0 5000 20000000 3004 >> run_checks.jsonl
echo done > run_checks.done

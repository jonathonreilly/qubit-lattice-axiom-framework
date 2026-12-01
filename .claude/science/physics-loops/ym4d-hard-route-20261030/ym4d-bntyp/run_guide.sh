#!/bin/zsh
# batch for bntyp_guide.py: numeric lock, memory check, one process at a time, lock released in a trap
REPO=~/ym4d-worker/repo
HERE=$REPO/.claude/science/physics-loops/ym4d-hard-route-20261030/ym4d-bntyp
cd $REPO
free=$(memory_pressure | tail -1 | sed 's/[^0-9]//g')
echo "memory free percent: $free  $(date -u +%H:%MZ)" > $HERE/run_guide.log
if [ "$free" -lt 50 ]; then echo "below 50 percent, not started" >> $HERE/run_guide.log; exit 1; fi
python3 scripts/lab_ops.py numeric-lock acquire --holder bntyp-1995 --purpose "row 1995 GUIDE bntyp_guide.py" --ttl-hours 1 >> $HERE/run_guide.log 2>&1 || { echo "lock not acquired" >> $HERE/run_guide.log; exit 2; }
trap 'cd $REPO; python3 scripts/lab_ops.py numeric-lock release --holder bntyp-1995 >> $HERE/run_guide.log 2>&1' EXIT
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 MKL_NUM_THREADS=1
cd $HERE
for b in 1.02 1.30 1.60; do
  nice python3 bntyp_guide.py $b 6 20000 1000 11 a A0 A1 A2 >> bntyp_L6.jsonl 2>> run_guide.log
  echo "beta $b done $(date -u +%H:%MZ)" >> run_guide.log
done
echo "all done $(date -u +%H:%MZ)" >> run_guide.log

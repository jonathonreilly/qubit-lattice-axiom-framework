#!/bin/sh
# waits for the SU(2) grid, then runs the G-U control sequentially
while ! grep -q ALLDONE runlog.txt 2>/dev/null; do sleep 30; done
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
k=0
for b in 1.1 1.5 2.0; do for d in 1 2 4; do for n in 8 12; do for r in 0 1; do
  k=$((k+1)); seed=$((500000000 + 1000003*k + 7919*r))
  nice ./uslab $n $d $b 2000 20000 $seed >> gu.jsonl
done; done; done; done
echo U1DONE >> runlog.txt

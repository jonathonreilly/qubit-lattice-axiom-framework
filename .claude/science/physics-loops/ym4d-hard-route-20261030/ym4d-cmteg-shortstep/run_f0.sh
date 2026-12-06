#!/bin/sh
# F0 plan as fixed in the note. One process, sequential.
cd "$(dirname "$0")"
out=run_f0.jsonl
: > $out
seed=1000
for beta in 1.0 1.5 2.0 2.5 3.0 4.0; do
  for d in 1 2 4; do seed=$((seed+1)); ./slab 4 $d $beta 5000 400000 $seed >> $out; done
  for d in 1 2 3 6; do seed=$((seed+1)); ./slab 6 $d $beta 5000 100000 $seed >> $out; done
  for d in 1 2 4; do seed=$((seed+1)); ./slab 8 $d $beta 5000 100000 $seed >> $out; done
done
# validation points
for beta in 4.0 8.0; do for d in 1 2; do seed=$((seed+1)); ./slab 4 $d $beta 5000 400000 $seed >> run_f0_validation.jsonl; done; done
echo done >> run_f0.done

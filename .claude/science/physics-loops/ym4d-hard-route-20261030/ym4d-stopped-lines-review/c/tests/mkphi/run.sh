#!/bin/zsh
# one process at a time
for spec in "1 3 2.58" "1 3 2.62" "1 3 2.54" "1 3 2.66" "1 2 2.55" "1 2 2.51" "1 2 2.59" "1 2 2.47" "0 1 2.28" "0 1 2.30" "0 1 2.32"; do
 for ns in 8 12; do
  nice -n 15 ./th ${=spec} 4 $ns 3000 30000 $((RANDOM+1)) >> out.txt 2>&1
 done
done
echo done >> out.txt

#!/bin/zsh
# second scan, lower couplings; one process at a time
for spec in "1 3 2.44" "1 3 2.50" "1 3 2.38" "1 2 2.44" "1 2 2.50" "1 2 2.38" "0 1 2.30"; do
 for ns in 8 12; do
  nice -n 15 ./th ${=spec} 4 $ns 3000 20000 $((RANDOM+1)) >> out.txt 2>&1
 done
done
echo done2 >> out.txt

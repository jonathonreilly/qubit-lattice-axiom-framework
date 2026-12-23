#!/bin/zsh
# third scan: locate the critical coupling at Ns = 8, one process at a time
for spec in "1 3 2.32" "1 3 2.26" "1 3 2.20" "1 3 2.14" "1 2 2.32" "1 2 2.26" "1 2 2.20" "1 2 2.14" "0 1 2.26" "0 1 2.30" "0 1 2.34"; do
  nice -n 15 ./th ${=spec} 4 8 3000 30000 $((RANDOM+1)) >> out.txt 2>&1
done
echo done3 >> out.txt

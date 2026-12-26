#!/bin/zsh
# D=2 against 4: du Phi = 16 D^4 beta [ d(D) - d(2D) ], d = e^u P01 - e^-u P23
cd "(SSD)/Mac Storage/Work/Codex/ym4d/review-c/work/agents/challenge-c"
out=scan_D2.txt; : > $out
for b in 2.2 3 5 10; do for u in 0.25 0.5 1 1.5 2 3 4 5 6 8; do
 ./mc 2 $b $u 5000 300000 4 11 >> $out
 ./mc 4 $b $u 2000 24000 4 12 >> $out
done; done
echo done >> $out

#!/bin/bash
# c_1 at N/2 for unequal space sides (one colour in the lowest shell). Arguments of tw2p: N L1 L2 L3 2 [holonomies]
cd "$(dirname "$0")"
date
echo "# twist in three planes"
for s in "2 3 5" "2 4 5" "2 4 6" "2 5 6" "3 4 5" "2 3 7"; do for n in 5 9 13; do ./tw2p $n $s 2; done; done
echo "# twist in the plane 12 only"
for s in "2 3 2" "2 4 2" "2 6 2" "2 8 2" "3 4 2" "3 5 2" "3 6 2" "2 4 3" "2 5 4"; do for n in 5 9 13; do ./tw2p $n $s 2 0120; done; done
date

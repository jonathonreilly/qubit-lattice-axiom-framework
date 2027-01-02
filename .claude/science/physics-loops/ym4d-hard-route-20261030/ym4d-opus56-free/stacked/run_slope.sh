#!/bin/bash
# c_1 at N/2 in long twisted boxes, one run after the other
cd "$(dirname "$0")"
date
for a in "9 1" "11 1" "13 1" "15 1" "11 2" "13 2" "15 2" "17 2" "19 2" "21 2" "13 3" "15 3" "17 3" "19 3" "21 3" "9 4" "11 4" "13 4" "15 4" "17 4" "19 4" "13 5" "15 5" "17 5" "19 5"; do set -- $a; ./tw2p $1 $2 $2 $2 2; done
date

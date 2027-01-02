#!/bin/bash
# TRIVIAL pin (all outer links = 1) with one small instanton inside the window: classical lowest value of Mtilde on C, without and with (11)
while read r n; do ./sing 8 2 $r sing.bin $n; ./hhf 3 8 2 0 1 0 0 12 -999 sing.bin | tail -2; done <<X
2 0
2.5 0
2.5 5
3 0
3 5
3 20
X
rm -f sing.bin

#!/bin/bash
# classical limit check after the bug fix, then (6,1) with f(m+2b)^2 = 5 at beta = 10, 4, 2.5, with (11)
./con 3 1 0.2 1 0 2000 0.004 4 50 20 1 -1
for be in 10 4 2.5; do ./con 6 1 0.078125 1 0 $be 0.006 4 40 45 1 -1; done

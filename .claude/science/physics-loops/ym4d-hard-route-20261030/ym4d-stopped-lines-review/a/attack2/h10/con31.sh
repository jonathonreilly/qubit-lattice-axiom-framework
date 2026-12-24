#!/bin/bash
# (3,1), h=0, trial functions that satisfy (11).  First the constant field pin f=0.2, then the trivial pin.
for be in 40 20 10 6 4 3; do ./con 3 1 0.2 1 0 $be 0.004 8 25 60 1 -1; done

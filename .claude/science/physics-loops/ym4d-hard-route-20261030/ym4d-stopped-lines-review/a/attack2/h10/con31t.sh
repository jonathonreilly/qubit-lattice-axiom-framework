#!/bin/bash
# (3,1), h=0, trivial pin f=0, trial functions that satisfy (11)
for be in 40 10 4 2.5; do ./con 3 1 0 1 0 $be 0.004 8 40 60 1 -1; done

#!/bin/bash
# (4,2) with f(m+2b)^2 = 5 and (4,1) with f(m+2b)^2 = 5, trial functions that satisfy (11)
for be in 10 4; do ./con 4 2 0.078125 1 0 $be 0.004 4 50 60 1 -1; done
for be in 10 4 2.5; do ./con 4 1 0.138889 1 0 $be 0.004 5 40 60 1 -1; done

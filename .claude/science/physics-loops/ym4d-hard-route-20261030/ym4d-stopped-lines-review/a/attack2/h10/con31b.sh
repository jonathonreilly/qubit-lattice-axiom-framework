#!/bin/bash
# (3,1): trivial pin f=0, h=0, with (11); then lower beta for the constant field pin
for be in 40 10 4; do ./con 3 1 0 1 0 $be 0.004 8 25 60 1 -1; done
for be in 3 2.5 2; do ./con 3 1 0.2 1 0 $be 0.003 6 40 80 1 -1; done

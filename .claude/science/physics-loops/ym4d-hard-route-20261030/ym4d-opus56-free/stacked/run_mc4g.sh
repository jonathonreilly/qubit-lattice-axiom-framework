#!/bin/zsh
# flat, long and hot twisted boxes at moderate beta (GUIDE)
for b in 1.7 1.9 2.1 2.4 3; do ./mc4g 2 4 4 4 $b 150000 1 31; done
for b in 1.9 2.1 2.2 2.4 2.7 3.5; do ./mc4g 3 4 4 4 $b 150000 1 32; done
for b in 1.9 2.1 2.3 2.6 3; do ./mc4g 3 8 2 2 $b 300000 1 33; done
for b in 1.9 2.1 2.3 2.6 3; do ./mc4g 3 6 6 2 $b 130000 1 34; done
for b in 2.1 2.3 2.5 2.8; do ./mc4g 5 8 2 2 $b 200000 1 35; done
for b in 2.2 2.4 2.7; do ./mc4g 5 4 4 4 $b 100000 1 36; done
for b in 2.1 2.3 2.7; do ./mc4g 3 6 6 6 $b 40000 1 37; done

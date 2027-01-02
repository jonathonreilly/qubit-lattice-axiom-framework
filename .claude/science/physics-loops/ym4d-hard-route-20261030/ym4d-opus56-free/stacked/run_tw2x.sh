#!/bin/bash
# X = d c_1/d kappa (single-plaquette quartic term) at the distance N/2 for the 100 boxes of tw2_scan.txt (parts A to C)
awk '/^# D/{exit} /^# C/{m=1} /^[0-9]/{split($1,d,"x"); split($2,t,"="); sub(":","",t[2]); if(d[1]%2==1 && t[2]==d[1]/2) print d[1],d[2],d[3],d[4],m+0}' tw2_scan.txt | sort -u | while read a b c d m; do
  if [ "$m" = 1 ]; then echo -n "tw12 "; ./tw2x $a $b $c $d 2 0120; else echo -n "tw3 "; ./tw2x $a $b $c $d 2; fi; done

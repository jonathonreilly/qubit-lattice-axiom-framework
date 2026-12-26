#!/bin/sh
# map side: b=3, D=2 (tori 2 and 4), Simpson nodes s=k/8
for b in 2.0 2.25 2.5 2.75 3.0; do
 for k in 1 2 3 4 5 6 7 8; do
  s=$(echo "scale=4; $k/8" | bc)
  ./mc 3 $b 2 $s 160000 16000 $((1000+k)) >> b3D2-map.log
 done
done

#!/bin/sh
# Wilson side: D=6 (tori 6 and 12)
for b in "$@"; do
  ./mc 0 $b 6 1 44000 1100 77 >> b3D2-wilson.log
done

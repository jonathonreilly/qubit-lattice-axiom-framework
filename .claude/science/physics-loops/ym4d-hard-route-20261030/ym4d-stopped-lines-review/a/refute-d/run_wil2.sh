#!/bin/sh
# Wilson side, second seed
for b in "$@"; do
  ./mc 0 $b 6 1 44000 1100 178 >> b3D2-wilson.log
done

#!/bin/zsh
# P6: one process, small runs first
cd "$(dirname "$0")"
for r in "16 2 3.6" "32 2 3.6" "16 2 4.6" "32 2 4.6" ; do set -- ${=r}; ./sheetflip $1 $2 $3 $3 0 1000 10000 11 3 1; done
for r in "16 4 4.4" "32 4 4.4" "16 4 7" "32 4 7" "64 4 4.4" "64 4 7"; do set -- ${=r}; ./sheetflip $1 $2 $3 $3 0 1000 6000 12 3 1; done
echo done

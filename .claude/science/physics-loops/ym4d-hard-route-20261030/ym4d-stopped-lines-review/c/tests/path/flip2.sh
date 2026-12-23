#!/bin/zsh
# P6, second part: starts a run only while the subagent's simulation (z2) is not running, so that there is one process at a time
cd "$(dirname "$0")"
w(){ while pgrep -f "challenge-c/z2" >/dev/null; do sleep 3; done; }
for r in "32 2 4.6" ; do set -- ${=r}; w; ./sheetflip $1 $2 $3 $3 0 1000 10000 11 3 1; done
for r in "16 4 4.4" "32 4 4.4" "16 4 7" "32 4 7" "64 4 4.4" "64 4 7"; do set -- ${=r}; w; ./sheetflip $1 $2 $3 $3 0 1000 6000 12 3 1; done
echo done

#!/bin/zsh
# usage: build.sh Module1 Module2 ...   (modules compiled in the given order)
# Row 2344 build recipe (same as ~/lean-runs/cubic1930/build.sh): Lean 4.33.1 through
# `lake env` of the built SA release; outputs only under r2344/out.
S="/Volumes/SANDISK SSD/lean-replay/r2344"
cd ~/ym4d-papers/sa-ym4-lean-full || exit 1
mkdir -p "$S/logs" "$S/out/GapChain"
for M in "$@"; do
  while :; do
    F=$(memory_pressure -Q | tail -1 | grep -o "[0-9]*")
    [ "$F" -ge 40 ] && break
    echo "$(date -u +%TZ) wait $M free=$F" >> "$S/logs/build.log"; sleep 30
  done
  echo "$(date -u +%TZ) start $M free=$F" >> "$S/logs/build.log"
  nice -n 15 ~/.elan/bin/lake env sh -c "LEAN_PATH=\"\$LEAN_PATH:$S/out\" lean -R \"$S/src\" -o \"$S/out/GapChain/$M.olean\" -i \"$S/out/GapChain/$M.ilean\" \"$S/src/GapChain/$M.lean\"" > "$S/logs/$M.log" 2>&1 || { echo "$(date -u +%TZ) FAIL $M" >> "$S/logs/build.log"; exit 1; }
  echo "$(date -u +%TZ) ok $M" >> "$S/logs/build.log"
done
echo "$(date -u +%TZ) DONE $*" >> "$S/logs/build.log"

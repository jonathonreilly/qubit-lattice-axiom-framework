#!/bin/zsh
# usage: try.sh Module ...  -- test compile into out-t (does not touch out/).
# out-t holds symlinks to the finished base objects of out/ plus the test objects.
S="/Volumes/SANDISK SSD/lean-replay/r2350"
cd ~/ym4d-papers/sa-ym4-lean-full || exit 1
mkdir -p "$S/logs-t" "$S/out-t/GapChain"
for f in "$S"/out/GapChain/*.olean(N) "$S"/out/GapChain/*.ilean(N); do
  [ -e "$S/out-t/GapChain/${f:t}" ] || ln -s "$f" "$S/out-t/GapChain/${f:t}"
done
for M in "$@"; do
  F=$(memory_pressure -Q | tail -1 | grep -o "[0-9]*")
  [ "$F" -ge 40 ] || { echo "free=$F below 40, not launched: $M"; exit 2; }
  T0=$(date -u +%TZ)
  nice -n 15 ~/.elan/bin/lake env sh -c "LEAN_PATH=\"\$LEAN_PATH:$S/out-t\" lean -R \"$S/src\" -o \"$S/out-t/GapChain/$M.olean\" -i \"$S/out-t/GapChain/$M.ilean\" \"$S/src/GapChain/$M.lean\"" > "$S/logs-t/$M.log" 2>&1
  RC=$?
  echo "$T0 -> $(date -u +%TZ) free=$F exit=$RC $M"
  [ $RC -eq 0 ] || exit $RC
done

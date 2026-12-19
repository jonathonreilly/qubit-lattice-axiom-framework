#!/bin/sh
# After the consumer chain: recompile the three files of this run (OneFold and OneFoldSA were edited), keep logs.
export S=/tmp/cmtew-crux-fable-lean
LANE=~/ym4d-worker/repo/.claude/science/physics-loops/ym4d-hard-route-20261030
cp "$LANE/ym4d-cmtew-crux-fable/GapChain/OneFold.lean" "$LANE/ym4d-cmtew-crux-fable/GapChain/OneFoldSA.lean" "$LANE/ym4d-cmtew-crux-fable/GapChain/OneFoldGap.lean" "$S/src/GapChain/"
cd "$HOME/ym4d-papers/sa-ym4-lean-full" || exit 9
for M in OneFold OneFoldSA OneFoldGap; do
  F=$(memory_pressure -Q | tail -1 | grep -o "[0-9]*")
  echo "=== $M start $(date -u +%H:%M:%SZ) free=$F"
  /usr/bin/time -l nice lake env sh -c 'LEAN_PATH="$LEAN_PATH:$S/out" lean -R "$S/src" -o "$S/out/GapChain/'$M'.olean" -i "$S/out/GapChain/'$M'.ilean" "$S/src/GapChain/'$M'.lean"' > "$S/out/$M.log" 2>&1
  rc=$?
  echo "=== $M rc=$rc end $(date -u +%H:%M:%SZ) maxrss=$(grep 'maximum resident' "$S/out/$M.log" | awk '{print $1}')"
  if [ $rc -ne 0 ]; then grep -n "error" -A6 "$S/out/$M.log" | head -40; exit $rc; fi
done
echo POSTDONE

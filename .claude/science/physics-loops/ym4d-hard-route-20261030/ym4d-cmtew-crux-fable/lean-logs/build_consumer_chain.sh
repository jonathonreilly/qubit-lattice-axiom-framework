#!/bin/sh
# Compile the consumer chain and OneFoldGap in import order. Waits for 50 percent free memory before each module.
export S=/tmp/cmtew-crux-fable-lean
cd "$HOME/ym4d-papers/sa-ym4-lean-full" || exit 9
for M in Stage2 Stage3 Stage3b Stage4 Final Purity PurIo Offset CubicSeed SeedConsumer OneFoldGap; do
  while :; do
    F=$(memory_pressure -Q | tail -1 | grep -o "[0-9]*")
    [ "$F" -ge 50 ] && break
    echo "=== $M wait free=$F $(date -u +%H:%M:%SZ)"; sleep 30
  done
  echo "=== $M start $(date -u +%H:%M:%SZ) free=$F"
  /usr/bin/time -l nice lake env sh -c 'LEAN_PATH="$LEAN_PATH:$S/out" lean -R "$S/src" -o "$S/out/GapChain/'$M'.olean" -i "$S/out/GapChain/'$M'.ilean" "$S/src/GapChain/'$M'.lean"' > "$S/out/$M.log" 2>&1
  rc=$?
  echo "=== $M rc=$rc end $(date -u +%H:%M:%SZ) maxrss=$(grep 'maximum resident' "$S/out/$M.log" | awk '{print $1}')"
  if [ $rc -ne 0 ]; then grep -n "error" "$S/out/$M.log" | head -20; exit $rc; fi
done
echo ALLDONE

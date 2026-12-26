#!/bin/sh
# Compile the Wilson/SA chain for OneFoldSA in import order. Stops at the first failure.
export S=/tmp/cmtew-crux-fable-lean
cd "$HOME/ym4d-papers/sa-ym4-lean-full" || exit 9
for M in LemmaM1 SequenceLemma Wilson Transfer Trace Periodic Assembly Stage0 SeedStatement OneFoldSA; do
  echo "=== $M start $(date -u +%H:%M:%SZ)"
  /usr/bin/time -l nice lake env sh -c 'LEAN_PATH="$LEAN_PATH:$S/out" lean -R "$S/src" -o "$S/out/GapChain/'$M'.olean" -i "$S/out/GapChain/'$M'.ilean" "$S/src/GapChain/'$M'.lean"' > "$S/out/$M.log" 2>&1
  rc=$?
  echo "=== $M rc=$rc end $(date -u +%H:%M:%SZ) maxrss=$(grep 'maximum resident' "$S/out/$M.log" | awk '{print $1}')"
  if [ $rc -ne 0 ]; then grep -n "error" "$S/out/$M.log" | head -20; exit $rc; fi
done
echo ALLDONE

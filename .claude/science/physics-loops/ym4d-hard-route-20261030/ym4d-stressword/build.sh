#!/bin/zsh
# Plain-lean build of the committed gap chain (v4.33.1) against the release fixture. Row 2221.
set -u
ROOT=$HOME/lean-replay/r2221
R="/Volumes/SANDISK SSD/Mac Storage/Developer/lean-fixtures/sa-ym4-lean-3932084a/full/YM4 Lean"
LP="$ROOT/build"
LP="$LP:$R/.lake/build/lib/lean"
for p in mathlib batteries aesop Qq plausible proofwidgets importGraph LeanSearchClient Cli; do LP="$LP:$R/.lake/packages/$p/.lake/build/lib/lean"; done
export LEAN_PATH="$LP"
LEAN=$HOME/.elan/toolchains/leanprover--lean4---v4.33.1/bin/lean
cd $ROOT/src
for M in "$@"; do
  F=${M//./\/}.lean
  OUT=$ROOT/build/${M//./\/}
  mkdir -p $(dirname $OUT)
  FREE=$(memory_pressure -Q | awk '/free percentage/ {print $5}' | tr -d '%')
  echo "== $M start $(date -u +%H:%M:%SZ) free=$FREE%"
  if [ "$FREE" -lt 40 ]; then echo "ABORT: free memory $FREE% < 40%"; exit 3; fi
  /usr/bin/time -l nice -n 10 $LEAN -j1 -M 12000 -o $OUT.olean -i $OUT.ilean $F > $ROOT/logs/$M.out 2> $ROOT/logs/$M.time
  RC=$?
  echo "== $M rc=$RC end $(date -u +%H:%M:%SZ) $(grep -E 'maximum resident|peak memory footprint|real' $ROOT/logs/$M.time | tr -s ' ' | tr '\n' ' ')"
  grep -c "error" $ROOT/logs/$M.out | sed 's/^/errors-lines: /'
  if [ $RC -ne 0 ]; then tail -30 $ROOT/logs/$M.out; exit $RC; fi
done

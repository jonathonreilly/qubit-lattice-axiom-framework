#!/bin/zsh
set -eu
set -o pipefail
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
LIB=../.claude/science/physics-loops/ym4d-hard-route-20261030/library
print 'Source checksums (SHA-256)'
shasum -a 256 "$LIB/next-plan-2545-astra63.md" "$LIB/next-plan-2545-astra63-check.md" "$LIB/plan-2524-D-astra63.md" ../BRIEF.txt
print 'Local sources and successful logs (SHA-256)'
shasum -a 256 Joint.lean Bounds.lean Margin.lean guard.sh lean-02.log lean-04.log lean-06.log
for pair in 'Joint:02' 'Bounds:04' 'Margin:06'; do
  ns=${pair%:*}
  run=${pair#*:}
  awk '/^theorem / {if(need) exit 1; need=$2; n++}
      /^#print axioms / {if(need!=$3) exit 1; need=""}
      END {if(need || n==0) exit 1; print FILENAME,n,"theorem/print pairs"}' "$ns.lean"
  if grep -En 'native_decide|sorry|admit|^axiom ' "$ns.lean" "lean-$run.log"; then exit 1; fi
  diff -u <(awk -v ns="$ns" '/^theorem / {print ns "." $2}' "$ns.lean") <(cut -d"'" -f2 "lean-$run.log")
  grep -xF 'Positive process control ok' "preflight-$run.log"
  grep -xF 'lsof lean status 1' "preflight-$run.log"
  awk '/^Free percent / {print; ok=($3>=40)} END {if(!ok)exit 1}' "preflight-$run.log"
  while IFS= read -r line; do grep -xqF -- "$line" ../plan-2545-S.md; done < "lean-$run.log"
done
grep -xqF 'RESULT:' <(tail -n 1 ../plan-2545-S.md | cut -c1-7)
test $(grep -c '^RESULT:' ../plan-2545-S.md) -eq 1
print 'Successful logs and result line present'

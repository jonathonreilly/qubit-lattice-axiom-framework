#!/bin/zsh
# Row 2498: owner 2026-12-18 "just ask astra 6.3 max instead": next-run plan on gpt-6.3-astra max via run-mini.sh; retry every 30 min on a usage limit.
R=$(cd $HOME/ym4d-runs && pwd -P); W=$R/plan-2498; O=$W/next-plan-2498.md
i=0
while true; do
  i=$((i+1)); zsh $R/run-mini.sh 2498 plan-2498
  cp $R/runs/2498/run.jsonl $W/run-$i.jsonl 2>/dev/null; cp $R/runs/2498/run.err $W/run-$i.err 2>/dev/null
  if grep -q 'usage limit' $W/run-$i.jsonl $W/run-$i.err 2>/dev/null && ! grep -q '^RESULT:' $O 2>/dev/null; then cp $O $W/partial-$i.md 2>/dev/null; print "[$(date -u +%FT%TZ)] 2498 usage limit (session $i); retry in 30 min" >> $R/runs.log; sleep 1800; continue; fi
  break
done
touch $W/run.done

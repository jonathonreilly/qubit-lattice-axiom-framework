#!/bin/zsh
# Row 2553: new crux plan (owner standing go-ahead 12-21) on gpt-6.3-astra max via run-mini.sh; retry every 30 min on a usage limit.
R=$(cd $HOME/ym4d-runs && pwd -P); W=$R/astra-plan-2553; O=$W/next-plan-2553.md
i=0
while true; do
  i=$((i+1)); zsh $R/run-mini.sh 2553 astra-plan-2553
  cp $R/runs/2553/run.jsonl $W/run-$i.jsonl 2>/dev/null; cp $R/runs/2553/run.err $W/run-$i.err 2>/dev/null
  if grep -q 'usage limit' $W/run-$i.jsonl $W/run-$i.err 2>/dev/null && ! grep -q '^RESULT:' $O 2>/dev/null; then cp $O $W/partial-$i.md 2>/dev/null; print "[$(date -u +%FT%TZ)] 2553 usage limit (session $i); retry in 30 min" >> $R/runs.log; sleep 1800; continue; fi
  break
done
touch $W/run.done

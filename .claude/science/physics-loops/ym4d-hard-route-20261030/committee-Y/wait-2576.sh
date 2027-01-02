#!/bin/zsh
# Row 2576: author run P of the row 2569 plan on gpt-6.3-astra max via run-mini.sh. Restarts on the same files (text Continue) until a RESULT line, at most 8 finished sessions; waits 30 min on a usage limit.
R=$(cd $HOME/ym4d-runs && pwd -P); W=$R/plan-2569-P; O=$W/plan-2569-P.md
i=0; done_n=0; cp $W/BRIEF.txt $W/BRIEF-first.txt
while true; do
  i=$((i+1)); zsh $R/run-mini.sh 2576 plan-2569-P
  cp $R/runs/2576/run.jsonl $W/run-$i.jsonl 2>/dev/null; cp $R/runs/2576/run.err $W/run-$i.err 2>/dev/null
  grep -q '^RESULT:' $O 2>/dev/null && break
  [[ -s $O ]] && { cp $O $W/partial-$i.md; cp $W/BRIEF-continue.txt $W/BRIEF.txt; }
  if grep -q 'usage limit' $W/run-$i.jsonl $W/run-$i.err 2>/dev/null; then print "[$(date -u +%FT%TZ)] 2576 usage limit (session $i); retry in 30 min" >> $R/runs.log; sleep 1800; continue; fi
  done_n=$((done_n+1)); (( done_n >= 8 )) && break; sleep 20
done
touch $W/run.done

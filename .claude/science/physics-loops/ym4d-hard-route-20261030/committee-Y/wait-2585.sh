#!/bin/zsh
# Row 2585: author run R of the row 2583 plan on gpt-6.3-astra max via run-mini.sh. One first session and one reserved continuation (text Resume) on the same files; stops at a RESULT line. A usage limit or a failed session is an interruption: it is not counted, and the runner waits 30 min.
R=$(cd $HOME/ym4d-runs && pwd -P); W=$R/plan-2583-R; O=$W/plan-2583-R.md
i=0; done_n=0; bad=0; cp $W/BRIEF.txt $W/BRIEF-first.txt; print 0 > $W/FINISHED-SESSIONS
while true; do
  i=$((i+1)); zsh $R/run-mini.sh 2585 plan-2583-R
  cp $R/runs/2585/run.jsonl $W/run-$i.jsonl 2>/dev/null; cp $R/runs/2585/run.err $W/run-$i.err 2>/dev/null
  grep -q '^RESULT:' $O 2>/dev/null && break
  [[ -s $O ]] && { cp $O $W/partial-$i.md; cp $W/BRIEF-resume.txt $W/BRIEF.txt; }
  if ! tail -3 $W/run-$i.jsonl | grep -q '"type":"turn.completed"'; then
    bad=$((bad+1)); print "[$(date -u +%FT%TZ)] 2585 session $i interrupted (usage limit or stop); retry in 30 min" >> $R/runs.log
    (( bad >= 200 )) && break; sleep 1800; continue
  fi
  done_n=$((done_n+1)); print $done_n > $W/FINISHED-SESSIONS; (( done_n >= 3 )) && break; sleep 20
done
touch $W/run.done

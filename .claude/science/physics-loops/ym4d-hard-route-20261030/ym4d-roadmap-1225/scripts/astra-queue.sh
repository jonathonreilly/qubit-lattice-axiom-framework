#!/bin/zsh
# Paced queue of roadmap jobs for Astra 6.3 max on the Mac mini, one at a time. Lines in astra-queue.txt: "row folder outfile". A job is finished when its outfile has a line RESULT:, or after 4 sessions.
R=$(cd $HOME/ym4d-runs && pwd -P); P=$HOME/ym4d-pace
mkdir $P/.aqlock 2>/dev/null || exit 0; trap 'rmdir $P/.aqlock' EXIT; trap 'exit 1' INT TERM HUP
while :; do
  row=; while read -r a b c; do [[ -n $c && -d $R/$b && ! -e $R/$b/run.done ]] && { row=$a; W=$R/$b; F=$b; O=$W/$c; break; }; done < $P/astra-queue.txt
  [[ -z $row || -e $P/pause ]] && { sleep 120; continue; }
  zsh $P/astra-gate.sh 0; PACE=off zsh $R/run-mini.sh $row $F
  i=1; while [[ -e $W/run-$i.jsonl ]]; do i=$((i+1)); done; cp $R/runs/$row/run.jsonl $W/run-$i.jsonl; cp $R/runs/$row/run.err $W/run-$i.err
  grep -q '^RESULT:' $O 2>/dev/null && { touch $W/run.done; continue; }
  grep -qiE 'usage limit' $W/run-$i.jsonl $W/run-$i.err && { rm -f $W/run-$i.jsonl $W/run-$i.err; print "[$(date -u +%FT%TZ)] $row usage limit; retry in 30 min" >> $R/runs.log; sleep 1800; continue; }
  k=$(($(cat $W/.sessions 2>/dev/null || echo 0)+1)); print $k > $W/.sessions; (( k >= 4 )) && touch $W/run.done; sleep 60
done

#!/bin/zsh
# Standing Google queue (owner 2026-12-24: use the Carbon allowance every week; 2026-12-25: gently). Takes the first unfinished folder named in queue.txt; one agy session at a time, unmodified client, whole jobs only.
# A folder is finished when it holds run.done (STOP written, or 3 sessions). Append names to queue.txt to add work; a file "pause" here holds the queue. A file MODEL in a folder names another model.
# Pace: at most PERDAY session starts in any 24 hours, so that the weekly allowance is spread out (the client does not show weekly use).
Q=$HOME/ym4d-lead/carbon-queue; C=$HOME/ym4d-lead/committee/committee.log; PERDAY=${PERDAY:-6}; log(){ print "[$(date -u +%FT%TZ)] $*" >> $C; }
mkdir $Q/.lock 2>/dev/null || exit 0; trap 'rmdir $Q/.lock' EXIT; trap 'exit 1' INT TERM HUP
while :; do
  while pgrep -f '^agy -p' >/dev/null || [[ -e $Q/pause ]]; do sleep 60; done
  N=; for n in ${(f)"$(<$Q/queue.txt)"}; do [[ -d $Q/$n && ! -e $Q/$n/run.done ]] && { N=$Q/$n; break; }; done
  [[ -z $N ]] && { sleep 120; continue; }
  touch $Q/starts; now=$(date +%s); while (( $(awk -v t=$((now-86400)) '$1>t' $Q/starts | wc -l) >= PERDAY )); do sleep 300; now=$(date +%s); done
  i=1; while [[ -e $N/run-$i.jsonl ]]; do i=$((i+1)); done; P="$(<$N/BRIEF.txt)"; M=gemini-4-carbon-high; [[ -s $N/MODEL ]] && M=$(<$N/MODEL)
  [[ -s $N/attack.md ]] && P+=$'\n\n'"An earlier session of this job has already worked in this folder. Read ./attack.md first and go on from there."
  log "start carbon queue ${N:t} session $i $M"; t0=$(date +%s)
  (cd $N && agy -p "$P" --model $M --dangerously-skip-permissions --sandbox --output-format stream-json > run-$i.jsonl 2> run-$i.err); rc=$?
  (( $(date +%s) - t0 > 300 )) && print $t0 >> $Q/starts
  if grep -q RESOURCE_EXHAUSTED $N/run-$i.err $N/run-$i.jsonl 2>/dev/null || tail -c 3000 $N/run-$i.jsonl | grep -q 'quota reached'; then log "carbon queue quota exhausted; retry in 30 min"; sleep 1800; continue; fi
  k=$(($(cat $N/.sessions 2>/dev/null || echo 0)+1)); echo $k > $N/.sessions; log "end carbon queue ${N:t} session $i rc=$rc"
  [[ -e $N/STOP ]] || (( k >= 3 )) && touch $N/run.done; sleep 20
done

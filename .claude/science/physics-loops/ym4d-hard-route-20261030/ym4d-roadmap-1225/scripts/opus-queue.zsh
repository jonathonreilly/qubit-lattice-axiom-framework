#!/bin/zsh
# Paced queue of Claude Opus 5.6 runs, one at a time (owner 2026-12-25: run the roadmap gently on all models, so that the allowance lasts the week).
# usage: opus-queue.zsh <ceiling % of the week> [jail]. Works on both machines. Folders are named in queue.txt beside this script, one per line: "row folder [rounds]".
# A round starts only when the week's use is on or below a straight line to the ceiling (pace.py); a round that gets 6 points ahead of the line is paused and continued later.
# A folder is finished (run.done) after its rounds, at a file STOP, or at a safeguard refusal (REFUSED; the brief is never reworded). A file "pause" here holds everything.
H=${0:A:h}; CEIL=$1; JAIL=$2; unset CLAUDECODE CLAUDE_CODE_ENTRYPOINT CLAUDE_CODE_SESSION_ID ANTHROPIC_API_KEY
export PATH=$HOME/.local/bin:/opt/homebrew/bin:$PATH OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
export CLAUDE_CODE_DISABLE_AUTO_MEMORY=1 CLAUDE_CODE_DISABLE_REFUSAL_FALLBACK=1 CLAUDE_CODE_PRINT_BG_WAIT_CEILING_MS=21600000 CLAUDE_CODE_SUBAGENT_MODEL=claude-opus-5-6
mkdir $H/.qlock 2>/dev/null || { print "already running"; exit 0; }; trap 'rmdir $H/.qlock' EXIT; trap 'exit 1' INT TERM HUP
log(){ print "[$(date -u +%FT%TZ)] queue $*" >> $H/runs.log; }
# the newest reading of the weekly use, "percent resetsAt"
note(){ local x=$(jq -r 'select(.type=="rate_limit_event")|.rate_limit_info.unifiedWindows.seven_day|select(.!=null)|"\(.utilization*100) \(.resetsAt)"' $1 2>/dev/null | tail -1); [[ -n $x ]] && print -- $x > $H/use.now; }
pace(){ python3 $H/pace.py $(<$H/use.now) $CEIL; }
log "start, ceiling $CEIL% of the week"
while :; do
  row=; while read -r a b c; do [[ -n $b && -d $H/$b && ! -e $H/$b/run.done ]] && { row=$a; W=$H/$b; N=${c:-3}; break; }; done < $H/queue.txt
  [[ -z $row || -e $H/pause ]] && { sleep 120; continue; }
  pgrep -f 'run-paced.zsh|run-mini-free.sh' > /dev/null && { sleep 120; continue; }
  [[ $(pace) == GO* ]] || { sleep 600; continue; }
  D=$H/runs/$row; mkdir -p $D; k=1; while [[ -e $D/round$k.jsonl ]]; do k=$((k+1)); done; J=$D/round$k.jsonl; cd $W
  res=(); P="$(<BRIEF.txt)"; [[ -s .session ]] && { res=(--resume $(<.session)); P="$(<$H/gentle-continue.txt)"; [[ -s CONT.txt ]] && P="$(<CONT.txt)"; }
  pre=(); [[ $JAIL == jail ]] && pre=(sandbox-exec -D W="$(pwd -P)" -D H="$HOME" -f $H/jail.sb)
  log "$row round $k start, use/line $(pace)"
  nice -n 5 $pre claude -p "$P" --safe-mode --disable-slash-commands --system-prompt-file $H/free-system.txt --model claude-opus-5-6 --effort max --permission-mode bypassPermissions \
    --tools "Bash,Read,Edit,Write,Glob,Grep,Task,TaskStop,Monitor,WebSearch,WebFetch" --disallowedTools "Bash(git push:*)" "Bash(gh:*)" "Bash(ssh:*)" "Bash(scp:*)" "Bash(rsync:*)" "Bash(find /:*)" "Bash(find ~:*)" "Bash(mdfind:*)" "Bash(locate:*)" "Bash(security:*)" "Bash(/usr/bin/security:*)" \
    $res --output-format stream-json --verbose < /dev/null > $J 2>> $D/run.err &
  pid=$!; why=
  while kill -0 $pid 2>/dev/null; do
    sleep 30; note $J; [[ -e $H/pause ]] && why="pause file"
    [[ -s $H/use.now ]] && { x=($(python3 $H/pace.py $(<$H/use.now) $CEIL -6)); [[ $x[1] == WAIT ]] && why="ahead of the weekly line"; }
    [[ -n $why ]] && { kill -INT $pid; sleep 15; kill $pid 2>/dev/null; break; }
  done
  wait $pid; rc=$?; note $J; log "$row round $k rc=$rc ${why:+paused: $why, }use/line $(pace)"
  [[ -s .session ]] || { s=$(head -1 $J | jq -r '.session_id // empty' 2>/dev/null); [[ -n $s ]] && print $s > .session; }
  if [[ -e STOP ]]; then touch run.done; log "$row done: STOP"; continue; fi
  if grep -qE '"subtype":"model_refusal|"stop_reason":"refusal"|"api_refusal_category":"[a-z]' $J; then touch REFUSED run.done; log "$row stopped: safeguard refusal"; continue; fi
  [[ -n $why ]] && { sleep 60; continue; }
  if (( rc )); then
    f=$(($(cat .fails 2>/dev/null || echo 0)+1)); print $f > .fails; t=$(jq -r 'select(.type=="rate_limit_event" and .rate_limit_info.status=="rejected")|.rate_limit_info.resetsAt // empty' $J 2>/dev/null | tail -1)
    if [[ -n $t ]] && (( t > $(date +%s) )); then print 0 > .fails; log "$row limit reached, waits until $(date -u -r $t +%FT%TZ)"; while (( $(date +%s) < t + 120 )); do sleep 60; done; continue; fi
    (( f >= 3 )) && { touch run.done FAILED; log "$row stopped: 3 failures"; }; sleep 300; continue
  fi
  print 0 > .fails; n=$(($(cat .rounds 2>/dev/null || echo 0)+1)); print $n > .rounds; (( n >= N )) && { touch run.done; log "$row done: $n rounds"; }
done

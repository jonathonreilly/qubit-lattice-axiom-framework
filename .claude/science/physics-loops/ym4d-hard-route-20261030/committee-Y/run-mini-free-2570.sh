#!/bin/zsh
# FABLE_FREE=1 mode of run-mini-fable.sh (owner 2026-12-22): Claude Opus 5.6 with no CLAUDE.md, skills, memory, hooks or connectors, and a short
# system prompt in place of the Claude Code one (Anthropic Opus 5.6 guide read 2026-12-22).
# The same session is continued up to FABLE_ROUNDS times, or until the model writes a file named STOP.
export PATH=$HOME/.local/bin:/opt/homebrew/bin:$PATH CLAUDE_CODE_DISABLE_AUTO_MEMORY=1 CLAUDE_CODE_DISABLE_REFUSAL_FALLBACK=1 CLAUDE_CODE_PRINT_BG_WAIT_CEILING_MS=21600000 CLAUDE_CODE_SUBAGENT_MODEL=claude-opus-5-6
R=$(cd $HOME/ym4d-runs && pwd -P); row=$1; W=$R/$2; D=$R/runs/$row; mkdir -p $D
M=${FABLE_MODEL:-claude-opus-5-6}; E=${FABLE_EFFORT:-max}; N=${FABLE_ROUNDS:-10}
print "[$(date -u +%FT%TZ)] start $row $M $E free $2" >> $R/runs.log
cd $W; P="$(<BRIEF.txt)"; res=(); sid=; fail=0; : > $D/run.err
for ((i=1; i<=N; i++)); do
  nice -n 5 claude -p "$P" --safe-mode --disable-slash-commands --system-prompt-file $HOME/ym4d-fable/free-system.txt --tools "Bash,Read,Edit,Write,Glob,Grep,Task,TaskStop,Monitor,WebSearch,WebFetch" --permission-mode bypassPermissions --model "$M" --effort $E $res --output-format stream-json --verbose \
    --disallowedTools "Bash(git push:*)" "Bash(gh:*)" "Bash(ssh:*)" "Bash(scp:*)" "Bash(rsync:*)" "Bash(find /:*)" "Bash(find ~:*)" "Bash(mdfind:*)" "Bash(locate:*)" \
    < /dev/null > $D/round$i.jsonl 2>> $D/run.err
  rc=$?; print "[$(date -u +%FT%TZ)] $row round $i rc=$rc" >> $R/runs.log
  [[ -z $sid ]] && sid=$(head -1 $D/round$i.jsonl | /usr/bin/jq -r '.session_id // empty')
  [[ -e STOP ]] && break
  # A safeguard refusal ends the run (no silent switch to another model, no rewording).
  if grep -qE '"subtype":"model_refusal|"stop_reason":"refusal"|"api_refusal_category":"[a-z]' $D/round$i.jsonl; then print "[$(date -u +%FT%TZ)] $row stopped: safeguard refusal" >> $R/runs.log; touch REFUSED; break; fi
  u=$(/usr/bin/jq -r 'select(.type=="rate_limit_event")|.rate_limit_info.unifiedWindows.seven_day.utilization // empty' $D/round$i.jsonl | tail -1)
  if [[ -n $u ]] && (( u >= 0.92 )); then print "[$(date -u +%FT%TZ)] $row stopped: weekly use $u" >> $R/runs.log; break; fi
  if (( rc )); then fail=$((fail+1)); (( fail >= 3 )) && break; sleep 300; else fail=0; fi
  [[ -n $sid ]] && res=(--resume $sid)
  P="$(<$HOME/ym4d-fable/free-continue.txt)"
done
print "[$(date -u +%FT%TZ)] end $row rounds=$i rc=$rc" >> $R/runs.log; touch $D/run.done $W/run.done

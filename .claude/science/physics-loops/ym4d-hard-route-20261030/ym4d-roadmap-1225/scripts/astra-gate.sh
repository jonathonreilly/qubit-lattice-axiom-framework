#!/bin/zsh
# astra-gate.sh [lag]: returns when the weekly use of the Mini's Codex account is on or below a straight line to 90% at the end of the week, minus lag points (owner 2026-12-25: pace all models).
# Roadmap jobs call it with lag 0. Everything else (scans, paper reading, the outside thread) uses lag 10 and also waits while two sessions already run, so that roadmap jobs come first.
P=$HOME/ym4d-pace; lag=${1:-0}; mkdir -p $P
while :; do
  for f in $(ls -t $HOME/.codex/sessions/*/*/*/rollout-*.jsonl 2>/dev/null | head -30); do
    x=$(grep -o '"used_percent":[0-9.]*,"window_minutes":10080,"resets_at":[0-9]*' $f | tail -1)
    [[ -n $x ]] && { print -- $x | sed -E 's/"used_percent":([0-9.]*),.*"resets_at":([0-9]*)/\1 \2/' > $P/astra.now; break; }
  done
  [[ -s $P/astra.now ]] || print "100 1798322359" > $P/astra.now
  r=$(python3 $P/pace.py $(<$P/astra.now) 90 $lag); n=$(pgrep -f 'codex exec -m gpt-6.3-astra' | wc -l)
  if [[ $r == GO* ]] && (( lag == 0 || n < 4 )); then
    (( lag == 0 )) && exit 0
    mkdir $P/.turn 2>/dev/null && { (sleep 90; rmdir $P/.turn) > /dev/null 2>&1 &!; exit 0; }
  fi
  sleep $(( lag == 0 ? 300 : 600 + RANDOM % 120 ))
done

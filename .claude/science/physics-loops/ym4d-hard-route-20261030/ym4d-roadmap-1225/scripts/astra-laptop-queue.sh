#!/bin/zsh
# Paced queue for Astra 6.3 max on the laptop account (owner 2026-12-25: manage both Astra accounts to last 7 days, stay on the roadmap, no repeated verification passes).
# Lines in queue.txt: "row folder outfile". One session at a time. A session starts only when the weekly use is on or below a straight line from 4% to 90% at the reset.
# A job is finished when its outfile has a line RESULT:, or after 4 sessions. A file "pause" here holds the queue.
export PATH=/opt/homebrew/bin:$HOME/.npm-global/bin:$HOME/.local/bin:$PATH
Q=$HOME/ym4d-lead/astra-laptop; log(){ print "[$(date -u +%FT%TZ)] $*" >> $Q/runs.log; }
mkdir $Q/.lock$1 2>/dev/null || exit 0; trap 'rmdir $Q/.lock$1' EXIT; trap 'exit 1' INT TERM HUP
usage(){ for f in $(ls -t $HOME/.codex/sessions/*/*/*/rollout-*.jsonl 2>/dev/null | head -30); do
    x=$(grep -o '"used_percent":[0-9.]*,"window_minutes":10080,"resets_at":[0-9]*' $f | tail -1)
    [[ -n $x ]] && { print -- $x | sed -E 's/"used_percent":([0-9.]*),.*"resets_at":([0-9]*)/\1 \2/' > $Q/astra.now; break; }; done; }
while :; do
  row=; while read -r a b c; do [[ -n $c && -d $Q/$b && ! -e $Q/$b/run.done ]] && { row=$a; W=$Q/$b; O=$W/$c; break; }; done < $Q/queue$1.txt
  [[ -z $row || -e $Q/pause ]] && { sleep 120; continue; }
  while :; do usage; g=$(python3 $HOME/ym4d-lead/opus-laptop/pace.py $(<$Q/astra.now) 90); [[ $g == GO* ]] && break; sleep 600; done
  i=1; while [[ -e $W/run-$i.jsonl ]]; do i=$((i+1)); done
  log "$row session $i start, line/use $g"
  (cd $W && OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 nice -n 5 codex exec -m gpt-6.3-astra -c 'model_reasoning_effort="max"' -c sandbox_workspace_write.network_access=true -c mcp_servers.computer-use.enabled=false -c mcp_servers.node_repl.enabled=false -s workspace-write --skip-git-repo-check --json -C $W - < $W/BRIEF.txt > run-$i.jsonl 2> run-$i.err); rc=$?
  usage; log "$row session $i end rc=$rc, use $(<$Q/astra.now)"
  grep -q '^RESULT:' $O 2>/dev/null && { touch $W/run.done; continue; }
  tail -c 3000 $W/run-$i.jsonl | grep -qi 'usage limit' && { log "$row usage limit; retry in 30 min"; sleep 1800; continue; }
  k=$(($(cat $W/.sessions 2>/dev/null || echo 0)+1)); print $k > $W/.sessions; (( k >= 4 )) && touch $W/run.done; sleep 60
done

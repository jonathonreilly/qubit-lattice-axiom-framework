#!/bin/zsh
# FINISH row 2488 (owner 2026-12-18): keep the outside Astra thread (branch codex/ym4d-gap-20261215) going on the Mac mini with gpt-6.3-astra max.
# Starts at the Mini Codex reset; one fresh session after another; on a usage limit or any session without a STATUS line waits 30 min; on LEASE-HELD waits 1 h. Stop: touch $W/STOP.
export PATH=/opt/homebrew/bin:$HOME/.npm-global/bin:$PATH OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
R=$(cd $HOME/ym4d-runs && pwd -P); W=$R/gap-thread-mini; D=$R/runs/2488; mkdir -p $D
log(){ print "[$(date -u +%FT%TZ)] 2488 $*" >> $R/runs.log; }
start=$(date -j -u -f '%Y-%m-%d %H:%M' '2026-12-22 15:40' +%s)
while (( $(date +%s) < start )); do [[ -e $W/STOP ]] && exit 0; sleep 300; done
n=0
while [[ ! -e $W/STOP ]]; do
  n=$((n+1)); log "session $n start"
  ( cd $W/repo && nice -n 5 codex exec -m gpt-6.3-astra -c 'model_reasoning_effort="max"' -c sandbox_workspace_write.network_access=true -s workspace-write --skip-git-repo-check --json -C $W/repo - < $W/BRIEF.txt > $D/s$n.jsonl 2> $D/s$n.err )
  rc=$?; st=$(grep -o 'STATUS: [^"\\]*' $D/s$n.jsonl | tail -1)
  log "session $n end rc=$rc ${st:-no STATUS}"
  if [[ -z $st ]]; then sleep 1800   # usage limit, crash or cut-off session
  elif [[ $st == *LEASE-HELD* ]]; then sleep 3600
  else sleep 60; fi
done
log "stopped by STOP file"

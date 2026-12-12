#!/bin/bash
# After replay.sh has completed successfully, check the four extra logical tests.
set -euo pipefail
dir=$(cd "$(dirname "$0")" && pwd)
work="/Volumes/SANDISK SSD/lean-replay/r2352"
log="$work/logs"
mod=CheckpointChecks
tail -1 "$log/replay.log" | grep -q 'CampaignCheck exit=0$'
cp "$dir/$mod.lean" "$work/src/$mod.lean"
cd /Users/jonBridger/ym4d-papers/sa-ym4-lean-full
while :; do
  free=$(memory_pressure -Q | awk '/free percentage/{gsub("%","",$NF); print $NF}')
  [[ "$free" =~ ^[0-9]+$ ]] || exit 2
  [[ "$free" -lt 40 ]] || break
  sleep 30
done
stamp=$(date -u +%Y%m%dT%H%M%SZ)
printf '%s %s start free=%s%%\n' "$stamp" "$mod" "$free" >> "$log/check.log"
rc=0
LEAN_NUM_THREADS=1 nice -n 15 "$HOME/.elan/bin/lake" env sh -ec '
  export LEAN_PATH="$1/out:$LEAN_PATH"
  exec lean -j1 -R "$1/src" -o "$1/out/$2.olean" "$1/src/$2.lean"
' sh "$work" "$mod" > "$log/$mod-$stamp.log" 2>&1 || rc=$?
printf '%s %s exit=%d\n' "$(date -u +%FT%TZ)" "$mod" "$rc" >> "$log/check.log"
exit "$rc"

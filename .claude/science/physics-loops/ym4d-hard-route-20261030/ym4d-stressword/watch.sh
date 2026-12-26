#!/bin/zsh
# Kill lean if system free memory drops below 25 percent. Logs every 30 s.
ROOT=$HOME/lean-replay/r2221
while true; do
  FREE=$(memory_pressure -Q | awk '/free percentage/ {print $5}' | tr -d '%')
  echo "$(date -u +%H:%M:%SZ) free=$FREE% lean=$(pgrep -f 'v4.33.1/bin/lean' | tr '\n' ',')" >> $ROOT/logs/watch.log
  if [ "$FREE" -lt 25 ]; then pkill -f 'v4.33.1/bin/lean'; echo "KILL at free=$FREE%" >> $ROOT/logs/watch.log; fi
  [ -f $ROOT/STOPWATCH ] && exit 0
  sleep 30
done

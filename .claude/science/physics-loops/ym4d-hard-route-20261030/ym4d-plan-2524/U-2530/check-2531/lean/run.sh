#!/bin/zsh
# Guarded Lean run for check 2531.  usage: ./run.sh File.lean [max_seconds] [max_rss_kb]
# Refuses to start under 40 percent free memory.  Stops the job above the RSS or time cap.
f=$1; base=${f%.lean}; maxt=${2:-600}; maxrss=${3:-2500000}
free=$(memory_pressure | grep -i "free percentage" | sed 's/[^0-9]//g')
echo "System-wide memory free percentage: ${free}%" > $base.memory
if [ -z "$free" ] || [ "$free" -lt 40 ]; then echo "NOT STARTED: free memory ${free}% < 40%" > $base.log; exit 3; fi
ELAN_TOOLCHAIN=leanprover/lean4:v4.36.0 nice ~/.elan/bin/lean -j1 -M 4000 $f > $base.log 2>&1 &
pid=$!
t=0; peak=0
while kill -0 $pid 2>/dev/null; do
  rss=$(ps -o rss= -p $pid | tr -d ' ')
  if [ -n "$rss" ]; then
    [ "$rss" -gt "$peak" ] && peak=$rss
    if [ "$rss" -gt "$maxrss" ]; then kill $pid; echo "STOPPED BY GUARD: rss=${rss} KB at ${t} s" >> $base.log; break; fi
  fi
  if [ "$t" -gt "$maxt" ]; then kill $pid; echo "STOPPED BY GUARD: time ${t} s" >> $base.log; break; fi
  sleep 1; t=$((t+1))
done
wait $pid; rc=$?
echo "exit=$rc seconds=$t peak_rss_kb=$peak" >> $base.log

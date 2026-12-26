#!/bin/zsh
# usage: runlean.sh file.lean logname
# Preflight: no other lean process, at least 40 percent free memory; then one kernel run.
set -u
f=$1; log=$2
if [[ -e "$log.log" ]]; then print -u2 "log $log.log exists; choose a new name"; exit 2; fi
while true; do
  if pgrep -x lean >/dev/null 2>&1; then busy=yes; else busy=no; fi
  pct=$(memory_pressure | awk '/System-wide memory free percentage:/ {sub(/%/,"",$NF); print $NF}')
  print "$(date -u '+%FT%TZ') $log free=${pct}% other-lean=$busy" | tee -a preflight.log
  if [[ "$busy" == no ]] && (( pct >= 40 )); then break; fi
  sleep 20
done
shasum -a 256 "$f" | awk '{print $1}' > "$log.sha256"
ELAN_TOOLCHAIN=leanprover/lean4:v4.36.0 ~/.elan/bin/lean --version > "$log.version" 2>&1
ELAN_TOOLCHAIN=leanprover/lean4:v4.36.0 nice -n 10 ~/.elan/bin/lean -j1 -M 4000 "$f" > "$log.log" 2>&1
rc=$?
print $rc > "$log.exit"
print "exit=$rc lines=$(wc -l < $log.log | tr -d ' ')"
exit $rc

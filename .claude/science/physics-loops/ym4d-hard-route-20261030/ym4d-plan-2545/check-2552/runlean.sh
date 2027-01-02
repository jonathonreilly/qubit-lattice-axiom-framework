#!/bin/zsh
# usage: runlean.sh <dir> <file.lean> <logtag>
# Preflight: >= 40 percent free memory and no other lean process; then one Lean 4.36.0 job.
set -u
dir=$1; src=$2; tag=$3
cd "$dir" || exit 2
export ELAN_TOOLCHAIN=leanprover/lean4:v4.36.0
pre="preflight-$tag.log"
: > "$pre"
while true; do
  date -u >> "$pre"
  freepct=$(memory_pressure | awk '/System-wide memory free percentage/ {gsub("%","",$NF); print $NF}')
  echo "Free percent $freepct" >> "$pre"
  if pgrep -x zsh > /dev/null; then echo "Positive process control ok (pgrep lists zsh)" >> "$pre"; else echo "pgrep control FAILED" >> "$pre"; exit 3; fi
  if pgrep -x lean > /dev/null; then lrun=1; else lrun=0; fi
  echo "lean processes running: $lrun" >> "$pre"
  if [[ -n "$freepct" && $freepct -ge 40 && $lrun -eq 0 ]]; then echo "Starting $src" >> "$pre"; break; fi
  echo Waiting >> "$pre"
  sleep 20
done
rc=0
~/.elan/bin/lean -j1 -M 4000 "$src" > "lean-$tag.log" 2>&1 || rc=$?
echo "exit code $rc" >> "$pre"
cat "$pre" "lean-$tag.log"
exit $rc

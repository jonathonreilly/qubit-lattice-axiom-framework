#!/bin/zsh
set -eu
set -o pipefail
job=$1
src=$2
[[ "$job" == R<-> && ! -e "$job.log" && ! -e "$job.source" && -f "$src" ]] || exit 2
cp "$src" "$job.source"
shasum -a 256 "$job.source" >> preflight.log
while true; do
  pct=$(memory_pressure | awk '/System-wide memory free percentage:/ {sub(/%/,"",$NF); print $NF}')
  [[ "$pct" == <-> ]] || exit 3
  inventory=$(/usr/sbin/lsof -nP -F pc 2>> "$job-inventory.log" | awk -v anchor=$$ '
    /^p[0-9]+$/ {n++; pid=substr($0,2)}
    /^c/ {names++; if(pid==anchor)control++}
    /^clsof$/ {self++}
    /^clean$/ {lean++}
    /^clake$/ {lake++}
    END{if(n!=names || n<2 || !control || !self)exit 1;print n,lean+0,lake+0}')
  [[ ! -s "$job-inventory.log" ]] || exit 4
  read -r count nlean nlake <<< "$inventory"
  print "$(date -u '+%FT%TZ') $job free=$pct% lsof=$count lean=$nlean lake=$nlake" | tee -a preflight.log
  if (( pct>=40 && nlean==0 && nlake==0 )); then break; fi
  sleep 30
done
rc=0
ELAN_TOOLCHAIN=leanprover/lean4:v4.36.0 ~/.elan/bin/lean -j1 -M 4000 "$src" > "$job.log" 2>&1 || rc=$?
print "$rc" > "$job.exit"
cat "$job.log"
exit $rc

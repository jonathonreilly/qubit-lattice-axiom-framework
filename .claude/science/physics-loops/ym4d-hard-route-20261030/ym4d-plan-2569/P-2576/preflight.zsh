#!/bin/zsh
# Adapted from the staged E-2574/preflight.zsh. Run inside this scratch folder.
set -eu
set -o pipefail
job=${1:?pass a fresh job label}
case "$job" in
  (*[^a-zA-Z0-9_-]*|'') print -u2 'invalid job label'; exit 1 ;;
esac
if [[ -e "$job.log" || -e "$job.source" ]]; then print -u2 "choose a new job label"; exit 1; fi
cp P.lean "$job.source"
shasum -a 256 "$job.source" >> preflight.log
while true; do
  pct=$(memory_pressure | awk '/System-wide memory free percentage:/ {sub(/%/,"",$NF); print $NF}')
  if [[ "$pct" != <-> ]]; then print -u2 "memory reading unavailable"; exit 1; fi
  counts=$(lsof -nP -F pc 2>>"$job-inventory.log" | awk '
     /^p[0-9]+$/{nodes++}
     /^c/{names++}
     /^czsh$/{shells++}
     /^clsof$/{self++}
     /^clean$/{lean++}
     END{if (nodes!=names || !self || shells<1 || nodes<2) exit 1
         print nodes,lean+0}')
  if [[ -s "$job-inventory.log" ]]; then print -u2 "inventory diagnostics"; exit 1; fi
  read -r count nlean <<< "$counts"
  print "$(date -u '+%FT%TZ') $job free=$pct% lsof=$count lean=$nlean" | tee -a preflight.log
  if (( pct >= 40 && nlean == 0 )); then break; fi
  sleep 30
done
rc=0
ELAN_TOOLCHAIN=leanprover/lean4:v4.36.0 ~/.elan/bin/lean -j1 -M 4000 P.lean >"$job.log" 2>&1 || rc=$?
print "$rc" > "$job.exit"
print "exit=$rc"
wc -l "$job.log"
exit $rc

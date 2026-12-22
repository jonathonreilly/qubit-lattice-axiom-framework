#!/bin/zsh
# Run from this scratch folder. No identifying network or process names in logs.
setopt nounset
if [[ $# -ne 1 || "$1" != <-> ]]; then exit 64; fi
n="$1"
if [[ -e "lean-$n.log" || -e "preflight-$n.log" ]]; then exit 65; fi
exec > "preflight-$n.log" 2>&1
while true; do
  if ! /usr/bin/memory_pressure > "memory-$n.log"; then exit 66; fi
  freepct=$(/usr/bin/awk '/System-wide memory free percentage:/ {gsub(/%/,"",$NF); print $NF}' "memory-$n.log")
  if [[ "$freepct" != <-> ]]; then exit 67; fi
  print -r -- "Free $freepct%"
  if (( freepct < 40 )); then sleep 30; continue; fi
  /usr/sbin/lsof -nP -a -c '/^zsh$/' -Fp > "control-$n.log"
  if [[ $? != 0 ]] || ! /usr/bin/grep -qx "p$$" "control-$n.log"; then exit 68; fi
  /usr/sbin/lsof -nP -a -c '/^lean$/' -Fp > "process-$n.log" 2> "scan-$n.log"
  rc=$?
  if [[ -s "scan-$n.log" ]]; then exit 69; fi
  if (( rc == 0 )); then print -r -- "Lean busy"; sleep 30; continue; fi
  if (( rc != 1 )) || [[ -s "process-$n.log" ]]; then exit 70; fi
  print -r -- "Live shell seen. No Lean process."
  break
done
ELAN_TOOLCHAIN=leanprover/lean4:v4.36.0 ~/.elan/bin/lean -j1 -M 4000 Cut.lean > "lean-$n.log" 2>&1
rc=$?
print -r -- "Lean exit $rc"
exit $rc

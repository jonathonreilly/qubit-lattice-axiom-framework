#!/bin/zsh
set -eu
no=$1
src=$2
export ELAN_TOOLCHAIN=leanprover/lean4:v4.36.0
while true; do
  {
    date -u
    typeset freepct="$(memory_pressure | awk '/System-wide memory free percentage/ {gsub("%","",$NF); print $NF}')"
    [[ -n "$freepct" ]]
    echo "Free percent $freepct"
    lsof -nP -c '/^zsh$/' -Fpc | grep -x "p$$"
    echo "Positive process control ok"
    typeset lcheck=0
    lsof -nP -c '/^lean$/' -Fpc || lcheck=$?
    echo "lsof lean status $lcheck"
    if [[ $freepct -ge 40 && $lcheck -eq 1 ]]; then
      echo "Starting $src"
      break
    fi
    echo Waiting
  } >> "preflight-$no.log" 2>&1
  sleep 15
done
typeset rc=0
~/.elan/bin/lean -j1 -M 4000 "$src" > "lean-$no.log" 2>&1 || rc=$?
cat "preflight-$no.log" "lean-$no.log"
exit $rc

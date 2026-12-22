#!/bin/zsh
# usage: run-lean.sh File.lean   One Lean job at a time, only with >= 40 percent free memory.
cd "${0:A:h}" || exit 2
f=$1; log=../logs/lean-${f:r}.log; pre=../logs/lean-preflight.log
while pgrep -x lean >/dev/null; do sleep 3; done
free=$(memory_pressure | awk '/free percentage/ {gsub("%","",$NF); print $NF}')
print -r -- "$(date -u '+%FT%TZ') $f free=${free}% other-lean=$(pgrep -x lean | wc -l | tr -d ' ')" >> $pre
[[ $free -ge 40 ]] || { print "not enough free memory"; exit 3; }
ELAN_TOOLCHAIN=leanprover/lean4:v4.36.0 ~/.elan/bin/lean -j1 -M 4000 $f > $log 2>&1; rc=$?
print "exit $rc" >> $pre; cat $log; print "exit $rc"; exit $rc

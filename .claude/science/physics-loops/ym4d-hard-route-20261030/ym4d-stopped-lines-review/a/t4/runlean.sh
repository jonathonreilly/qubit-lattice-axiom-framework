#!/bin/zsh
# re-run the Lean files of row 2456's 17/20 proof, one at a time, with my own Monte Carlo paused
cd "$(dirname "$0")/lean" || exit 1
export ELAN_TOOLCHAIN=leanprover/lean4:v4.36.0
OUT=../lean-rerun.log; : > $OUT
mypid=""
for p in $(pgrep -x mc); do
  d=$(lsof -a -p $p -d cwd -Fn 2>/dev/null | grep '^n' | cut -c2-)
  case "$d" in *review-a/work/t2*) mypid=$p; kill -STOP $p;; esac
done
echo "paused mc pid: $mypid" >> $OUT
for f in *.lean; do
  s=$(date +%s)
  r=$(nice -n 5 ~/.elan/bin/lean -j1 -M 4000 $f 2>&1); c=$?
  e=$(date +%s)
  echo "=== $f exit=$c seconds=$((e-s))" >> $OUT
  echo "$r" | cut -c1-300 >> $OUT
done
[ -n "$mypid" ] && kill -CONT $mypid
echo "ALLDONE" >> $OUT

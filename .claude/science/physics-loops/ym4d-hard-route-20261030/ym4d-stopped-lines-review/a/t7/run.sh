#!/bin/zsh
# re-run the Lean files of row 2456's mixed-coupling result (MT 24196-25166), one at a time
cd "$(dirname "$0")/lean" || exit 1
export ELAN_TOOLCHAIN=leanprover/lean4:v4.36.0
OUT=../rerun.log; : > $OUT
for f in *.lean; do
  s=$(date +%s)
  r=$(nice -n 5 ~/.elan/bin/lean -j1 -M 4000 $f 2>&1); c=$?
  e=$(date +%s)
  echo "=== $f exit=$c seconds=$((e-s))" >> $OUT
  echo "$r" | cut -c1-300 >> $OUT
done
echo "ALLDONE" >> $OUT

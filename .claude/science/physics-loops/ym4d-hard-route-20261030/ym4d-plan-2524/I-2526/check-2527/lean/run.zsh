#!/bin/zsh
# run.zsh <k> : one Lean 4.36.0 kernel run of Check2527.lean, log in run<k>.log
# Gate: at least 40 percent free memory and no other lean or lake process.
k=$1
cd "$HOME/ym4d-runs/check-2527" || exit 9
free=$(memory_pressure | tail -1 | sed 's/[^0-9]//g')
nlean=$(pgrep -x lean | wc -l | tr -d ' ')
nlake=$(pgrep -x lake | wc -l | tr -d ' ')
{
  echo "run $k  $(date -u +%Y-%m-%dT%H:%M:%SZ)"
  echo "free memory percent: $free ; lean processes: $nlean ; lake processes: $nlake"
  echo "source sha256: $(shasum -a 256 Check2527.lean | cut -c1-64)"
} > pre$k.log
if [ "$free" -lt 40 ] || [ "$nlean" -ne 0 ] || [ "$nlake" -ne 0 ]; then
  echo "gate closed, no Lean run" >> pre$k.log; cat pre$k.log; exit 8
fi
cp Check2527.lean source$k.lean
ELAN_TOOLCHAIN=leanprover/lean4:v4.36.0 ~/.elan/bin/lean --version > run$k.log 2>&1
ELAN_TOOLCHAIN=leanprover/lean4:v4.36.0 ~/.elan/bin/lean -j1 -M 4000 Check2527.lean >> run$k.log 2>&1
rc=$?
echo "exit=$rc" >> run$k.log
cat pre$k.log; cat run$k.log

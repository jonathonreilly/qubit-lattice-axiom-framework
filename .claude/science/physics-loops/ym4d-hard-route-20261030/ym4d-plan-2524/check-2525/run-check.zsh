#!/bin/zsh
# Usage: zsh run-check.zsh N   (N = run number). Writes runN.pre and runN.log; never overwrites.
set -u
n=$1
cd ~/ym4d-runs/check-2525 || exit 2
[[ -e run$n.pre || -e run$n.log ]] && { echo "run$n exists"; exit 2; }
export ELAN_TOOLCHAIN=leanprover/lean4:v4.36.0
{
  echo "lean procs: $(pgrep -x lean | wc -l | tr -d ' ')  lake procs: $(pgrep -x lake | wc -l | tr -d ' ')"
  memory_pressure | grep "free percentage"
  ~/.elan/bin/lean --version
  shasum -a 256 Check2525.lean
} > run$n.pre 2>&1
free=$(memory_pressure | awk '/free percentage/{gsub("%","",$NF); print $NF}')
lp=$(pgrep -x lean | wc -l | tr -d ' ')
if [[ $free -lt 40 || $lp -ne 0 ]]; then echo "preflight failed: free=$free lean=$lp" | tee -a run$n.pre; exit 3; fi
cp Check2525.lean run$n.source
nice ~/.elan/bin/lean -j1 -M 4000 Check2525.lean > run$n.log 2>&1
echo "exit=$?" >> run$n.log
cat run$n.pre run$n.log

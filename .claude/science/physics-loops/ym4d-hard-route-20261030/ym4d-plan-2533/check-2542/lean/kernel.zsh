#!/bin/zsh
# usage: zsh kernel.zsh <job> <file>; refuses to run if any lean process exists or free memory < 40%
set -u
cd "${0:A:h}"
job=$1; f=$2
[[ -e "job$job.log" ]] && { echo "job$job exists"; exit 2; }
if pgrep -x lean >/dev/null; then echo "lean running: refuse" | tee "job$job.pre"; exit 3; fi
echo "no other lean process (pgrep -x lean empty)" > "job$job.pre"
memory_pressure | awk '/System-wide memory free percentage:/{print; ok=($NF+0>=40)} END{if(!ok)exit 1}' >> "job$job.pre" || { echo "memory below 40%: refuse"; exit 4; }
ELAN_TOOLCHAIN=leanprover/lean4:v4.36.0 ~/.elan/bin/lean --version >> "job$job.pre"
grep -nE "sorry|native_decide|^axiom " "$f" && { echo "forbidden token"; exit 5; }
cp "$f" "job$job.source"
ELAN_TOOLCHAIN=leanprover/lean4:v4.36.0 ~/.elan/bin/lean -j1 -M 4000 "$f" > "job$job.log" 2>&1
ret=$?
echo "exit $ret" >> "job$job.log"
shasum -a 256 "job$job.source" >> "job$job.pre"
grep -E "axioms|error|exit" "job$job.log"

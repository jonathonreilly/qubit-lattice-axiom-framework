#!/bin/zsh
set -eu
set -o pipefail
run=${1:?number}
memory_pressure > "memory${run}.log"
free_percent=$(awk '/System-wide memory free percentage/{gsub(/%/,"",$NF); print $NF}' "memory${run}.log")
printf "Free percent %s\n" "$free_percent" > "pre${run}.log"
cat "pre${run}.log"
if [[ -z "$free_percent" ]] || (( free_percent < 40 )); then exit 2; fi
cp Soft.lean "source${run}.txt"
ELAN_TOOLCHAIN=leanprover/lean4:v4.36.0 ~/.elan/bin/lean -j1 -M 4000 Soft.lean >"kernel${run}.log" 2>&1 || { cat "kernel${run}.log"; exit 1; }
cat "kernel${run}.log"

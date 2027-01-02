#!/bin/zsh
set -eu
export ELAN_TOOLCHAIN=leanprover/lean4:v4.36.0
stem=$1
file=$2
memory_pressure | awk '/free percentage/{print $NF}' > "$stem.pre"
free=$(tr -d '%' < "$stem.pre")
[[ -n "$free" && "$free" -ge 40 ]] || { echo "Low or unknown free memory"; exit 2; }
~/.elan/bin/lean -j1 -M 4000 --version > "$stem.log"
~/.elan/bin/lean -j1 -M 4000 "$file" >> "$stem.log" 2>&1

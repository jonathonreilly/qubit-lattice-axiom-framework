#!/bin/zsh
set -eu
cd "${0:A:h}"
name="${1:?run label required}"
memory_pressure > "$name.pre"
freepct=$(awk '/System-wide memory free percentage:/ {gsub("%","",$NF);print $NF}' "$name.pre")
print -r -- "memory free $freepct%"
[[ -n "$freepct" && "$freepct" -ge 40 ]] || exit 80
export ELAN_TOOLCHAIN=leanprover/lean4:v4.36.0
~/.elan/bin/lean -j1 -M 4000 --version > "$name.version"
cat "$name.version"
statuscode=0
~/.elan/bin/lean -j1 -M 4000 Independent.lean > "$name.log" 2>&1 || statuscode=$?
print -r -- "exit=$statuscode"
head -60 "$name.log"
exit "$statuscode"

#!/bin/zsh
# Staged root, after the answer is closed. Verify output packaging only.
set -eu
set -o pipefail
W=ym4d-P-2576
A=plan-2569-P.md
cmp "$W/P.lean" "$W/P01.source"
[[ $(cat "$W/P01.exit") = 0 ]]
[[ $(grep -c '^RESULT:' "$A") = 1 && $(tail -1 "$A") = RESULT:* ]]
[[ ! -s "$W/P01-inventory.log" ]]
awk '/^theorem / {if (pending) exit 1; pending=$2; statements++}
     /^#print axioms / {if (!pending || pending!=$3) exit 1; pending=""}
     END {if (pending || !statements) exit 1; print statements,"matched queries"}' "$W/P.lean"
if grep -En '(sorry|native_decide|admit|^axiom )' "$W/P.lean"; then exit 1; fi
[[ $(grep -c '^theorem ' "$W/P.lean") = $(wc -l < "$W/P01.log" | tr -d ' ') ]]
awk '/^~~~text$/ {logpart=1;next} /^~~~$/ {logpart=0;next} logpart {print}' "$A" | cmp - "$W/P01.log"
echo "Axiom output matches"
shasum -a 256 -c "$W/sources.sha256" | awk '/: OK$/ {count++} END {print count,"staged inputs match"}'
awk '/^\\\[$/ {d++} /^\\\]$/ {d--} /^~~~/ {f=1-f}
     END{if(d || f) exit 1; print NR,"answer lines, displays and fences balanced"}' "$A"
shasum -a 256 "$A" "$W/P.lean" "$W/P01.log"

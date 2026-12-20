#!/bin/zsh
set -eu
set -o pipefail
doc=../astra-S.md
[[ $(grep -c '^RESULT:' "$doc") -eq 1 ]]
tail -1 "$doc" | grep -q '^RESULT: '
head -1 "$doc" | grep -q 'Expert prompt'
[[ $(grep -c '^## [0-9]' "$doc") -eq 16 ]]
grep -q '^Completed$' verification.log
printf '%s\n' 'Opening, section count, terminal result, inventory pass OK'
awk '$2 ~ /^lean\// && length($1)==64 {print $1"  ../_releases/OpenAI-YM-20261104/"$2}
     $2 ~ /^lane\/library\// && length($1)==64 {sub(/^lane\//,"",$2);print $1"  ../.claude/science/physics-loops/ym4d-hard-route-20261030/"$2}' verification.log |
     shasum -a 256 --check --status
printf '%s\n' 'Source digests unchanged from verification.log'
[[ $(wc -l < ../.claude/science/physics-loops/ym4d-hard-route-20261030/library/plan-S-astra63-check.md) -ge 563 ]]
printf '%s\n' 'Extended check citation through 563 in bounds'
for pair in Probe:probe3 Calibration:cal1 Cut:cut1; do
  src=${pair%:*}
  log=${pair#*:}
  diff -u <(awk '/^theorem /{print $2}' "$src.lean") <(awk '/^#print axioms/{print $3}' "$src.lean")
  awk -v name="$src" '$1==name {print $2"  "name".lean"}' verification.log | shasum -a 256 --check
  awk 'NR==FNR{a[++n]=$0;next} {if($0==a[i+1]){i++}else{i=($0==a[1])};if(i==n)found=1} END{exit !found}' "$log.log" "$doc"
  printf '%s\n' "$log transcript exact"
done
awk '{a+=gsub(/\\\(/,""); b+=gsub(/\\\)/,""); c+=gsub(/\\\[/,""); d+=gsub(/\\\]/,"")} END{print "Math delimiters",a,b,c,d;exit (a!=b || c!=d)}' "$doc"
wc -lcw "$doc"
shasum -a 256 "$doc"
printf '%s\n' 'OK'

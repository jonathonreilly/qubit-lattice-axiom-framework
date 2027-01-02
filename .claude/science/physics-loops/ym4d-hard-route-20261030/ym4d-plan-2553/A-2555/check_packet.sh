#!/bin/bash
set -eu
# Run from the output root. Structure and receipts only.
export LC_ALL=C
report=plan-2553-A.md
dir=ym4d-A-2555
lib=.claude/science/physics-loops/ym4d-hard-route-20261030/library
plan=$lib/next-plan-2553-astra63.md
verdict=$lib/next-plan-2553-astra63-check.md
test -s "$report"
test "$(shasum -a 256 "$plan" | cut -d ' ' -f 1)" = 8fd7a24a016d4dc13b9e97acf774d0d80a3301b200d0269757dfef72aca5432d
test "$(shasum -a 256 "$verdict" | cut -d ' ' -f 1)" = 0add0867e0b49eb4b024200024768c58c97be153655b8560a6483e1a16c1270f
test "$(shasum -a 256 BRIEF.txt | cut -d ' ' -f 1)" = 4f1088c1ca13f6eef0788d18e0f0ecb099e4fd7d517b81aa1365289ca65a04e2
echo "Staged plan, verdict and brief hashes match"
head -1 "$report" | grep -q 'Expert prompt'
tail -1 "$report" | grep -q '^RESULT:'
test "$(grep -c '^RESULT:' "$report")" = 1
if grep -n '[[:blank:]]$' "$report"; then exit 1; fi
awk '/^\\\[$/{open++} /^\\\]$/{closeCount++} /^```$/{fences++}
 END {print "Math displays",open,closeCount; if (open<1 || open!=closeCount || fences!=10)exit 1}' "$report"
i=25
while test "$i" -le 48; do
  test "$(grep -Fc "\tag{$i}" "$report")" = 1
  i=$((i+1))
done
echo "Tags 25 to 48 present once and RESULT last"
for source in Offsets Tree; do
  case "$source" in Offsets) log=05;; Tree) log=07;; esac
  f=$dir/$source.lean
  receipt=$dir/lean-$log.log
  if grep -E 'sorry|native_decide|admit|^axiom ' "$f"; then exit 1; fi
  if grep -E 'sorryAx|error|warning' "$receipt"; then exit 1; fi
  test "$(grep -c '^theorem ' "$f")" = "$(grep -c '^#print axioms' "$f")"
  test "$(grep -c '^theorem ' "$f")" = "$(grep -c "^'" "$receipt")"
  awk '/^theorem /{print $2}' "$f" | while read -r thm; do
    grep -Fqx "#print axioms $thm" "$f"
    grep -Fq ".$thm'" "$receipt"
  done
  printf '%s final theorem and axiom lines %s\n' "$source" "$(grep -c '^theorem ' "$f")"
done
for log in 05 07 03 04 06; do
  grep -E 'depends on axioms|does not depend on any axioms' "$dir/lean-$log.log"
done | diff - <(grep -E "^'(Offsets|BoxTree)\." "$report")
echo "Final and superseded axiom lines in report match the logs"
shasum -a 256 "$report" "$plan" "$verdict" BRIEF.txt "$dir"/*.lean "$dir"/lean-*.log "$dir"/preflight.tsv "$dir"/check_packet.sh > "$dir"/manifest.sha256
echo 'Manifest written'

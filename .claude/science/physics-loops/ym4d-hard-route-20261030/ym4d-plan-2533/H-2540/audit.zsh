set -euo pipefail
cd "${0:A:h}"
report=../plan-2533-H.md
base=../.claude/science/physics-loops/ym4d-hard-route-20261030/library
cmp Angle.lean job2.source
head -19 job2.log | cmp - job1.log
awk '/^\x60\x60\x60text$/ {readlog=1;next} /^\x60\x60\x60$/ {readlog=0} readlog {print}' "$report" | cmp - job2.log
for pass in 1 2; do
  grep -Eq 'System-wide memory free percentage: 67%' "job$pass.pre"
  grep -Fq 'version 4.36.0,' "job$pass.pre"
  grep -Fq 'Lean 0 Lake 0' "job$pass.pre"
  test "$(grep -c '^theorem ' "job$pass.source")" = "$(wc -l < "job$pass.log" | tr -d ' ')"
  test "$(grep -c '^#print axioms ' "job$pass.source")" = "$(grep -c '^theorem ' "job$pass.source")"
  awk '/^theorem /{print $2}' "job$pass.source" | cmp - <(awk '/^#print axioms /{print $3}' "job$pass.source")
  if grep -E 'sorry|native_decide|ofReduceBool|^axiom |error:|warning:' "job$pass.source" "job$pass.log"; then exit 1; fi
  printf 'job %s source, log and preflight OK\n' "$pass"
done
test "$(grep -c '^RESULT:' "$report")" = 1
tail -1 "$report" | grep -q '^RESULT:'
head -1 "$report" | grep -q '^> \*\*Expert prompt'
test "$(grep -c '^\\\[$' "$report")" = "$(grep -c '^\\\]$' "$report")"
grep -Eo '\]\(ym4d-H-2540/[^)]*\)' "$report" | sed -E 's/^\]\(ym4d-H-2540\///; s/\)$//' | while read -r file; do
  [[ -z "$file" || -e "$file" ]] || exit 1
done
wc -l -w "$report"
shasum -a 256 "$report" Angle.lean guide.py job2.log "$base"/next-plan-2533-astra63{,-check}.md
printf 'Package checks passed. No analytic proof checked by this script.\n'

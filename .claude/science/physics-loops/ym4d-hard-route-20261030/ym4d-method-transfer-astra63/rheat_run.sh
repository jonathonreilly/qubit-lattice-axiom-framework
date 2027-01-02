#!/bin/zsh
# Serial replay of only our arithmetic. Each file preflighted separately.
set -eu
set -o pipefail
cd "$(dirname "$0")"
for stem in "$@"; do
  [[ $stem == Qheat[0-9][0-9] ]] || exit 6
  test -f "$stem.lean"
  if test -e "$stem.log" && grep -q '^Lean (' "$stem.log"; then
    print "Present, check receipt first"
    exit 9
  fi
  print "Starting $stem"
  /bin/zsh mini.sh "$stem"
  test "$(shasum -a 256 "$stem.lean" | awk '{ print $1 }')" = "$(awk 'NR==2 {print $1}' "$stem.log")"
  test "$(grep -c '^theorem ' "$stem.lean")" = "$(grep -c "^'R2456.Res.sector" "$stem.log")"
  if grep -q 'sorryAx\|error:' "$stem.log"; then exit 10; fi
  print "Finished $stem"
done

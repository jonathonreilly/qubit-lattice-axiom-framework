#!/bin/zsh
# Serial submission for local arithmetic proofs in the authorized scratch folder.
set -eu
set -o pipefail
cd "$(dirname "$0")"
for stem in "$@"; do
  case "$stem" in
    ''|*[!A-Za-z0-9_]*) exit 6 ;;
  esac
  test -f "$stem.lean"
  if test -e "$stem.log" && grep -q '^Lean (' "$stem.log"; then
    print "Existing receipt, stopping"
    exit 7
  fi
  print "Starting $stem"
  /bin/zsh mini.sh "$stem"
  test "$(shasum -a 256 "$stem.lean" | awk '{ print $1 }')" = "$(awk 'NR==2 {print $1}' "$stem.log")"
  test "$(grep -c '^theorem ' "$stem.lean")" = "$(grep -c "^'R2456\\." "$stem.log")"
  if grep -q 'sorryAx\|error:' "$stem.log"; then exit 10; fi
  print "Finished $stem"
done

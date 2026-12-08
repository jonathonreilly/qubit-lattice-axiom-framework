#!/bin/bash
# Run after the serial replay has built GapChain.SeedCheck.
set -eu -o pipefail
here=$(cd "$(dirname "$0")" && pwd)
work="/Volumes/SANDISK SSD/lean-replay/r2348"
release=/Users/jonBridger/ym4d-papers/sa-ym4-lean-full
log="$work/logs"
test -f "$work/out/GapChain/SeedCheck.olean"
cp "$here/StatementChecks.lean" "$work/src/StatementChecks.lean"
cd "$release"
for job in Toolchain StatementChecks; do
  while true; do
    free=$(memory_pressure -Q | awk '/free percentage/{gsub("%","",$NF); print $NF}')
    test -n "$free" || exit 2
    if test "$free" -ge 40; then break; fi
    sleep 30
  done
  printf '%s %s start free=%s%%\n' "$(date -u +%FT%TZ)" "$job" "$free" >> "$log/replay.log"
  rc=0
  if test "$job" = Toolchain; then
    nice -n 15 "$HOME/.elan/bin/lake" env lean --version > "$log/$job.log" 2>&1 || rc=$?
  else
    nice -n 15 "$HOME/.elan/bin/lake" env sh -ec '
      export LEAN_PATH="$1/out:$LEAN_PATH"
      exec lean -j1 -R "$1/src" -o "$1/out/StatementChecks.olean" "$1/src/StatementChecks.lean"
    ' sh "$work" > "$log/$job.log" 2>&1 || rc=$?
  fi
  printf '%s %s exit=%s\n' "$(date -u +%FT%TZ)" "$job" "$rc" >> "$log/replay.log"
  test "$rc" -eq 0 || exit "$rc"
done

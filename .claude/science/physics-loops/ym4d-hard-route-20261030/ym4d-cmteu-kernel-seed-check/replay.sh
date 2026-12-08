#!/bin/bash
set -eu -o pipefail
lane=$(cd "$(dirname "$0")/.." && pwd)
release=/Users/jonBridger/ym4d-papers/sa-ym4-lean-full
work="/Volumes/SANDISK SSD/lean-replay/r2348"
stage="$work/src/GapChain"
log="$work/logs"
# Require a fresh destination. The compiled SA release supplies only external imports.
mkdir "$work"
mkdir -p "$stage" "$log" "$work/out/GapChain"
cd "$release"
for module in SequenceLemma LemmaM1 TheoremS Wilson Transfer Periodic Trace Assembly Stage0 Stage2 Stage3 Stage3b Stage4 Final Purity PurIo Offset CubicDefect CubicSeed SeedStatement SeedContraction SeedConsumer SeedCheck; do
  case "$module" in
    Cubic*) base="$lane/ym4d-term/GapChain" ;;
    Seed*) base="$lane/ym4d-cmteu-kernel-seed/GapChain" ;;
    *) base="$lane/lean/gapchain/GapChain" ;;
  esac
  cp "$base/$module.lean" "$stage/"
  cmp "$base/$module.lean" "$stage/$module.lean"
  shasum -a 256 "$stage/$module.lean" >> "$log/sources.sha256"
  while true; do
    free=$(memory_pressure -Q | awk '/free percentage/{gsub("%","",$NF); print $NF}')
    test -n "$free" || exit 2
    if test "$free" -ge 40; then break; fi
    sleep 30
  done
  printf '%s %s start free=%s%%\n' "$(date -u +%FT%TZ)" "$module" "$free" >> "$log/replay.log"
  rc=0
  nice -n 15 "$HOME/.elan/bin/lake" env sh -ec '
    export LEAN_PATH="$1/out:$LEAN_PATH"
    exec lean -j1 -R "$1/src" -o "$1/out/GapChain/$2.olean" -i "$1/out/GapChain/$2.ilean" "$1/src/GapChain/$2.lean"
  ' sh "$work" "$module" > "$log/$module.log" 2>&1 || rc=$?
  printf '%s %s exit=%s\n' "$(date -u +%FT%TZ)" "$module" "$rc" >> "$log/replay.log"
  test "$rc" -eq 0 || exit "$rc"
done

#!/bin/bash
# Run once in a fresh r2352. The SA release supplies only prebuilt external imports.
set -euo pipefail
lane=$(cd "$(dirname "$0")/.." && pwd)
release=/Users/jonBridger/ym4d-papers/sa-ym4-lean-full
work="/Volumes/SANDISK SSD/lean-replay/r2352"
mkdir "$work"
mkdir -p "$work/src/GapChain" "$work/out/GapChain" "$work/logs"
cd "$release"
export LEAN_NUM_THREADS=1
modules=(SequenceLemma LemmaM1 TheoremS Wilson Transfer Periodic Trace Assembly Stage0 Stage2 Stage3 Stage3b Stage4 Final Purity PurIo Offset CubicDefect CubicSeed SeedStatement SeedContraction SeedConsumer CampaignAbstract CampaignNodes CampaignArch CampaignCheck)
for mod in "${modules[@]}"; do
  case "$mod" in
    Cubic*) base="$lane/ym4d-term" ;;
    Seed*) base="$lane/ym4d-cmteu-kernel-seed" ;;
    Campaign*) base="$lane/ym4d-cmteu-campaign" ;;
    *) base="$lane/lean/gapchain" ;;
  esac
  src="$work/src/GapChain/$mod.lean"
  cp "$base/GapChain/$mod.lean" "$src"
  cmp "$base/GapChain/$mod.lean" "$src"
  shasum -a 256 "$src" >> "$work/logs/sources.sha256"
  while :; do
    free=$(memory_pressure -Q | awk '/free percentage/{gsub("%","",$NF); print $NF}')
    [[ "$free" =~ ^[0-9]+$ ]] || exit 2
    [[ "$free" -lt 40 ]] || break
    sleep 30
  done
  printf '%s %s start free=%s%%\n' "$(date -u +%FT%TZ)" "$mod" "$free" >> "$work/logs/replay.log"
  rc=0
  nice -n 15 "$HOME/.elan/bin/lake" env sh -ec '
    export LEAN_PATH="$1/out:$LEAN_PATH"
    exec lean -j1 -R "$1/src" -o "$1/out/GapChain/$2.olean" -i "$1/out/GapChain/$2.ilean" "$1/src/GapChain/$2.lean"
  ' sh "$work" "$mod" > "$work/logs/$mod.log" 2>&1 || rc=$?
  printf '%s %s exit=%d\n' "$(date -u +%FT%TZ)" "$mod" "$rc" >> "$work/logs/replay.log"
  [[ "$rc" -eq 0 ]] || exit "$rc"
done

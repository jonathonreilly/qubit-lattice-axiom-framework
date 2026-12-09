#!/bin/sh
# Row-local adaptation of the lane's ym4d-cmteu-kernel-seed/build.sh.
set -eu
packet_scripts=$(CDPATH= cd "$(dirname "$0")" && pwd)
replay="/Volumes/SANDISK SSD/lean-replay/r2355"
release="/Users/jonBridger/ym4d-papers/sa-ym4-lean-full"
free_percent=$(memory_pressure -Q | awk '/free percentage/ {gsub("%","",$NF); print $NF}')
case "$free_percent" in ''|*[!0-9]*) exit 2;; esac
if [ "$free_percent" -lt 40 ]; then
  echo "Below the 40 percent memory threshold."
  exit 2
fi
mkdir -p "$replay/src" "$replay/out"
cp "$packet_scripts/WilsonWindow.lean" "$replay/src/WilsonWindow.lean"
cd "$release"
nice -n 15 "$HOME/.elan/bin/lake" env lean -j1 -R "$replay/src" \
  -o "$replay/out/WilsonWindow.olean" -i "$replay/out/WilsonWindow.ilean" \
  "$replay/src/WilsonWindow.lean" > "$replay/WilsonWindow.log" 2>&1
cat "$replay/WilsonWindow.log"

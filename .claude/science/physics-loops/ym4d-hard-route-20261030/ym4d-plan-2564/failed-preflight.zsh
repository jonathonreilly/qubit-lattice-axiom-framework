#!/bin/zsh
set -eu
cd "${0:A:h}"
stem=$1
case "$stem" in
  [a-zA-Z0-9_-]*) ;;
  *) exit 2 ;;
esac
if [[ -e "$stem.log" ]]; then echo 'Use a new log name' >&2; exit 2; fi
while true; do
  free=$(memory_pressure | awk '/System-wide memory free percentage/ {gsub(/%/,"",$NF); print $NF}')
  [[ "$free" = <-> ]] || { echo 'No free memory reading' >&2; exit 2; }
  if pgrep -x lean >/dev/null; then
    other=yes
  else
    code=$?
    [[ $code = 1 ]] || exit $code
    other=no
  fi
  print "free percent=$free existing lean=$other" | tee -a "$stem.preflight"
  if [[ "$other" = no && "$free" -ge 40 ]]; then break; fi
  sleep 20
done
ELAN_TOOLCHAIN=leanprover/lean4:v4.36.0 ~/.elan/bin/lean -j1 -M 4000 Window.lean >"$stem.log" 2>&1


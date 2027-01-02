#!/bin/sh
set -eu
cd "$(dirname "$0")"
export ELAN_TOOLCHAIN=leanprover/lean4:v4.36.0
memory_pressure | awk '/System-wide memory free percentage/ {gsub(/%/,"",$NF); print "Memory free " $NF "%"; ok=($NF+0>=40)} END {exit !ok}'
exec "$HOME/.elan/bin/lean" -j1 -M 4000 Signs.lean

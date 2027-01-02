#!/bin/zsh
# Usage: zsh run-check.zsh <tag>   (runs Check2529.lean on the Mac mini folder ~/ym4d-runs/check-2529)
tag=$1
cd ~/ym4d-runs/check-2529 || exit 2
{ date -u +%Y-%m-%dT%H:%M:%SZ; memory_pressure | tail -1; pgrep -fl "lean|lake" | grep -v pgrep || echo "no other lean/lake process"; } > $tag.pre
cp Check2529.lean $tag.source
shasum -a 256 Check2529.lean >> $tag.pre
/usr/bin/time -l env ELAN_TOOLCHAIN=leanprover/lean4:v4.36.0 nice -n 10 ~/.elan/bin/lean -j1 -M 4000 Check2529.lean > $tag.log 2> $tag.time
echo "exit $?" >> $tag.log

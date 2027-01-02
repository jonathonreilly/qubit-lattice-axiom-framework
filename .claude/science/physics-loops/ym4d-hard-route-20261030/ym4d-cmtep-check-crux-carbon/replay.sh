#!/bin/sh
# Run in the dedicated r2334 directory on the Mini, with the three Lean files.
set -eu

cd "$(dirname "$0")"
if [ "$(pwd -P)" != "/Volumes/SANDISK SSD/lean-replay/r2334" ]; then
    echo "The r2334 replay directory is required." >&2
    exit 2
fi

check_memory() {
    free_pct=$(memory_pressure | awk '/System-wide memory free percentage:/ {gsub("%", "", $NF); print $NF}')
    case "$free_pct" in ''|*[!0-9]*) echo "Could not read free memory." >&2; exit 2 ;; esac
    echo "Free memory ${free_pct}%"
    [ "$free_pct" -ge 40 ] || { echo "Memory below 40%." >&2; exit 2; }
}

lean="$HOME/.elan/bin/lean"
check_memory
version=$("$lean" --version)
echo "$version"
case "$version" in *"version 4.36.0,"*) ;; *) exit 2 ;; esac

check_memory
"$lean" -j1 -M 4000 R2330.lean > R2330.out 2>&1
cat R2330.out
check_memory
if "$lean" -j1 -M 4000 R2330neg.lean > R2330neg.out 2>&1; then
    echo "False controls unexpectedly compiled." >&2
    exit 1
else
    status=$?
fi
cat R2330neg.out
[ "$status" -eq 1 ]
[ "$(awk '/error:/ {n++} END {print n+0}' R2330neg.out)" -eq 3 ]
[ "$(awk '/^is false$/ {n++} END {print n+0}' R2330neg.out)" -eq 3 ]
for loc in '16:2:' '20:2:' '24:2:'; do
    grep -F "R2330neg.lean:$loc error: Tactic" R2330neg.out >/dev/null
done
for expr in '(4 + 1) % sideLenOdd % 2 ≠ 4 % 2' '16384 < 25 ^ 3' '(15 * 25 + 650) * 100 ≤ 102400'; do
    grep -F "$expr" R2330neg.out >/dev/null
done
check_memory
"$lean" -j1 -M 4000 R2334.lean > R2334.out 2>&1
cat R2334.out

#!/bin/sh
# Run with sh inside the row's designated Mac mini replay folder.
set -eu
cd "$(dirname "$0")"
test "$(basename "$PWD")" = r2333
lean="$HOME/.elan/bin/lean"
"$lean" --version > toolchain.out
grep -Eq 'version 4\.36\.0([, )]|$)' toolchain.out

check_memory() {
    memory_pressure -Q > "$1.memory.out"
    pct=$(sed -nE 's/.*free percentage: ([0-9]+)%.*/\1/p' "$1.memory.out")
    test -n "$pct" && test "$pct" -ge 40
}

for file in R2332 R2332_neg R2333; do
    check_memory "$file"
    code=0
    "$lean" -j1 -M 4000 "$file.lean" > "$file.out" 2>&1 || code=$?
    echo "$code" > "$file.exit"
    case "$file" in
        R2332_neg)
            test "$code" -eq 1
            test "$(grep -c '^is false$' "$file.out")" -eq 4
            test "$(grep -c ': error:' "$file.out")" -eq 4
            ;;
        *)
            test "$code" -eq 0
            test "$(grep -c 'does not depend on any axioms$' "$file.out")" -eq "$(grep -c '^theorem ' "$file.lean")"
            ;;
    esac
done

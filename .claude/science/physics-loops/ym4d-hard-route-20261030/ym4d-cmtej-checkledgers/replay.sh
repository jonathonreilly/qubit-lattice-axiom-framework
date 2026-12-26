#!/bin/sh
# Replay the row 2284 arithmetic in its assigned Mini directory.
set -eu
cd "$(dirname "$0")"
exec ssh -T -o BatchMode=yes -o ConnectTimeout=8 bridger '
set -eu
cd "/Volumes/SANDISK SSD/lean-replay"
mkdir -p r2284
cd r2284
incoming=$(mktemp ./r2284-incoming.XXXXXX)
trap "rm -f -- \"\$incoming\"" EXIT
cat > "$incoming"
if [ -e R2284Ledgers.lean ]; then
    if ! cmp -s "$incoming" R2284Ledgers.lean; then
        echo "A different R2284Ledgers.lean already exists in the replay directory." >&2
        exit 1
    fi
else
    mv "$incoming" R2284Ledgers.lean
fi

pressure=$(memory_pressure)
free=$(printf "%s\n" "$pressure" | sed -nE "s/^System-wide memory free percentage: ([0-9]+)%$/\\1/p")
case "$free" in
    ""|*[!0-9]*) echo "Could not read the free memory percentage." >&2; exit 1 ;;
esac
printf "Free memory before Lean: %s%%\n" "$free"
if [ "$free" -lt 40 ]; then
    echo "Lean was skipped below the 40% memory threshold." >&2
    exit 1
fi
version=$("$HOME/.elan/bin/lean" --version)
printf "%s\n" "$version"
case "$version" in
    *"version 4.36.0,"*) ;;
    *) echo "The replay requires Lean 4.36.0." >&2; exit 1 ;;
esac
shasum -a 256 R2284Ledgers.lean
"$HOME/.elan/bin/lean" -j1 -M 4000 R2284Ledgers.lean
echo "Lean exit=0"
' < R2284Ledgers.lean

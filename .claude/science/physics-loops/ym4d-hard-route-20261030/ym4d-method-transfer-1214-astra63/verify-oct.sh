#!/bin/sh
set -eu
cd "$(dirname "$0")/../.."
while IFS="$(printf '\t')" read -r hash source file; do
    [ "$(git hash-object "$file")" = "$hash" ] || { printf '%s\n' "$file differs" >&2; exit 1; }
    printf '%s\t%s\n' "$hash" "$source"
done < _out/scratch/oct-source-objects.tsv

#!/bin/sh
# Call within locked.sh with an existing set of the four three-site pin pairs.
set -eu
root=$1
sampler=${FLUX_BIN:-$root/sample}
mkdir -p "$root/full" "$root/global"
for k in 2300 3000 4000 6000; do
    for p in Z R A D; do for half in 0 1; do for hot in 0 1; do
        stem="${k}_${p}_${half}_${hot}"
        if test -s "$root/full/$stem"; then continue; fi
        echo "full $stem $(date -u +%FT%TZ)"
        FLUX_SUMMARY="$root/global/$stem.tmp" "$sampler" 3 1 "$k" "$p" "$half" "$hot" 512 2048 "$root/pinfields/$k" full > "$root/full.tmp" 2> "$root/full.log.tmp" || { cat "$root/full.log.tmp"; exit 1; }
        test "$(wc -l < "$root/full.tmp")" -eq 16
        mv "$root/global/$stem.tmp" "$root/global/$stem"
        mv "$root/full.log.tmp" "$root/full/$stem.log"
        mv "$root/full.tmp" "$root/full/$stem"
    done; done; done
done

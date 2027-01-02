#!/bin/zsh
set -eu
set -o pipefail
cd "${0:A:h}"
trial=${1:?supply a trial number}
[[ "$trial" = <-> ]] || exit 2
log="lean-${trial}.log"
if [[ -e "$log" ]]; then
    print -u2 'This trial number already has a log.'
    exit 3
fi
while true; do
    mem=$(memory_pressure | awk '/System-wide memory free percentage/ {sub("%","",$NF); print $NF}')
    [[ "$mem" = <-> ]] || exit 4
    other=$(pgrep -x lean | wc -l | tr -d ' ') || [[ "$?" -eq 1 ]]
    [[ "$other" = <-> ]] || exit 5
    printf '%s\t%s\t%s\t%s\n' "$(date -u '+%FT%TZ')" "$trial" "$mem" "$other" >> preflight.tsv
    if (( mem >= 40 && other == 0 )); then break; fi
    sleep 20
done
ELAN_TOOLCHAIN=leanprover/lean4:v4.36.0 ~/.elan/bin/lean -j1 -M 4000 Price.lean > "$log" 2>&1

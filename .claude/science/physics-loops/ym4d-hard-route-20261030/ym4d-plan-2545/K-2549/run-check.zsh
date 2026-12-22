#!/bin/zsh
set -u
set -o pipefail
cd -- "${0:A:h}" || exit 2
for ((i=1; i<=999; i++)); do
    id=$(printf '%03d' $i)
    pre="preflight-$id.log"
    if [[ ! -e "$pre" ]]; then break; fi
done
if [[ -e "$pre" ]]; then exit 2; fi
probe="process-$id.log"
log="lean-$id.log"
while true; do
    date -u '+%FT%TZ' >> "$pre"
    memory_pressure > "pressure-$id.log" 2>> "$pre" || exit 2
    freepct=$(awk '/System-wide memory free percentage:/ { gsub("%","",$NF); print $NF }' "pressure-$id.log")
    [[ "$freepct" == <-> ]] || exit 2
    printf 'Free percent %s\n' "$freepct" >> "$pre"
    if (( freepct < 40 )); then sleep 15; continue; fi
    ctrl=$(lsof -n -P +c 0 -Fpc -a -c '/^zsh$/' -p "$$" -d cwd 2>> "$pre") || exit 2
    print -r -- "$ctrl" >> "$pre"
    [[ "$ctrl" == *czsh* ]] || exit 2
    lsof -n -P +c 0 -Fpc -c '/^lean$/' > "$probe" 2>&1
    rc=$?
    printf 'lean probe exit %s\n' "$rc" >> "$pre"
    if [[ "$rc" == 1 && ! -s "$probe" ]]; then break; fi
    cat "$probe" >> "$pre"
    if [[ "$rc" != 0 ]]; then exit 2; fi
    sleep 15
done
ELAN_TOOLCHAIN=leanprover/lean4:v4.36.0 ~/.elan/bin/lean -j1 -M 4000 CutPrice.lean > "$log" 2>&1
rc=$?
printf 'lean exit %s\n' "$rc" >> "$pre"
cat "$pre" "$log"
exit "$rc"

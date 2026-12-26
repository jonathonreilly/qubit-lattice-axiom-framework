set -eu
file=$1
log=$2
memory_pressure | grep 'free percentage' > "$log.pre"
cat "$log.pre"
awk '/free percentage/ { if ($NF+0 >= 40) ok=1 } END {exit !ok}' "$log.pre"
shasum -a 256 "$file" >> "$log.pre"
ELAN_TOOLCHAIN=leanprover/lean4:v4.36.0 ~/.elan/bin/lean -j1 -M 4000 "$file" > "$log.log" 2>&1 || { head -c 1600 "$log.log"; exit 1; }
cat "$log.log"

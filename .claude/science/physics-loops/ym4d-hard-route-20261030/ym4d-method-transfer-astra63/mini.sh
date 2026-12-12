#!/bin/zsh
# Only send a scratch Lean file to this row's designated replay directory.
set -eu
set -o pipefail
case "$1" in
  *[!A-Za-z0-9_]*|'') exit 2 ;;
esac
name=$1
cd "$(dirname "$0")"
test -f "$name.lean" || exit 2
remote_script=$(cat <<'SHELL'
set -eu
mem=$(/usr/bin/memory_pressure | /usr/bin/awk '/System-wide memory free percentage/ {gsub(/%/,"",$NF);print $NF}')
avg=$(/usr/sbin/sysctl -n vm.loadavg | /usr/bin/awk '{print $2,$3,$4}')
printf 'Free %s%%; load %s\n' "$mem" "$avg"
if ! /usr/bin/awk -v m="$mem" -v a="$avg" 'BEGIN{n=split(a,b," ");if(m+0 < 40 || n != 3)exit 1; for(i=1;i<=3;i++){if(b[i] !~ /^[0-9.]+$/ || b[i]+0 >= 20)exit 1}}'; then exit 75; fi
cd "/Volumes/SANDISK SSD/lean-replay"
if [ ! -d r2456 ]; then mkdir r2456; fi
cd r2456
if [ ! -f lean-toolchain ]; then printf 'leanprover/lean4:v4.36.0\n' > lean-toolchain; fi
if [ "$(cat lean-toolchain)" != "leanprover/lean4:v4.36.0" ]; then exit 64; fi
if [ -e "$name.lean" ]; then echo 'name already present'; exit 65; fi
cat > "$name.lean"
/usr/bin/shasum -a 256 "$name.lean"
~/.elan/bin/lean --version | /usr/bin/grep 'version 4.36.0'
~/.elan/bin/lean -j1 -M 4000 "$name.lean"
SHELL
)
ssh -T -o BatchMode=yes -o StrictHostKeyChecking=yes -o UpdateHostKeys=no -o ConnectTimeout=8 -o LogLevel=ERROR bridger "name=$name; $remote_script" < "$name.lean" 2> >(awk '/Could not resolve/ {print "name resolution failure";next} /timed out/{print "connection timed out";next} /denied/{print "permission denied";next} /Host key/{print "host verification failure";next} /lean|toolchain|Theorem|error:|warning:/ && !/ssh|connected|hostname|[.]local/ {print;next} {print "additional diagnostic withheld to suppress machine names"}' > "$name.err") | tee "$name.log"

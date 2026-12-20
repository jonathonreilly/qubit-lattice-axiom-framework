set -eu
set -o pipefail
if [[ -e "$1".log ]]; then exit 2; fi
/usr/sbin/lsof -nP -Fc -u "$(id -un)" | awk '/^c/{n[$0]++;s++} END{print "processes",s, "Lean",n["clean"]+0,"Lake",n["clake"]+0; if(s<2||n["clean"]||n["clake"])exit 1}' | tee "$1".pre
memory_pressure | awk '/System-wide memory free percentage:/{print; good=($NF+0>=40)} END{if(!good)exit 1}' | tee -a "$1".pre
~/.elan/bin/lean --version | tee -a "$1".pre | grep 'version 4.36.0'
~/.elan/bin/lean -j1 -M 4000 "$2".lean > "$1".log 2>&1 || { ret=$?; head -50 "$1".log; exit "$ret"; }
cat "$1".log

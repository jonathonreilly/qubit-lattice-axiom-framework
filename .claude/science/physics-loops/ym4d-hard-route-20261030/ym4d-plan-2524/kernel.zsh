set -euo pipefail
[[ "$1" = <-> && ! -e "check$1.log" && ! -e "check$1.pre" ]] || exit 2
export ELAN_TOOLCHAIN=leanprover/lean4:v4.36.0
/usr/sbin/lsof -nP -Fc -u "$(id -un)" | awk '/^c/{n[$0]++;s++} END{print "processes",s,"Lean",n["clean"]+0,"Lake",n["clake"]+0; if(s<2||n["clean"]||n["clake"])exit 1}' | tee "check$1.pre"
memory_pressure | awk '/System-wide memory free percentage:/{print; good=($NF+0>=40)} END{if(!good)exit 1}' | tee -a "check$1.pre"
~/.elan/bin/lean --version | tee -a "check$1.pre"
cp Window.lean "check$1.source"
~/.elan/bin/lean -j1 -M 4000 Window.lean > "check$1.log" 2>&1 || { ret=$?; cat "check$1.log"; exit "$ret"; }
cat "check$1.log"

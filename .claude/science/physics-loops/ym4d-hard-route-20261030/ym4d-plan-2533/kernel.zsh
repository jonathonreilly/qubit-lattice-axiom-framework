set -euo pipefail
cd "${0:A:h}"
[[ "$1" = <-> && ! -e "job$1.log" && ! -e "job$1.pre" ]] || exit 2
export ELAN_TOOLCHAIN=leanprover/lean4:v4.36.0
/usr/sbin/lsof -nP -Fc -u "$(id -un)" | awk '/^c/{n[$0]++;s++} END{print "processes",s,"Lean",n["clean"]+0,"Lake",n["clake"]+0; if(s<2||n["clean"]||n["clake"])exit 1}' | tee "job$1.pre"
memory_pressure | awk '/System-wide memory free percentage:/{print; good=($NF+0>=40)} END{if(!good)exit 1}' | tee -a "job$1.pre"
~/.elan/bin/lean --version | tee -a "job$1.pre"
cp Angles.lean "job$1.source"
~/.elan/bin/lean -j1 -M 4000 Angles.lean > "job$1.log" 2>&1 || { ret=$?; head -50 "job$1.log"; exit "$ret"; }
cat "job$1.log"

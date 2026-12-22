set -euo pipefail
cd "${0:A:h}"
[[ "$1" = <-> && ! -e "job$1.log" && ! -e "job$1.pre" ]] || exit 2
export ELAN_TOOLCHAIN=leanprover/lean4:v4.36.0
/usr/sbin/lsof -nP -Fc -u "$(id -un)" 2>"job$1.lsof" | awk '/^c/{n[$0]++;s++} END{print "processes",s,"Lean",n["clean"]+0,"Lake",n["clake"]+0; if(s<2||n["clean"]||n["clake"])exit 1}' | tee "job$1.pre"
memory_pressure | awk '/System-wide memory free percentage:/{print; ok=($NF+0>=40)} END{if(!ok)exit 1}' | tee -a "job$1.pre"
~/.elan/bin/lean --version | tee -a "job$1.pre"
cp Angle.lean "job$1.source"
~/.elan/bin/lean -j1 -M 4000 Angle.lean >"job$1.log" 2>&1 || { ret=$?; head -70 "job$1.log"; exit "$ret"; }
cat "job$1.log"

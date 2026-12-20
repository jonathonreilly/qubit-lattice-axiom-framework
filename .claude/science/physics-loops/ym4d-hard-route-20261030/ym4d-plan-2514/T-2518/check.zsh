set -eu
set -o pipefail
cd "${0:A:h}"
label=$1
if [[ -e $label.log || -e $label.pre ]]; then exit 2; fi
/usr/sbin/lsof -nP -Fc -u "$(id -un)" | awk '/^c/{n[$0]++;s++} END{print "processes",s, "Lean",n["clean"]+0,"Lake",n["clake"]+0; if(s<2||n["clean"]||n["clake"])exit 1}' | tee $label.pre
memory_pressure | awk '/System-wide memory free percentage:/{print; good=($NF+0>=40)} END{if(!good)exit 1}' | tee -a $label.pre
~/.elan/bin/lean --version | tee -a $label.pre | grep -F 'version 4.36.0'
~/.elan/bin/lean -j1 -M 4000 Trace.lean > $label.log 2>&1 || { rc=$?; cat $label.log; exit $rc; }
cat $label.log

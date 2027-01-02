set -euo pipefail
cd "${0:A:h}"
[[ "$1" = <-> && ! -e "job$1.log" && ! -e "job$1.pre" ]] || exit 2
export ELAN_TOOLCHAIN=leanprover/lean4:v4.36.0
gate_check() {
    /usr/sbin/lsof -nP -Fc 2>>"job$1.lsof" | awk '
      /^c/ {all++; if ($0=="clean") lean++; if ($0=="clake") lake++}
      END {print "visible processes",all,"lean",lean+0,"lake",lake+0;
           if(all<2||lean||lake)exit 1}' | tee -a "job$1.pre" || return 1
    memory_pressure | awk '/System-wide memory free percentage:/{
          print; ok=($NF+0>=40)} END{if(!ok)exit 1}' | tee -a "job$1.pre" || return 1
}
cp Escape.lean "job$1.source"
until gate_check "$1"; do sleep 15; done
~/.elan/bin/lean --version | tee -a "job$1.pre"
until gate_check "$1"; do sleep 15; done
~/.elan/bin/lean -j1 -M 4000 Escape.lean >"job$1.log" 2>&1 || {
    rc=$?
    head -80 "job$1.log"
    exit "$rc"
}
cat "job$1.log"

# usage: zsh run-check.zsh <tag> <file-without-.lean>   (run inside ~/ym4d-runs/check-2517/)
set -u
set -o pipefail
tag="$1"; src="$2"
if [[ -e "$tag".log ]]; then echo "log exists: $tag.log"; exit 2; fi
nlean=$(pgrep -x lean | wc -l | tr -d ' ')
nlake=$(pgrep -x lake | wc -l | tr -d ' ')
echo "other Lean processes: $nlean, Lake: $nlake" | tee "$tag".pre
memory_pressure | awk '/System-wide memory free percentage:/{print; good=($NF+0>=40)} END{if(!good)exit 1}' | tee -a "$tag".pre || { echo "less than 40 percent free: not started" | tee -a "$tag".pre; exit 3; }
if [[ "$nlean" != "0" || "$nlake" != "0" ]]; then echo "another Lean or Lake job is running: not started" | tee -a "$tag".pre; exit 4; fi
~/.elan/bin/lean --version | tee -a "$tag".pre | grep -q 'version 4.36.0' || { echo "toolchain is not 4.36.0: not started" | tee -a "$tag".pre; exit 5; }
start=$(date +%s)
~/.elan/bin/lean -j1 -M 4000 "$src".lean > "$tag".log 2>&1
rc=$?
end=$(date +%s)
echo "exit status $rc, seconds $((end-start))" | tee -a "$tag".pre
exit $rc

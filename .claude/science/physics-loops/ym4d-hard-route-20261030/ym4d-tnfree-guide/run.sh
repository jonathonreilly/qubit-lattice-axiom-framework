#!/bin/bash
set -euo pipefail
guide_dir="$(cd "$(dirname "$0")" && pwd)"
repo_dir="$(git -C "$guide_dir" rev-parse --show-toplevel)"
cd "$repo_dir"
scratch="$(mktemp -d /tmp/ym4d-tnfree-run.XXXXXX)"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
export VECLIB_MAXIMUM_THREADS=1 NUMEXPR_NUM_THREADS=1 BLIS_NUM_THREADS=1
if [[ ! -f scripts/automation_lock.py ]]; then
    git show 7c44353cb:scripts/automation_lock.py > "$scratch/automation_lock.py"
    export PYTHONPATH="$scratch${PYTHONPATH:+:$PYTHONPATH}"
fi
c++ -O3 -std=c++17 -dynamiclib "$guide_dir/sample.cpp" -o "$scratch/sample.dylib"
holder="tnfree-2027-$$"
# A busy machine is normal. Never borrow another PID's reservation.
until python3 scripts/lab_ops.py numeric-lock acquire --holder "$holder" --purpose 'row 2027 TN-free GUIDE' --ttl-hours 3 > "$scratch/acquire.json"; do
    rc=$?
    cat "$scratch/acquire.json"
    if (( rc != 2 || SECONDS >= 10440 )); then exit "$rc"; fi
    sleep 30
done
cat "$scratch/acquire.json"
trap 'python3 scripts/lab_ops.py numeric-lock release --holder "$holder"' EXIT
python3 -c 'import sys,json; p=json.load(open(sys.argv[1])); assert p["status"]=="acquired" and p["lock"]["holder_id"]==sys.argv[2]' "$scratch/acquire.json" "$holder"
nice -n 10 python3 "$guide_dir/run.py" "$scratch/sample.dylib"

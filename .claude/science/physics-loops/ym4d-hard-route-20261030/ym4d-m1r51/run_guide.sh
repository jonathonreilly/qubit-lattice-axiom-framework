#!/bin/bash
# Run the prespecified Mac mini GUIDE experiment in one process.
set -euo pipefail
guide_dir="$(cd "$(dirname "$0")" && pwd)"
repo_dir="$(git -C "$guide_dir" rev-parse --show-toplevel)"
cd "$repo_dir"
free_percent="$(memory_pressure | awk '/System-wide memory free percentage/ {gsub(/%/, "", $NF); print $NF}')"
if [[ ! "$free_percent" =~ ^[0-9]+$ ]] || (( free_percent < 50 )); then
    echo "GUIDE requires at least 50 percent free memory, reported $free_percent" >&2
    exit 1
fi

export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
export VECLIB_MAXIMUM_THREADS=1 NUMEXPR_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
helper_dir=""
holder="m1r51-guide-$$"
locked=0
cleanup() {
    result=$?
    if (( locked )); then
        python3 scripts/lab_ops.py numeric-lock release --holder "$holder" >&2 || result=1
    fi
    if [[ -n "$helper_dir" ]]; then
        rm -f "$helper_dir/automation_lock.py"
        rmdir "$helper_dir"
    fi
    exit "$result"
}
trap cleanup EXIT
if [[ ! -f scripts/automation_lock.py ]]; then
    helper_dir="$(mktemp -d /tmp/ym4d-m1r51-lock.XXXXXX)"
    git show 7c44353cb:scripts/automation_lock.py > "$helper_dir/automation_lock.py"
    export PYTHONPATH="$helper_dir${PYTHONPATH:+:$PYTHONPATH}"
fi
echo "memory free $free_percent percent" >&2
python3 scripts/lab_ops.py numeric-lock acquire --holder "$holder" --purpose 'row 2006 replica GUIDE' --ttl-hours 1 >&2
locked=1
nice -n 10 python3 "$guide_dir/replica_guide.py"

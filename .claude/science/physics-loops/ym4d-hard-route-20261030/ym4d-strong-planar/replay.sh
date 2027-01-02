#!/bin/sh
# Invoke from a checkout root. A sparse checkout can recover the two lock
# modules from its own Git objects. Mode "hand" checks the short written tables.
# Mode "lean" also emits and checks the selected window witness.
set -eu

mode=${1:-python}
case "$mode" in
    hand|python|lean) ;;
    *) echo "usage: sh replay.sh [hand|python|lean] [scratch-directory]" >&2; exit 2 ;;
esac
code_dir=$(CDPATH= cd "$(dirname "$0")" && pwd)
lock_root=$(git rev-parse --show-toplevel)
if [ ! -f "$lock_root/scripts/lab_ops.py" ] || [ ! -f "$lock_root/scripts/automation_lock.py" ]; then
    source_root=$lock_root
    temp_root=$(mktemp -d /tmp/row1889-lock.XXXXXX)
    revision=$(git -C "$lock_root" rev-parse HEAD)
    git clone -q --local --shared --single-branch --no-checkout "$lock_root" "$temp_root/checkout"
    lock_root="$temp_root/checkout"
    git -C "$lock_root" update-ref --no-deref HEAD "$revision"
    mkdir -p "$lock_root/scripts"
    for file in lab_ops.py automation_lock.py; do
        object=$(git -C "$source_root" rev-parse ":scripts/$file")
        if ! GIT_NO_LAZY_FETCH=1 git -C "$source_root" cat-file blob "$object" > "$lock_root/scripts/$file" 2>/dev/null; then
            recorded=$(git -C "$source_root" hash-object "$code_dir/lock-source/$file")
            if [ "$recorded" != "$object" ]; then
                echo "The saved $file differs from the checkout index." >&2
                exit 1
            fi
            cp "$code_dir/lock-source/$file" "$lock_root/scripts/$file"
        fi
    done
fi
holder="ym4d-row1889-replay-$$"
priority=$(python3 -c 'import os; print(os.getpriority(os.PRIO_PROCESS,0))')
unset PYTHONOPTIMIZE
export PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
export MKL_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 NUMEXPR_NUM_THREADS=1

run_numeric() {
    if [ "$priority" -ge 10 ]; then
        "$@"
    else
        nice -n "$((10-priority))" "$@"
    fi
}

release() {
    status=$?
    trap - EXIT
    if ! (cd "$lock_root" && python3 scripts/lab_ops.py numeric-lock release --holder "$holder"); then
        test "$status" -ne 0 || status=1
    fi
    exit "$status"
}

(cd "$lock_root" && python3 scripts/lab_ops.py numeric-lock acquire --holder "$holder" --ttl-hours 2 \
    --purpose "row 1889 planar certificate replay")
trap release EXIT
trap 'exit 130' INT
trap 'exit 143' TERM

run_numeric python3 "$code_dir/local_certificate.py"
run_numeric python3 "$code_dir/curvature_certificate.py"
run_numeric python3 "$code_dir/short_certificate.py"
if [ "$mode" = hand ]; then
    run_numeric python3 "$code_dir/split_certificate.py"
    exit
fi
driver=child_delete.py
profile=${PLANAR_PROFILE:-"$code_dir/profile.json"}
power=$(python3 -c 'import json,sys; print(json.load(open(sys.argv[1]))["physicalPower"])' "$profile")
if [ "$mode" = python ]; then
    run_numeric python3 "$code_dir/split_certificate.py"
    run_numeric python3 "$code_dir/$driver" "$profile" --power "$power" --check-rows
    exit
fi

command -v lean
if [ "$#" -ge 2 ]; then
    scratch_dir=$(mktemp -d "$2/row1889.XXXXXX")
else
    scratch_dir=$(mktemp -d /tmp/row1889.XXXXXX)
fi
scratch_dir=$(CDPATH= cd "$scratch_dir" && pwd)
printf 'Kernel inputs in %s\n' "$scratch_dir"
for module in PlanarEdge PathFloor PlanarProfile LeafBounds SplitTests SourceFirst Pencil ShortEdge Gram Window; do
    cp "$code_dir/$module.lean" "$scratch_dir/"
done
run_numeric python3 "$code_dir/split_certificate.py" --lean "$scratch_dir/SplitWitness.lean"
run_numeric python3 "$code_dir/$driver" "$profile" \
    --power "$power" --lean "$scratch_dir/ProfileWitness.lean"
cd "$scratch_dir"
export LEAN_PATH=.
lean --version
for module in PlanarEdge PathFloor PlanarProfile LeafBounds SplitTests SplitWitness SourceFirst Pencil ShortEdge Gram Window WindowWitnessData; do
    run_numeric lean -j1 -M 1100 -o "$module.olean" "$module.lean"
done
for part in WindowWitnessPart*.lean; do
    run_numeric lean -j1 -M 1100 -o "${part%.lean}.olean" "$part"
done
run_numeric lean -j1 -M 1100 ProfileWitness.lean

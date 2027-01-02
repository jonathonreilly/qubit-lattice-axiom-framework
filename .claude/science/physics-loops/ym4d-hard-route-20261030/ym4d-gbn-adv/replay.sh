#!/bin/sh
set -eu
cd "$(dirname "$0")"
scratch=$(mktemp -d /tmp/row2012check.XXXXXX)
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 OMP_NUM_THREADS=1
lock=../ym4d-strong-planar/lock-source/lab_ops.py
holder=gbn-adv-check-$$
python3 build.py "$scratch"
python3 "$lock" numeric-lock acquire --holder "$holder" --purpose 'row 2012 frozen test replay' --ttl-hours 1
trap 'python3 "$lock" numeric-lock release --holder "$holder"' EXIT
trap 'exit 1' INT TERM HUP
nice -n 10 python3 - "$scratch" <<'PY'
from pathlib import Path
import sys
import numpy as np
import experiment as ex

# Replay the largest measured response, with the same ends, fit and seeds.
scratch=Path(sys.argv[1])
original=ex.DATA/"b230_L4"
ex.DATA=scratch/"data"
dest=ex.DATA/"b230_L4"
dest.mkdir(parents=True)
with np.load(original/"refit_18.npz") as f:
    params=f["params"]
(dest/"refit_18.npz").write_bytes((original/"refit_18.npz").read_bytes())
ex.sample(scratch,230,4,18,params,"test")
with np.load(original/"test_18.npz") as a, np.load(dest/"test_18.npz") as b:
    np.testing.assert_array_equal(a["held"],b["held"])
    print("Peak response replay matched all",a["held"].size,"held-out block moments exactly.")
PY

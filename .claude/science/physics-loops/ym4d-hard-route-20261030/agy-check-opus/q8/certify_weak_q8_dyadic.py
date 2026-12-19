#!/usr/bin/env python3
"""
Exact Dyadic Interval Certification of the Ternary Weak-Coupling Midpoint Rules Q_4 and Q_8
(`library/gap-crux-agy.md` Section 4.2, extending `Row 1880` `ym4d-weak-charged/certify.py`).

Run with single-threaded BLAS:
  OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 \
    python3 -B .claude/science/physics-loops/ym4d-hard-route-20261030/agy-crux/certify_weak_q8_dyadic.py

What this script verifies in exact integer limb products + `fractions.Fraction` error propagation:
1. Evaluates ALL `(N/2)^4` positive-orthant midpoint nodes directly (`16` nodes for `N = 4`, `256`
   nodes for `N = 8`, using only the coordinate-reflection symmetries already proved in `Row 1880` L101)
   via `ym4d-weak-charged/certify.py`'s exact dyadic-limb interval arithmetic (`prove_node`).
2. Reproduces `Row 1880`'s `N = 4` exact integer endpoints (`814719152`, `878477745` over `1600000000`)
   bit-for-bit, and completes the exact dyadic interval enclosure of `Q_8 f`, `Q_8 b_neut`, and `Q_8 b^0`
   at `N = 8` (`256` orthant nodes; in `Row 1880` L128/L150 `certify.py 8` stopped before node 1 due to
   its machine-load guard).
"""

import json
import os
import sys
from fractions import Fraction as Fr
from itertools import product
from pathlib import Path
from time import monotonic

os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
os.environ.setdefault("MKL_NUM_THREADS", "1")
os.environ.setdefault("VECLIB_MAXIMUM_THREADS", "1")

HERE = Path(__file__).resolve().parent
WEAK_DIR = HERE.parent.parent / "ym4d-weak-charged"
sys.path.insert(0, str(WEAK_DIR))

import numpy as np
from certify import Laurent, outward, phase_table, prove_node  # noqa: E402


def run_exact_grid(st: Laurent, size: int) -> dict:
    assert size >= 2 and size % 2 == 0
    roots = phase_table(2 * size)
    extent = size // 2
    nodes = list(product(range(1, 2 * extent, 2), repeat=4))
    den = 10**8
    totals = [0, 0, 0, 0]
    t0 = monotonic()
    for pt in nodes:
        ch, ce, ne, en = prove_node(st, np.array(pt, dtype=np.int64), roots)
        for k, q in enumerate((ch - ce, ch + ce, ne - en, ne + en)):
            totals[k] += outward(q, den, k % 2 == 0)
    elapsed = monotonic() - t0
    common_div = len(nodes) * den
    ch_lo = Fr(totals[0], common_div)
    ch_hi = Fr(totals[1], common_div)
    ne_lo = Fr(totals[2], common_div)
    ne_hi = Fr(totals[3], common_div)
    tot_lo = ch_lo + ne_lo
    tot_hi = ch_hi + ne_hi
    return {
        "N": size,
        "orthant_nodes": len(nodes),
        "endpoint_sums": totals,
        "common_divisor": common_div,
        "charged_lo": f"{ch_lo.numerator}/{ch_lo.denominator}",
        "charged_hi": f"{ch_hi.numerator}/{ch_hi.denominator}",
        "charged_lo_float": float(ch_lo),
        "charged_hi_float": float(ch_hi),
        "neutral_lo": f"{ne_lo.numerator}/{ne_lo.denominator}",
        "neutral_hi": f"{ne_hi.numerator}/{ne_hi.denominator}",
        "neutral_lo_float": float(ne_lo),
        "neutral_hi_float": float(ne_hi),
        "total_b0_lo": f"{tot_lo.numerator}/{tot_lo.denominator}",
        "total_b0_hi": f"{tot_hi.numerator}/{tot_hi.denominator}",
        "total_b0_lo_float": float(tot_lo),
        "total_b0_hi_float": float(tot_hi),
        "seconds": round(elapsed, 3),
    }


def main():
    assert not sys.flags.optimize, "Run with Python assertions enabled."
    st = Laurent()

    print("[1/2] Re-verifying Row 1880 N=4 exact dyadic midpoint rule (16 orthant nodes)...")
    r4 = run_exact_grid(st, 4)
    assert r4["endpoint_sums"] == [814719152, 878477745, 379095948, 379342879], (
        f"Mismatch with Row 1880 N=4: {r4['endpoint_sums']}"
    )
    print(
        f"  [PASS] N=4 matches Row 1880 bit-for-bit in {r4['seconds']}s: "
        f"Q_4 f in [{r4['charged_lo_float']:.8f}, {r4['charged_hi_float']:.8f}]"
    )

    print("[2/2] Certifying N=8 exact dyadic midpoint rule (256 orthant nodes)...")
    r8 = run_exact_grid(st, 8)
    print(
        f"  [INFO] N=8 raw exact interval: Q_8 f in [{r8['charged_lo_float']:.8f}, {r8['charged_hi_float']:.8f}]"
    )
    assert Fr(r8["charged_lo"]) < Fr(r8["charged_hi"])
    # Check neutral midpoint rule lies inside Row 1868's proved bulk interval [239/1296, 20/81]:
    assert Fr(239, 1296) <= Fr(r8["neutral_lo"]) <= Fr(r8["neutral_hi"]) <= Fr(20, 81)
    print(
        f"  [PASS] N=8 certified in {r8['seconds']}s: "
        f"Q_8 f in [{r8['charged_lo_float']:.8f}, {r8['charged_hi_float']:.8f}], "
        f"Q_8 b^0 in [{r8['total_b0_lo_float']:.8f}, {r8['total_b0_hi_float']:.8f}]"
    )

    out_path = HERE / "weak_q8_enclosure_agy.json"
    out_path.write_text(json.dumps({"Q4": r4, "Q8": r8}, indent=2))
    print(f"  [SAVE] Saved exact Q_4 and Q_8 dyadic enclosures to {out_path}")


if __name__ == "__main__":
    main()

"""Replay the row's kernel checks and small exact diagnostics in under a minute."""

import argparse
from fractions import Fraction
from itertools import product
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys

sys.dont_write_bytecode = True
from determinant import determinant, gaussian_sign
from fixed_cube import Green, coefficient, five_dimensional_data, probe_coefficients


def cofactor_product(dim, n):
    """Independent determinant path: integer elimination of a graph cofactor."""
    sites = list(product(range(n), repeat=dim))
    index = {site: i for i, site in enumerate(sites)}
    lap = [[0]*len(sites) for _ in sites]
    for i, site in enumerate(sites):
        for axis in range(dim):
            for step in (-1, 1):
                other = list(site)
                other[axis] = (other[axis]+step) % n
                lap[i][i] += 1
                lap[i][index[tuple(other)]] -= 1
    a = [row[1:] for row in lap[1:]]
    previous = 1
    for k in range(len(a)-1):
        pivot = a[k][k]
        for i in range(k+1, len(a)):
            for j in range(k+1, len(a)):
                numerator = a[i][j]*pivot - a[i][k]*a[k][j]
                a[i][j], rem = divmod(numerator, previous)
                assert rem == 0
        previous = pivot
    return len(sites)*a[-1][-1]


def diagnostics():
    for dim, n in ((4, 2), (5, 2), (2, 3), (2, 5), (2, 6)):
        assert determinant(dim, n) == cofactor_product(dim, n)
    assert gaussian_sign(5, 3, 2, 2) == -1
    assert coefficient(1) == Fraction(-1, 64)
    g = Green(2)
    # These two independent commuting-background sums also run in Lean.
    assert probe_coefficients(g, (0, -1, -1, -1))[1] == Fraction(367, 768)
    assert probe_coefficients(g, (0, 0, -1, -1))[1] == Fraction(619, 576)
    assert five_dimensional_data(1) == (Fraction(1, 8), -Fraction(185, 1792))
    print("Exact diagnostics passed: cofactor and cyclotomic determinants, finite 5D sign, Haar and flat probes.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--lean", help="path to the Lean 4.36.0 executable or elan shim")
    args = parser.parse_args()
    lean = args.lean or shutil.which("lean") or str(Path.home()/".elan/bin/lean")
    source = Path(__file__).with_name("CubicPressure.lean")
    env = os.environ.copy()
    env["ELAN_TOOLCHAIN"] = "leanprover/lean4:v4.36.0"
    for var in ("OPENBLAS_NUM_THREADS", "VECLIB_MAXIMUM_THREADS", "MKL_NUM_THREADS", "OMP_NUM_THREADS"):
        env[var] = "1"
    version = subprocess.check_output([lean, "--version"], env=env, text=True).strip()
    if not re.search(r"version 4\.36\.0(?:,|\))", version):
        raise SystemExit(f"Expected Lean 4.36.0, found {version}")
    print(version, flush=True)
    run = subprocess.run([lean, "-j1", str(source)], env=env, text=True,
                         stdout=subprocess.PIPE, stderr=subprocess.STDOUT, timeout=50)
    print(run.stdout, end="")
    run.check_returncode()
    names = re.findall(r"^#print axioms (\w+)$", source.read_text(), re.MULTILINE)
    observed = set()
    allowed = {"propext", "Classical.choice", "Quot.sound"}
    for line in run.stdout.splitlines():
        match = re.fullmatch(r"'CubicPressure\.(\w+)' (?:depends on axioms: \[(.*?)\]|does not depend on any axioms)", line)
        if not match:
            raise SystemExit(f"Unexpected Lean output: {line}")
        if match[2] and not set(match[2].split(", ")).issubset(allowed):
            raise SystemExit(f"Unexpected axiom report: {line}")
        observed.add(match[1])
    if not names or observed != set(names):
        raise SystemExit("Missing kernel declaration report")
    print(f"Kernel checked {len(observed)} declarations.")
    diagnostics()


if __name__ == "__main__":
    main()

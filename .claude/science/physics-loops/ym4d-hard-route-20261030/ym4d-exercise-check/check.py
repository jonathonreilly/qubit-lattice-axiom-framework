"""Build and run walks.cpp after acquiring the machine numeric lock."""
from collections import Counter
from fractions import Fraction
from math import factorial, isqrt
import os
from pathlib import Path
import resource
import subprocess
import sys
import tempfile

HERE = Path(__file__).resolve().parent
GRID = 10**12
PRINT = 10**9
# Decimal upper bounds as printed in section 8.3, in units of 10^-5.
CLAIMED = {9: (98647, 97256), 10: (69439, 68533), 11: (48826, 48233)}
WORDS = {4: 0, 6: 24, 8: 4, 10: 360, 12: 2808, 14: 22008}


def bessel_ratio():
    # For Haar x = Re(g), r(1) = E[x exp(x)] / E[exp(x)].
    # Include j = 0,...,15 in the positive even/odd expansions.
    moment = Fraction(1)
    denominator = numerator = Fraction(0)
    for j in range(16):
        denominator += moment / factorial(2*j)
        moment *= Fraction(2*j + 1, 2*j + 4)
        if j == 0:
            assert moment == Fraction(1, 4)
        if j == 4:
            assert moment == Fraction(21, 512)
        numerator += moment / factorial(2*j + 1)
    # M <= 1, and successive reciprocal factorials two apart have ratio < 1/2.
    return (numerator / (denominator + Fraction(2, factorial(32))),
            (numerator + Fraction(2, factorial(33))) / denominator)


def outward(x, upper):
    q, r = divmod(x.numerator * PRINT, x.denominator)
    return q + int(upper and bool(r))


def decimal(n):
    return f"{n // PRINT}.{n % PRINT:09}"


def bounds(hist, k, r):
    slow = sup = 0
    for z, n in hist.items():
        value = z * GRID**2
        root = isqrt(value)
        slow += n * root
        sup += n * (root + (root**2 != value))
    lo = 2 * Fraction(slow, GRID) * r[0]**k
    hi = 2 * Fraction(sup, GRID) * r[1]**k
    return slow, sup, lo, hi


def run(binary, kind, n):
    out = subprocess.check_output([binary, kind, str(n)], text=True)
    lines = out.splitlines()
    print(lines[0], flush=True)
    if kind == "closed":
        label, length, words = lines[0].split()
        assert label == "words" and int(length) == 2 * n
        assert int(words) == WORDS[2 * n]
        return
    _, k, arc, ends, mass, pairs = lines[0].split()
    assert int(k) == n and arc == kind and int(mass) == 5**n
    hist = Counter()
    for line in lines[1:]:
        label, k, arc, z, multiplicity = line.split()
        assert label == "hist" and int(k) == n and arc == kind
        hist[int(z)] += int(multiplicity)
    assert sum(hist.values()) == int(ends)
    assert sum(z * mult for z, mult in hist.items()) == int(pairs)
    if n == 1:
        assert hist == {1: 5}  # five distinct next arcs, one path each
    low, high, theta_low, theta_high = bounds(hist, n, bessel_ratio())
    print(f"sum_sqrt x {GRID} in [{low}, {high}], theta in "
          f"[{decimal(outward(theta_low, False))}, "
          f"{decimal(outward(theta_high, True))}]", flush=True)
    if n in CLAIMED:
        claimed = Fraction(CLAIMED[n][int(kind == "parallel")], 10**5)
        if theta_high <= claimed:
            comparison = "holds"
        elif theta_low > claimed:
            comparison = "fails"
        else:
            comparison = "unresolved"
        print(f"printed ceiling {comparison}, upper < 1: {theta_high < 1}",
              flush=True)


if __name__ == "__main__":
    for name in ("OPENBLAS_NUM_THREADS", "VECLIB_MAXIMUM_THREADS",
                 "OMP_NUM_THREADS", "MKL_NUM_THREADS"):
        os.environ[name] = "1"
    with tempfile.TemporaryDirectory(dir="/tmp") as temp:
        binary = Path(temp) / "walks"
        subprocess.run(["c++", "-Wall", "-Wextra", "-O3", "-std=c++17",
                        HERE / "walks.cpp", "-o", binary], check=True)
        for half in range(2, 8):
            run(binary, "closed", half)
        for k in (1, 6, 9, 10, 11):
            for kind in ("adjacent", "parallel"):
                run(binary, kind, k)
    peak = resource.getrusage(resource.RUSAGE_CHILDREN).ru_maxrss
    if sys.platform != "darwin":
        peak *= 1024
    print(f"maximum child RSS = {peak} bytes", file=sys.stderr)

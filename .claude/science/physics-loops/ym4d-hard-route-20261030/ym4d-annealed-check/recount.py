"""Row 2136. Run under the repository machine numeric lock. No sample arrays on disk."""
import argparse
from collections import Counter
from fractions import Fraction as Q
from math import factorial, isqrt
import os
from pathlib import Path
import resource
import subprocess
import sys
import tempfile
import time

HERE = Path(__file__).resolve().parent
P = 10**12
GRID = 10**9


def ceil_div(n, d):
    return -(-n // d)


def ratio(a):
    """u(a) = E[x exp(a x)]/E[exp(a x)] via the Haar moment recurrence."""
    m = Q(1)
    num = den = Q(0)
    for j in range(20):
        den += m * a**(2*j) / factorial(2*j)
        m *= Q(2*j+1, 2*j+4)
        if j == 0:
            assert m == Q(1, 4)
        if j == 4:
            assert m == Q(21, 512)
        num += m * a**(2*j+1) / factorial(2*j+1)
    assert 0 < a <= 6
    # First omitted powers 40 and 41. M<=1 and the ratio of successive
    # same-parity exponential terms is <1/2 in both tails.
    lo = num / (den + 2*a**40/factorial(40))
    hi = (num + 2*a**41/factorial(41)) / den
    return lo.numerator*P//lo.denominator, ceil_div(hi.numerator*P, hi.denominator)


def weights(k, beta):
    r = ratio(beta)
    u = ratio(6*beta)
    return r, [[v**d * P**(2*k-d) for d in range(2*k+1)] for v in u]


def interval(k, histograms, beta):
    r, (wl, wh) = weights(k, beta)
    den = P**(2*k)
    low = high = 0
    for h, multiplicity in histograms.items():
        a = GRID**2 * sum(x*y for x, y in zip(h, wl))
        b = GRID**2 * sum(x*y for x, y in zip(h, wh))
        l, t = isqrt(a//den), isqrt(b//den)
        t += t*t*den < b
        assert l*l*den <= a and b <= t*t*den
        low += multiplicity*l
        high += multiplicity*t
    bot = 2*Q(low, GRID)*Q(r[0], P)**k
    top = 2*Q(high, GRID)*Q(r[1], P)**k
    scale = 10**9
    return (bot.numerator*scale//bot.denominator,
            ceil_div(top.numerator*scale, top.denominator))


def recount(binary, k, kind):
    start = time.monotonic()
    histograms = Counter()
    paths = pairs = 0
    with subprocess.Popen([binary, str(k), kind], stdout=subprocess.PIPE, text=True) as process:
        for line in process.stdout:
            n, *h = map(int, line.split())
            assert len(h)==2*k+1 and sum(h)==n*n and h[0]>=n
            assert not any(h[2*k-1:])
            paths += n
            pairs += n*n
            histograms[tuple(h)] += 1
        if process.wait():
            raise RuntimeError("cover enumeration failed")
    assert paths==5**k
    if k==1:
        assert histograms=={(1,0,0): 5}
    author = HERE.parent / "ym4d-annealed-fable" / f"h_{k}_{0 if kind=='adj' else 4}.txt"
    matched = "absent"
    if author.is_file():
        old = Counter()
        with author.open() as stream:
            for line in stream:
                _, n, zeq, *h = map(int, line.split())
                assert sum(h)==n*n and h[0]>=zeq
                old[tuple(h)] += 1
        assert histograms==old
        matched = "equal"
    lo, hi = interval(k, histograms, Q(9,10))
    lo1, hi1 = interval(k, histograms, Q(1))
    print(k, kind, sum(histograms.values()), paths, pairs, lo, hi, lo1, hi1,
          matched, f"{time.monotonic()-start:.1f}", flush=True)
    if k==10:
        assert hi < 10**9
        # A second, lower-precision certificate for the final comparison:
        # use the short hand bounds and round each square root up to an INTEGER.
        den = 50**(2*k)
        weight = [37**d * 50**(2*k-d) for d in range(2*k+1)]
        cap = 0
        for h, multiplicity in histograms.items():
            numerator = sum(x*y for x, y in zip(h, weight))
            n = isqrt(numerator//den)
            n += n*n*den < numerator
            assert (n-1)**2*den < numerator <= n*n*den
            cap += multiplicity*n
        assert 2*cap*109**k < 500**k
        print("coarse_upper", kind, "sum_of_integer_ceilings", cap,
              "scalar_numerator", 2*cap*109**k, "denominator", 500**k, flush=True)
    assert lo1 >= 10**9


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--min-k", type=int, default=1)
    p.add_argument("--max-k", type=int, default=10)
    args = p.parse_args()
    if not 1 <= args.min_k <= args.max_k <= 10:
        p.error("require 1 <= min-k <= max-k <= 10")
    for name in ("OPENBLAS_NUM_THREADS","OMP_NUM_THREADS","VECLIB_MAXIMUM_THREADS","MKL_NUM_THREADS"):
        os.environ[name] = "1"
    for a in (Q(9,10), Q(27,5), Q(1), Q(6)):
        print(f"u({a}) * {P} in {ratio(a)}", flush=True)
    print("k arc ends paths ordered_pairs lo_0.9 hi_0.9 lo_1 hi_1 old_histogram seconds", flush=True)
    with tempfile.TemporaryDirectory(prefix="ym4d-2136-", dir="/tmp") as tmp:
        binary = Path(tmp) / "count"
        subprocess.run(["c++","-O3","-std=c++17","-Wall","-Wextra",HERE/"count.cpp","-o",binary], check=True)
        for k in range(args.min_k, args.max_k+1):
            for kind in ("adj","par"):
                recount(binary, k, kind)
    rss = resource.getrusage(resource.RUSAGE_CHILDREN).ru_maxrss
    print("peak_child_RSS_bytes", rss if sys.platform=="darwin" else 1024*rss)


if __name__=="__main__":
    main()

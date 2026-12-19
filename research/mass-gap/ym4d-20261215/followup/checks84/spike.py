"""Finite controls for the conditional single-sign comparison in SP84."""
from fractions import Fraction as Q
from itertools import product
from math import exp, fsum, log, prod
from os import PRIO_PROCESS, environ, getpriority
from resource import RUSAGE_SELF, getrusage
from sys import platform

from refresh import nodes


def cells():
    # Retain small masses on a biased four-sign conditional law.
    words = range(16)
    weights = [prod(i if u >> j & 1 else 8-i for j, i in enumerate((1, 3, 5, 6)))
               for u in words]
    z = 8**4
    assert sum(weights) == z
    kept = [w if 8*w <= z else 0 for w in weights]
    assert 0 < sum(kept) < z
    totals = [sum(kept[b::2]) for b in (0, 1)]
    count = total_square = total_tv = duplicated = 0
    for a, b, c in product(words, words, range(4)):
        freq = [0]*8
        for u in words:
            image = (((a & u).bit_count() % 2) + 2*((b & u).bit_count() % 2)) ^ c
            freq[4*(u % 2)+image] += kept[u]
        errors = [4*w-totals[j//4] for j, w in enumerate(freq)]
        total_square += sum(x*x for x in errors)
        if a == b:
            duplicated += sum(x*x for x in errors)
        total_tv += sum(abs(x) for x in errors)
        count += 1
    squared = Q(total_square, 16*z*z*count)
    predicted = Q(3*sum(w*w for w in kept), 4*z*z)
    assert squared == predicted
    assert Q(total_tv, 4*z*count)**2 <= 8*squared
    # If both outputs read the same row there are only two possible images.
    assert Q(duplicated, 16*z*z*(count//16)) > squared
    print(f"SP84 {count} maps, sum of retained cell variances {squared}")


def gain(n):
    strength, beta, tau = 0.45, 0.1, 0.02
    atten = exp(-3*tau/beta)
    def entropy(v):
        return -fsum(p*log(p) for p in ((1+v)/2, (1-v)/2))
    increase = fsum(w*(entropy(strength*x*atten)-entropy(strength*x)) for x, w in nodes(n))
    half_risk = strength**2*(1-atten**2)/8
    assert half_risk < increase < 2*half_risk
    return increase, half_risk


if __name__ == "__main__":
    assert getpriority(PRIO_PROCESS, 0) > 0
    for key in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS",
                "VECLIB_MAXIMUM_THREADS"):
        assert environ[key] == "1"
    cells()
    rows = [gain(n) for n in (40, 64)]
    assert max(abs(a-b) for a, b in zip(*rows)) < 1e-13
    print("Haar sign entropy increase and half the prediction risk")
    print(" ".join(f"{x:.10f}" for x in rows[-1]))
    assert getrusage(RUSAGE_SELF).ru_maxrss*(1 if platform == "darwin" else 1024) < 1_500_000_000

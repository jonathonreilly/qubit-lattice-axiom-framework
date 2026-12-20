"""Two finite history tests for OV103i and JO103i. Logarithms are natural."""

import itertools
import math
import os
import resource
import sys
from fractions import Fraction


def entropy(law):
    return -math.fsum(float(p)*math.log(float(p)) for p in law.values() if p)


def project(law, indices):
    result = {}
    for word, mass in law.items():
        key = tuple(word[j] for j in indices)
        result[key] = result.get(key, 0) + mass
    return result


def information(law, a, b, c=()):
    h = lambda ids: entropy(project(law, ids))
    return h(a+c) + h(b+c) - h(c) - h(a+b+c)


def history(n, steps):
    p, q = Fraction(1, n), Fraction(1, n*n)
    moves = {}
    for common, x, y in itertools.product(range(2), repeat=3):
        prob = (p if common else 1-p)*(q if x else 1-q)*(q if y else 1-q)
        key = common ^ x, common ^ y
        moves[key] = moves.get(key, 0) + prob
    assert sum(moves.values()) == 1 and min(moves.values()) > 0
    full = {word: Fraction(1, 4) for word in itertools.product(range(2), repeat=2)}
    for _ in range(steps):
        full = {word+(word[-2] ^ x, word[-1] ^ y): weight*prob
                for word, weight in full.items() for (x, y), prob in moves.items()}
    assert sum(full.values()) == 1
    return full


def parity(n, steps, private=False):
    return -0.5*math.expm1(steps*math.log1p(-2/(n*n if private else n)))


def displacement(n, a, b, joint):
    # Direct product over the three time regions, with private flips.
    probs = [parity(n, a-joint), parity(n, b-joint), parity(n, joint),
             parity(n, a, True), parity(n, b, True)]
    law = {}
    for bits in itertools.product(range(2), repeat=5):
        x, y, z, u, v = bits
        key = x ^ z ^ u, y ^ z ^ v
        law[key] = law.get(key, 0.) + math.prod(p if bit else 1-p for bit, p in zip(bits, probs))
    return information(law, (0,), (1,))


def exact_control():
    n = 6
    full = history(n, 4)
    assert len(full) == 1024
    assert all(weight == full[tuple(x for t in reversed(range(5))
                                    for x in path[2*t:2*t+2])]
               for path, weight in full.items())
    pairs = list(itertools.combinations_with_replacement(range(5), 2))
    witnesses = 0
    for (i, j), (k, l) in itertools.product(pairs, repeat=2):
        joint = max(0, min(j, l)-max(i, k))
        small = project(full, (2*i, 2*j, 2*k+1, 2*l+1))
        value = information(small, (0, 1), (2, 3))
        assert abs(value-displacement(n, j-i, l-k, joint)) < 1e-12
        if joint:
            assert value > 1e-5
            witnesses += 1
        else:
            assert abs(value) < 1e-12
    for t in range(1, 5):
        m = project(full, (0, 1, 2*t, 2*t+1))
        r = information(m, (1,), (2,), (0,))
        paired = information(m, (0, 2), (1, 3))
        remainder = information(m, (2,), (3,), (0, 1))
        assert abs(r) < 1e-12 and remainder > 0
        assert abs(paired-2*r-remainder) < 1e-12
    print("Time-reversed rational histories", len(full), "interval pairs", len(pairs)**2,
          "positive overlaps", witnesses)


def transport():
    intervals = list(itertools.combinations_with_replacement(range(-4, 5), 2))
    checked = 0
    for (i, j), (k, l) in itertools.product(intervals, repeat=2):
        start, end = max(i, k), min(j, l)
        if start > end:
            continue
        common = 0
        for velocity in (-1, 1):
            left = {x-velocity*t for x in range(-24, 0) for t in (i, j)}
            right = {x-velocity*t for x in range(24) for t in (k, l)}
            common += len(left & right)
        xor_length = len(set(range(i, j)) ^ set(range(k, l)))
        assert common == 2*(end-start) + xor_length
        checked += 1
    print("Transported label intersections including points", checked)


def limits():
    for power in (8, 16, 32, 64):
        n = 2**power
        d = math.isqrt(n)
        scale = n/(d*math.log(n/d))
        equal = scale*displacement(n, d, d, d)
        nested = scale*displacement(n, d, 5*d, d)
        print("n = 2^"+str(power), "equal and nested", f"{equal:.8f}", f"{nested:.8f}")
    assert max(abs(equal-1), abs(nested-1)) < 0.09
    # Minimum allowed common slope from the centered two-corner inequalities.
    lower = Fraction(2, 5)
    assert 2*(1-lower) == 1 + lower/2
    assert 2*(1-Fraction(1, 3)) > 1 + Fraction(1, 3)/2


if __name__ == "__main__":
    assert os.getpriority(os.PRIO_PROCESS, 0) >= 10
    assert os.environ["OPENBLAS_NUM_THREADS"] == os.environ["OMP_NUM_THREADS"] == "1"
    exact_control()
    transport()
    limits()
    rss = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    assert rss*(1 if sys.platform == "darwin" else 1024) < 1_500_000_000
    print("Finite controls only, neither process has the Wilson spatial interaction")

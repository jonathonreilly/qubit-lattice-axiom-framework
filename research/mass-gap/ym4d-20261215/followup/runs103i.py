"""Exact finite controls for RU103i. The chain weights are synthetic."""

import itertools as it
import os
import resource
import sys
from collections import Counter
from fractions import Fraction as F


def cycles():
    count = 0
    for b in range(4, 13, 2):
        for x in it.product((0, 1), repeat=b):
            for k in range(b//2+1, b+1):
                flags = [all((x+x)[t:t+k-1]) for t in range(b)]
                expanded = int(all(x)) + sum((1-x[t-1])*flags[t] for t in range(b))
                assert expanded == int(any(flags))
                count += 1
    # k=B/2 gives two runs of k-1 valid transitions.
    x = (1, 1, 1, 0)*2
    assert sum((1-x[t-1])*all((x+x)[t:t+3]) for t in range(8)) == 2
    print("Cyclic majority identities", count, "half-period counterexample count", 2)


def allowed(t, last):
    return ((last+t) % 3, (last+t+1) % 3)[:1+t % 2]


def acceptance(word, h):
    if word[0] == 3:
        return 0
    last = word[0]
    misses = 0
    for t, p in enumerate(word[1:], 1):
        if p in allowed(t, last):
            last = p
        else:
            misses += 1
    return int(misses <= h)


def expand(n, h, update_negative=False):
    out = Counter()

    def visit(w, last, left, sign):
        t = len(w)
        if t == n:
            out[w] += sign
            return
        for p in allowed(t, last):
            visit(w+(p,), p, left, sign)
        if left:
            # Fill each unrestricted place by all possible actual supports.
            for p in range(4):
                visit(w+(p,), last, left-1, sign)
            for p in allowed(t, last):
                visit(w+(p,), p if update_negative else last, left-1, -sign)

    for p in range(3):
        visit((p,), p, h, 1)
    return out


def greedy():
    n, h = 6, 2
    actual = {w: acceptance(w, h) for w in it.product(range(4), repeat=n)}
    assert expand(n, h) == Counter(actual)
    broken = expand(n, h, True)
    differences = sum(broken[w] != v for w, v in actual.items())
    assert differences
    print("Exception words", len(actual), "accepted", sum(actual.values()),
          "errors if negative insertions update", differences)


def weight(i, x):
    # Ordinary 0, good 0 and 1, bad 2 and 3, tested tail 3.
    return (1200+50*(i % 5), 790-50*(i % 5), 9, 1)[x]


def kernel(i, x, y):
    if x == y == 0:
        return 4+i % 5
    return 1+(5*x+3*y+7*i) % 8


def prefixes():
    # Raw weights have common denominators 2000 per site and 8 per edge.
    # Ordinary prefix mass >= 1/2 per site and internal kernels >= 1/2.
    # The one terminal kernel is >= 1/8 regardless of the good boundary.
    count = 0
    highest = F(0)
    p, bad = F(1, 2000), F(10, 2000)
    for n in range(1, 9):
        for reverse in (False, True):
            groups = Counter()
            total = 0
            for w in it.product(range(4), repeat=n):
                a = weight(0, w[0])
                for i in range(1, n):
                    a *= weight(i, w[i])*kernel(i, w[i-1], w[i])
                total += a
                if reverse:
                    w = w[::-1]
                if w[0] == 3:
                    j = next((i for i in range(1, n) if w[i] < 2), n)
                    groups[j] += a
                count += 1
            for j in range(1, n+1):
                assert F(groups[j], total) <= 8*p*4**j*bad**(j-1)
            prob = F(sum(groups.values()), total)
            highest = max(highest, prob)
            assert prob <= 32*p/(1-4*bad) < F(1, 8)
    print("Weighted chain states with both orders", count, "largest tail", highest)
    # If the exceptional mass beats the ordinary cost, a long tilt can pick it.
    # Multiply by 5 per site and 4096 per edge to stay integral.
    a, b = 4, 1
    for _ in range(19):
        a, b = 4*(512*a+b), a+4096*b
    assert 100*b > 99*(a+b)
    print("Larger bad mass control: isolated 1/5, tilted endpoint > 99/100")


if __name__ == "__main__":
    assert os.getpriority(os.PRIO_PROCESS, 0) >= 10
    assert os.environ["OPENBLAS_NUM_THREADS"] == os.environ["OMP_NUM_THREADS"] == "1"
    cycles()
    greedy()
    prefixes()
    rss = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    assert rss*(1 if sys.platform == "darwin" else 1024) < 1_500_000_000

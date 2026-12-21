"""Exact controls for EV122. No Wilson samples or external dependencies."""
from collections import defaultdict
from fractions import Fraction as F
from itertools import product
from math import isqrt, prod


def sqrt_interval(q):
    """Outward rational bounds with width at most 10^-12."""
    scale = 10**12
    j = isqrt(q.numerator * scale**2 // q.denominator)
    lo, hi = F(j, scale), F(j + 1, scale)
    assert lo**2 <= q < hi**2
    return lo, hi


def layers(values, pi):
    """Yield nonempty threshold sets, their masses, and threshold lengths."""
    last = F(0)
    for v in sorted(set(values)):
        if v:
            A = tuple(i for i, t in enumerate(values) if t >= v)
            yield A, sum(pi[i] for i in A), v - last
            last = v


def test(h, r, n):
    assert h % 2 == n % 2 == 0 and 0 < n < h
    xs = list(product((-1, 1), repeat=h))
    N = len(xs)
    whole = tuple(range(N))
    a = r / (1 + r**2)
    heat = 1 + r**(2*h)
    pi = [prod((1+r*r*x[i-1]*x[i])/2 for i in range(h))/heat for x in xs]
    assert sum(pi) == 1
    # Label +. Row j in odd arrays is at 2j+1. Even arrays use 2j.
    f = [1 + a*(x[-1]+x[0]) for x in xs]
    law = {A: p*du for A, p, du in layers(f, pi)}
    strict = 0
    for k in range(1, n+1):
        mass = {A: sum(pi[j] for j in A) for A in law}
        assert sum(law.values()) == 1
        assert law.get(whole, 0) == 1-(2*a)**k
        recovered = [sum(w/mass[A] for A, w in law.items() if i in A)
                     for i in whole]
        assert recovered == f
        if k == n:
            break

        offset = 1 if k % 2 else -1
        K = [[prod((1+a*x[i]*(z[i]+z[(i+offset) % h]))/2 for i in range(h))
              for x in xs] for z in xs]
        assert all(sum(row) == 1 for row in K)
        assert all(sum(pi[i]*K[i][b] for i in whole) == pi[b] for b in whole)
        f = [sum(v*t for v, t in zip(row, f)) for row in K]
        nxt = defaultdict(F)
        for A, w in law.items():
            p = mass[A]
            s = [sum(row[i] for i in A) for row in K]
            intervals = list(layers(s, pi))
            assert sum(q*du for _, q, du in intervals) == p
            for B, q, du in intervals:
                nxt[B] += w*q*du/p

            # Gain from flipping every old spin, a permutation of counting measure.
            # A second witness is the inverse conditional hit on A.
            for G, H in ((F(101,100), F(3,2)), (F(6,5), F(2)), (F(3,2), F(4)), (F(2), F(10))):
                growth = sum(q*du for _, q, du in intervals if q >= G*p)/p
                cap = sum(t*min(v, 1/H) for t, v in zip(pi, s))/p
                flip = sum(t*sum(row[i] for i in A if row[N-1-i] >= H*row[i])
                           for t, row in zip(pi, K))/p
                hit = sum(t*v for t, v in zip(pi, s) if v*H <= 1)/p
                assert growth >= cap-G/H
                assert cap >= max(flip, hit)
                strict += max(flip, hit) > G/H
        law = nxt

    # Outward enclosures prove the direction of the two affinity comparisons.
    upper = sum(w*sqrt_interval(mass[A])[1] for A, w in law.items())
    lower = sum(t*sqrt_interval(v)[0] for t, v in zip(pi, f))
    row_upper = sum(t*sqrt_interval(v)[1] for t, v in zip(pi, f))
    assert upper < lower and row_upper**2*heat < 1
    # Original antipode law of the observed spin conditioned on label +.
    for b in (-1, 1):
        prob = sum(t*v for t, v, x in zip(pi, f, xs) if x[h//2] == b)
        assert prob == (1 + b*r**h)**2/(2*heat)
    # Independently resampling the old skeleton gives full mass at step two,
    # falsely implying 1 <= 1/sqrt(heat).
    assert heat > 1
    print(f"h={h} r={r} n={n} sets={len(law)} full={law[whole]} "
          f"positive_gain_bounds={strict}")
    return strict


if __name__ == "__main__":
    positive = sum(test(4, rate, 2) for rate in (F(1, 2), F(1, 3), F(9, 10)))
    positive += test(6, F(1, 2), 4)
    assert positive > 0

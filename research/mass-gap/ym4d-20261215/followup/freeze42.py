"""Finite checks for BF42, no Wilson sampling."""
from fractions import Fraction as Q
from itertools import product
from math import exp, log, log1p


def entropy(ps):
    return -sum(float(p)*log(float(p)) for p in ps if p)


def chain_word(s, n, lam):
    # X in {-1,1}; B+ at i is positive precisely for X_i >= X_(i+1).
    # An oriented pair comprises the two raw endpoints, read from left to right.
    def step(x, y, k):
        return (1+x*y*lam**k)/2
    prev = {(): {-1: Q(1, 2), 1: Q(1, 2)}}
    for i in range(n):
        left = i*s-i%2
        blocks = {}
        for w, law in prev.items():
            for x, y, z in product([-1, 1], repeat=3):
                bit = 1 if (-1)**i*(y-z) >= 0 else -1
                new = blocks.setdefault(w+(bit,), {-1: Q(0), 1: Q(0)})
                new[z] += law[x]*step(x, y, left if i == 0 else left-last)*step(y, z, 1)
        prev, last = blocks, left + 1
    result = {w: sum(law.values()) for w, law in prev.items()}
    assert sum(result.values()) == 1
    return result


def check(s, n, lam):
    law = chain_word(s, n, lam)
    flip = second = Q(0)
    for i in range(1, n):
        prefixes = {}
        for w, prob in law.items():
            base = prefixes.setdefault(w[:i], [Q(0), Q(0)])
            base[0] += prob
            if w[i] != w[i-1]:
                base[1] += prob
        for z, f in prefixes.values():
            if z:
                flip += f
                second += f*f/z
    flip /= n-1
    second /= n-1
    larger = chain_word(2*s-4, 3, lam)
    q2 = sum(p*((w[0] != w[1])+(w[1] != w[2]))/2 for w, p in larger.items())
    h = entropy(law.values())/(n-1)
    assert q2/2 <= flip-second
    assert float(flip-second) <= float(flip)*(1-exp(-h/float(flip)))+1e-14
    assert float(q2) <= h+1e-14
    return tuple(float(x) for x in (q2/2, flip-second, h))


if __name__ == '__main__':
    for lam in (Q(1, 2), Q(9, 10), Q(99, 100)):
        for s in (5, 9):
            print("oriented chain, lambda, spacing, q2/2, MSE/4, h",
                  lam, s, *("%.8f" % v for v in check(s, 7, lam)))
    for j in (4, 8, 16, 24):
        eta = 2.**(-j)
        q = (1-exp(-eta))/2
        print("j, flip/eta, entropy/eta", j, "%.8f" % (q/eta),
              "%.8f" % (entropy([q, 1-q])/eta))
    assert entropy([1., 0.]) == 0
    # An exact toy with a large short log heat and bounded heat at L/sqrt(A).
    # Rates of D independent binary coordinates are D/L. D = sqrt(L).
    for D in (32, 128, 512):
        L = D**2
        A = 1 + D*log1p(exp(-D/L*log(L)))
        late = D*log1p(exp(-D/A**.5))
        half = D*log1p(exp(-D/2))
        print("D, A, later / half log heat", D,
              *("%.8g" % x for x in (A, late, half)))

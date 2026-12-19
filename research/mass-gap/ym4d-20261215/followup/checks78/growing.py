"""Finite tests for GI78. Binary chains and conditioned scalar path matrices."""

from collections import defaultdict
from fractions import Fraction
from itertools import product
from math import cosh, exp, fsum, log, log1p, sqrt


def close(x, y):
    assert abs(x-y) < 3e-11, (x, y)


def entropy(law, indices):
    marginal = defaultdict(float)
    for x, mass in law.items():
        marginal[tuple(x[i] for i in indices)] += mass
    return -fsum(v*log(v) for v in marginal.values() if v)


def cmi(law, i, k, given=()):
    h = lambda *ids: entropy(law, given+ids)
    return h(i)+h(k)-h(i, k)-h()


def chain_test():
    # Stationary binary chain. Its initial probabilities are asymmetric.
    p = ((0.92, 0.08), (0.21, 0.79))
    mu = (21/29, 8/29)
    for j in (1, 2):
        law = {}
        for x in product(range(2), repeat=7*j+1):
            mass = mu[x[0]]
            for u, v in zip(x, x[1:]):
                mass *= p[u][v]
            law[x] = mass
        close(fsum(law.values()), 1)
        direct = cmi(law, 3*j, 4*j, (0, 7*j))
        a, b, c = (cmi(law, 0, m*j) for m in (1, 4, 7))
        close(direct, a-2*b+c)
        # Appending a shared fair bit to all rows increases every pair
        # information by log(2), invisible to the two-end conditional test.
        augmented = {tuple(2*v+bit for v in x): mass/2
                     for x, mass in law.items() for bit in (0, 1)}
        close(cmi(augmented, 0, j), a+log(2))
        close(cmi(augmented, 3*j, 4*j, (0, 7*j)), direct)
        print(f"GI78 binary j={j} conditional {direct:.10f}, "
              f"undetected pair shift {log(2):.10f}")


def bridge_test():
    largest = 0
    for omega, j in product((0.001, 0.2, 0.43, 1.1), (1, 3, 8, 16)):
        # Sum out all interior rows except the two. Precision at pinned ends
        # enters the diagonal even though the two endpoints are fixed.
        n = 7*j-1
        a, b = 3*j-1, 4*j-1
        q = [[2*cosh(omega) if u == v else -int(abs(u-v) == 1)
              for v in range(n)] for u in range(n)]
        active = set(range(n))
        for u in range(n):
            if u in (a, b):
                continue
            active.remove(u)
            neighbors = [v for v in sorted(active) if q[u][v]]
            for v, w in product(neighbors, repeat=2):
                q[v][w] -= q[v][u]*q[u][w]/q[u][u]
        r = -q[a][b]/sqrt(q[a][a]*q[b][b])
        direct = -0.5*log1p(-r*r)
        result = 0.5*fsum(sign*log1p(-exp(-m*j*omega))
                          for sign, m in ((2, 8), (-1, 2), (-1, 14)))
        largest = max(largest, abs(direct-result))
        close(direct, result)
        # Precision change for exp(t W) relative to standard independent
        # marginals, with joint covariance [[1,r],[r,1]].
        for t in (-0.5, 0.1, 0.5):
            diagonal = (1+t)/(1-r*r)-t
            mixed = -(1+t)*r/(1-r*r)
            relative = (diagonal**2-mixed**2)*(1-r*r)
            close(-0.5*log(relative), -0.5*log1p(-t*t*r*r))
    print(f"GI78 16 bridge eliminations and 48 moments, max log error {largest:.3g}")


def scales():
    good = 2*Fraction(1, 4)+Fraction(1, 7)
    bad = 2*Fraction(1, 2)+Fraction(1, 3)
    assert good == Fraction(9, 14) and bad == Fraction(4, 3)
    assert 1/(1-good) == Fraction(14, 5)
    # A bounded error with adversarial signs at the two larger scales.
    assert 2*abs(Fraction(1, 4))+abs(Fraction(-1, 7)) == good
    print(f"GI78 weighted contraction {good}, geometric sum {1/(1-good)}, "
          f"equal spacing {bad}")


if __name__ == "__main__":
    chain_test()
    bridge_test()
    scales()

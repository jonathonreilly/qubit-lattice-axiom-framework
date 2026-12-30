"""Directly sum conditional tables across a strip of a sign chain.

Test parity with and without a retained layer next to the cut.
The test law is finite and unrelated to any continuum gap assertion.
"""
from collections import defaultdict
from fractions import Fraction as F
from itertools import product
from math import prod


def check(couplings, retained):
    mass = {z: F(1, 2) * prod((1 + t*z[i]*z[i+1])/2
                             for i, t in enumerate(couplings))
            for z in product((-1, 1), repeat=len(couplings)+1)}
    assert sum(mass.values()) == 1 and min(mass.values()) > 0
    pmf, signal, interior = defaultdict(F), defaultdict(F), defaultdict(F)
    error = F()
    for z, p in mass.items():
        key = tuple(z[i] for i in retained)
        pmf[key] += p
        # A nonlinear observable on the two closed sides of (3,6).
        x = (z[1]*z[7] - z[0]*z[2]*z[3]*z[6]/F(2))
        signal[key] += p*x
        interior[key] += p*z[1]*z[5]
        error += p*(1-x)**4

    def flipped(key):
        return tuple(-x if i <= 3 else x for i, x in zip(retained, key, strict=True))

    # Site 5 can see site 3 unless site 4 screens it. With 4 retained
    # the narrower strip (3,4) has no open layers at all.
    odd = all(interior[flipped(k)]/pmf[flipped(k)] == -interior[k]/p
              for k, p in pmf.items())
    assert odd == (4 in retained)
    overlap = residual = F()
    for k, p in pmf.items():
        v = flipped(k)
        assert signal[v]/pmf[v] == -signal[k]/p
        q = (p-pmf[v])/(p+pmf[v])
        overlap += p*(1-q*q)
        residual += p*(1-signal[k]/p)**4
    assert overlap <= residual <= error
    print(f"retained {retained}, {len(mass)} states, {len(pmf)} conditional means, interior odd={odd}")


if __name__ == "__main__":
    for bonds in ([F(3, 4)]*7, [F(1, 2), F(2, 3), F(-3, 4), F(2, 5),
                                  F(1, 3), F(4, 5), F(-2, 3)]):
        for mask in ((3, 6), (0, 3, 6), (0, 3, 4, 6), (1, 3, 6, 7)):
            check(bonds, mask)

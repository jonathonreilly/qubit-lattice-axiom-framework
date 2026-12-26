"""TS204b. Exact synthetic sign-ring checks with no Wilson samples.
The action is x*A+x^2*C with interactions at ranges two and one.
Run with Python 3.
"""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import comb, factorial

degree = 8
indices = [(i, j) for i in range(degree+1)
           for j in range((degree-i)//2+1)]


def log_ring(t):
    # [a^i c^j] log E exp(a A+c C) through i+2j<=degree.
    laws = Counter()
    for spin in product((1, -1), repeat=t):
        A = sum(spin[h]*spin[h-2] for h in range(t))
        C = sum(spin[h]*spin[h-1] for h in range(t))
        laws[A, C] += 1
    moment = {(i, j): F(sum(n*A**i*C**j for (A, C), n in laws.items()),
                        (1 << t)*factorial(i)*factorial(j))
              for i, j in indices}
    assert moment.pop((0, 0)) == 1
    log = Counter()
    power = {(0, 0): F(1)}
    for n in range(1, degree+1):
        next_power = Counter()
        for (i, j), p in power.items():
            for (u, v), q in moment.items():
                if p and q and i+u+2*(j+v) <= degree:
                    next_power[i+u, j+v] += p*q
        power = next_power
        for key, value in power.items():
            log[key] += (-1)**(n-1)*value/n
    return log


def mixed_weight(i, j, Q):
    # Directional derivative (1,2x) of a^i c^j at
    # a=x+w(X-x), c=x^2+w(X^2-x^2). Extract w^Q and integrate
    # 0<=x<=X. Removing X^(i+2j) leaves the integrals in y=x/X.
    result = F(0)
    for scale, s, p, q in ((i, 0, i-1, j), (2*j, 1, i, j-1)):
        if not scale:
            continue
        for u in range(p+1):
            v = Q-u
            if not (0 <= v <= q):
                continue
            k = s+p-u+2*(q-v)
            # integral of y^k (1-y)^u (1-y^2)^v on [0,1]
            weight = sum(F((-1)**(a+b)*comb(u, a)*comb(v, b),
                           k+a+2*b+1)
                         for a in range(u+1) for b in range(v+1))
            result += scale*comb(p, u)*comb(q, v)*weight
    return result


for B in (6, 8):
    a, b = log_ring(B), log_ring(2*B)
    P = {ij: 2*a[ij]-b[ij] for ij in indices}
    assert all(not w for (i, j), w in P.items() if i+j < B//2)
    assert P[B//2, 0] == 4
    for Q in range(B//2+1):
        h, initial, integrated = Counter(), Counter(), Counter()
        for (i, j), p in P.items():
            h[i+2*j] += p
            if i+j <= Q:
                initial[i+2*j] += p
            integrated[i+2*j] += p*mixed_weight(i, j, Q)
        for n in range(degree+1):
            assert h[n] == initial[n]+integrated[n]
        if Q < B//2:
            assert integrated == h and any(integrated.values())
        else:
            assert h[Q]-integrated[Q] == 4

# Sufficient seed for the ratio induction, using exp(y)-1<=2y
# on [0,1/2]. A coarser seed may also work.
r = F(1, 2**120)
d = 90
term = 72*r*(2**(d+1))
assert d*d*term < 1 and term/(1-d*d*term) < F(1, 2)
print("Exact range-two rings B=6,8, weighted degree 8,"
      " mixed cumulants, first wrapping correction and seed bound passed")

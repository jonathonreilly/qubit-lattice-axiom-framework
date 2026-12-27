"""Finite controls for AT221. Python 3, standard library only."""
from fractions import Fraction as F
from itertools import product
from math import comb, exp, log, pi


def lift(mask, p, bits):
    # Truth table of a small pair indicator times an optional majority.
    occupied = [i for i in range(bits) if mask >> i & 1]
    free = [i for i in range(bits) if i not in occupied]
    left, right = free[:2], free[2:4]
    pool = free[4:7]
    assert len(pool) == 3

    def value(x):
        if x & mask != mask:
            return F(0)
        if sum(((x >> i) & (x >> j) & 1) for i, j in zip(left, right)) < p:
            return F(0)
        if len(occupied) % 2 == 0:
            return F(1)
        # Average the majority of the fixed ones with the private fair signs.
        a = sum((x >> i) & 1 for i in pool)
        return sum(F(1 if sum(s) + a > 0 else -1, 2**(3-a))
                   for s in product((-1, 1), repeat=3-a))

    truth = [value(x) for x in range(2**bits)]
    coeff = truth[:]
    for i in range(bits):
        for x in range(2**bits):
            if x >> i & 1:
                coeff[x] -= coeff[x ^ (1 << i)]
    support = [(x, b) for x, b in enumerate(coeff) if b]
    assert all(x.bit_count() % 2 == 0 and x.bit_count() >= 2*p for x, _ in support)
    alpha, lam = F(1, 32), F(8, 9)
    # Uniform two-state reset. Centered component has norm 3/8.
    g2 = F(9, 64)
    assert lam*g2 == F(1, 8)
    d = lam**3 * (1-lam**2)**2
    r = alpha**2*g2*d
    unit = 8*lam*g2
    for x in range(2**bits):
        actual = sum(b*r**p*unit**(s.bit_count()//2-p)
                     for s, b in support if s & x == s)
        assert actual == truth[x]*r**p
    if p == 1:
        assert any(x.bit_count() > 2*p for x, _ in support)
        wrong = sum(b*r**p*(unit/2)**(s.bit_count()//2-p) for s, b in support)
        assert wrong != truth[-1]*r**p


def expansion(n, r):
    # Number of 11 entries is the sufficient statistic for the exact density.
    for a in range(n+1):
        terms = [sum(comb(a,i)*comb(n-a,j-i)*3**i*(-1)**(j-i)
                     for i in range(j+1) if i <= a and j-i <= n-a)
                 for j in range(n+1)]
        val = sum(c*(r/(4+r))**j for j,c in enumerate(terms))
        assert val == (1+r)**a/(1+r/4)**n
        k = n//2
        poly = sum(terms[j]*(r/4)**j*(1+r/4)**(k-j) for j in range(k+1))
        assert poly/(1+r/4)**k == sum(terms[j]*(r/(4+r))**j for j in range(k+1))


def controls():
    for j in (1, 4, 20, 100):
        # Unit positive-centered eigenvector on a rare state.
        p = F(1, 10**j)
        assert (1-p)**2 >= F(1,4)
        lam = F(1,2)
        scale2 = 1/(8*lam*(1-p)**2)
        assert scale2 <= 1 and scale2*(1-p)**2 >= F(1,32)
    for L in (1024, 65536, 2**24, 2**32):
        t = log(L)
        def cost(w):
            return exp(-t*w)*(1-exp(-w))**2
        w = 2*pi*round(L/(2*pi*t))/L
        assert 0.1 < t*t*cost(w) <= 4*exp(-2)
        assert cost(L**-2) <= 1.01*L**-4
        assert exp(-t*L**-2) > .99 and exp(-t) < .002


if __name__ == "__main__":
    for mask, p in product((1, 3), range(3)):
        lift(mask, p, 9)
    for r in (F(0), F(1,1024), F(1,7)):
        expansion(12, r)
    controls()
    print("AT221: parity lifting, normalization and gapped, massless and rare controls passed")

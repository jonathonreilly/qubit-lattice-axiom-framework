"""Finite checks for VT258. Exact arithmetic on comparison models only."""
from fractions import Fraction as Q
from itertools import product
from math import comb


def trace(r, period):
    return 1 + r**period


def pin(r, period):
    return trace(r, period) / 2


def circle_sum(r, period, fixed):
    """Enumerate independent spin values, without a matrix-power formula."""
    total = Q(0)
    for x in product((0, 1), repeat=period):
        if all(x[j] == 0 for j in fixed):
            total += prod((1 + r * (1 if a == b else -1)) / 2
                          for a, b in zip(x, x[1:] + x[:1]))
    return total


def prod(seq):
    z = Q(1)
    for x in seq:
        z *= x
    return z


def check_reflections():
    # Independent periodic two-state Markov lines, one bit per axis per site.
    # A half-cell mark fixes the time bit at the center. For the constrained
    # n-cube the sixteen marks sit on eight distinct time lines in two rows.
    n, H, s, q = 4, 16, 8, 4
    for r in (Q(1, 2), Q(0)):
        x = circle_sum(r, n, (1, 3))
        y = circle_sum(r, n, ())
        assert x == pin(r, n//2)**2 and y == trace(r, n)
        compact = (x/y)**8
        times = tuple(1 + 2*j for j in range(q))
        marked = circle_sum(r, H, times)
        assert marked == pin(r, n//2)**(q-1)*pin(r, H-(q-1)*n//2)
        p = marked / trace(r, H)
        # n^4/(Hs^3)=1/32, so raising (4) to power 32 clears all roots.
        W = y**(4*n**3)
        big = trace(r, H)**(s**3)*trace(r, s)**(3*H*s**2)
        assert compact**32 * W**32 >= big * p**(32*16//q)
        if not r:
            assert compact == p**(16//q)
            assert compact < p**(15//q)  # an omitted reflected test
        # (3) in the same line model. On side Ln the 8 L^3 marked
        # time lines carry 2L pins each. P_infty = 0.
        L = 2
        N = L*n
        k = L**4-(L-1)**4
        t = trace(r, N)
        AN = t**(4*N**3-8*L**3)*pin(r, n//2)**(16*L**4)
        assert AN <= (compact * W)**k


def check_counting():
    for L, b in ((7, 2), (11, 3), (15, 4)):
        V = L**4
        k = sum(comb(4, j)*(L-1)**j for j in range(4))
        assert V - k == (L-1)**4 and b*k <= V
        for excess in product(range(3), repeat=b):
            A = [1+i for i in excess]
            S = sum(A)
            power = sum(x**k for x in A)
            assert power <= b-1 + (S-b+1)**k
            # Exponentiated threshold. Equality on exactly the static list.
            assert S**V >= b**(V-1)*power
            assert (S**V == b**(V-1)*power) == (max(A) == 1)
    # A shared static bit at q=32. Without the pressure correction
    # (4) would require (1/2)^2 >= 1/2. At rho=1 take H=32n, s=2n.
    p = Q(1, 2)
    assert p**2 < p and p**256 >= p**128 * Q(2, 2**256)
    # If k is replaced by the full volume the asymmetric list defeats it.
    assert 4**(7**4) < 2**(7**4-1)*(1+3**(7**4))
    assert 4**16 < 2**15*(1+3**15)
    # e^(-8 pi/sqrt(3)) < 2^-12 and the full lattice sum is bounded
    # by the product of the three two-sided geometric series, less the origin.
    z = Q(1, 2**12)
    assert ((1+z)/(1-z))**3 - 1 < Q(1, 16)


if __name__ == "__main__":
    check_reflections()
    check_counting()
    print("VT258 exact line, pressure, multiplicity and adverse controls passed")

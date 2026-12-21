"""Exact checks for AP138. These are finite algebra controls only."""
from fractions import Fraction as Q
from itertools import product


def ceil_fraction(a):
    return -((-a.numerator)//a.denominator)


def band(s, n):
    assert s >= n
    N = n
    while 2*N <= s:
        N *= 2
    return N


# Use powers of two and non-powers for the seed side. The chosen band must
# serve both original s and the doubled length in the crossed reading.
misaligned = 0
for m in (4, 8, 16, 32):
    s = m**12
    for n in (256, 258, 336, 1026):
        N = band(s, n)
        assert N <= s < 2*N and N//4 >= Q(N, 5)
        assert s >= 2*(s//2) and s//2 >= N//2
        assert 2*N <= 6*N and (N//n * 8*8) <= N//4
        misaligned += (s % n != 0)
assert misaligned > 0
for r in (Q(0), Q(1, 4), Q(999, 1000), Q(1)):
    for N in (8, 12):
        for s in range(N, 2*N):
            for w in range(s//2 + 1):
                assert r**(s-w) <= r**(N//2)
            assert 1-r**s <= 2*(1-r**N)
assert 1-Q(9, 10)**16 > 1-Q(9, 10)**8
print("Nondivisible sides checked:", misaligned, "with period and remaining-arc bounds.")

# A short extension reset. Keep the integer ceiling at every step.
b = Q(1, 2**24)
powered = Q(1, 2**42)
assert powered**4 == b**7
for A, budget in ((16, Q(1, 2**22)), (17, Q(1, 10**7))):
    assert A*A*powered < budget
    assert A**3*powered < b
    # The exponent 3/2 is inadequate for this reset.
    assert A**3 * Q(1, 2**36) >= b
largest = 0
for old in range(8, 520):
    t, N = old, 4*old
    steps = 0
    while t*2**30 > N:
        x = ceil_fraction(Q(7*t, 4))
        assert 4*x >= 7*t and 2*x <= N
        assert Q(x, 2*N) <= Q(15, 16)*Q(t, N)
        t, N, steps = x, 2*N, steps+1
        assert steps < 400
    largest = max(steps, largest)
print("Both time-growth recurrences enter the small aspect, largest iteration count:", largest)

# Relative density bound via the same inside conditional law.
# Without the boundary amplification, small TV alone misses normalized pairs.
for d in (Q(1,8), Q(1,4096), Q(1,10**9)):
    p, q = (d, 1-d), (2*d, 1-2*d)
    tv = sum(abs(x-y) for x,y in zip(p,q))/2
    assert tv == d
    assert q[0]/p[0] == 2
    for a, b0 in product((Q(1,4), Q(1,2), Q(1)), repeat=2):
        for v, w in ((p,q), (q,p)):
            u1 = v[0]*a+v[1]*b0
            u2 = w[0]*a+w[1]*b0
            assert abs(u1/u2-1) <= tv*max(a,b0)/min(a,b0)
print("Boundary conditioning and adverse rare-event density ratio checked.")

# Rational parametrizations of the smaller root of z-z^2=delta/2.
for k in (32, 64, 1024):
    z = Q(1,k)
    delta = 2*z*(1-z)
    assert 0 < delta < Q(1,8)
    assert (1-2*z)**2 == 1-2*delta
    assert (z/2)*(1-z/2) < delta/2
    assert z < 1-z
print("Motion upper-edge root and cutoff corrections checked.")

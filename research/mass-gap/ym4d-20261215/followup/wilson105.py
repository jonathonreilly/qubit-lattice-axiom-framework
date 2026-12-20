"""WR105. Exact finite checks of arithmetic and adverse controls only."""
from fractions import Fraction as Q
from itertools import product
from math import prod


def verify_joint_billing():
    # All three marks fire together with mass 1/64. Use bits, not nats.
    law = [(Q(63, 64), (0, 0, 0)), (Q(1, 64), (5, 5, 5))]
    d, c = 4, 2

    def mean(fn):
        return sum(p * fn(z) for p, z in law)

    for mask in product((0, 1), repeat=3):
        mgf = mean(lambda z: 2 ** sum(a*b for a, b in zip(mask, z)))
        assert mgf <= 2 ** (d + c*sum(mask))
    assert mean(lambda z: 2 ** sum(z)) > prod(
        mean(lambda z: 2 ** z[i]) for i in range(3))
    bill = 0
    for t in range(5):
        def excess(z):
            return sum(max(0, x-t) for x in z)
        expanded = mean(lambda z: prod(Q(2)**(x-t)+1 for x in z))
        assert expanded <= 2**d * (1+Q(2)**(c-t))**3
        mgf = mean(lambda z: 2**excess(z))
        assert mgf <= expanded
        avg = mean(excess)
        assert mgf**avg.denominator >= 2**avg.numerator
        bill += 2*avg - mean(lambda z: sum(x>t for x in z))
    assert bill == mean(lambda z: sum(x*x for x in z))
    print("Joint billing: 8 subsets, 5 thresholds, fourth-moment sum", bill)


def dot(pi, f, g):
    return sum(p*x*y for p, x, y in zip(pi, f, g))


def step(pi, r, f):
    avg = sum(p*x for p, x in zip(pi, f))
    return [r*x + (1-r)*avg for x in f]


def verify_endpoint():
    pi = [Q(1, 5), Q(4, 5)]
    u = [Q(2), Q(1, 2)]
    assert dot(pi, u, u) == 1
    Pu = step(pi, Q(1, 3), u)
    c = dot(pi, u, Pu)
    ratio = [x/c for x in Pu]
    mu = [p*x*y for p, x, y in zip(pi, u, ratio)]
    assert sum(mu) == 1 == dot(pi, u, ratio)
    for m, p, x, y in zip(mu, pi, u, ratio):
        # Twice the endpoint test equals the two log density terms.
        assert y*y == (m/p) * (m/(p*x*x))
    assert mu != [p*x*x for p, x in zip(pi, u)]
    print("Endpoint test: biased stationary row", *mu, "Rayleigh", c)


def verify_lags():
    # P = r I + (1-r) Pi. Rayleigh on nonnegative unit vectors equals
    # r+(1-r)*L1^2, proving the analogue of (6) with the threshold below.
    pi = [Q(1, 100), Q(29, 100), Q(70, 100)]
    r, star = Q(1, 4), Q(1, 2)
    threshold = r + (1-r)*star
    count = 0
    for f in product(range(-2, 3), repeat=3):
        if not any(f):
            continue
        u = list(map(abs, f))
        n2 = dot(pi, u, u)
        n1 = sum(p*x for p, x in zip(pi, u))
        seq, y = [], u
        for _ in range(14):
            seq.append(dot(pi, u, y))
            y = step(pi, r, y)
        signed = f
        for k in range(1, 13):
            signed = step(pi, r, signed)
            assert 0 <= dot(pi, f, signed) <= seq[k]
            assert seq[k]**2 <= seq[k-1]*seq[k+1]
            t = 2*(k//2)
            if seq[k] > threshold**k*n2:
                assert seq[t+1] > threshold*seq[t]
                assert n1**2 > star*seq[t]
            assert seq[k] <= max(threshold**k*n2, n1**2/star)
            count += 1
    # The small-mass term alone fails at lag one. Shared private coins fail
    # even at a large lag on this same row transition.
    p = pi[0]
    assert p+(1-p)*r > p/star
    p = Q(1, 16)
    assert p < max(threshold**9, p/star) < 1
    print("Lag checks:", count, "pairs; omitted term and shared coin fail")


def verify_controls():
    # Compare M=m^2, V=m^4 and d0=m in bits. Physical lag one with
    # a=1/m and transfer eigenvalues tending to e^-1 and 1 after m steps.
    for m in (4, 6, 10):
        p, star, small = Q(2)**(-m), Q(2)**(-m*m), Q(2)**(-m**4)
        assert small < star < p < Q(1, 2)
        ceiling = max(Q(2)**(-m*m), small/star)
        fixed = Q(m, m+1)**m
        slow = Q(m*m, m*m+1)**m
        assert 0 < ceiling < fixed < Q(1, 2) < slow < 1
        for r in (fixed, slow):
            assert small+(1-small)*r > ceiling
            assert p+(1-p)*r <= p/star
    print("Both bit rates fail at volume rarity and pass at sqrt(M) rarity")


def verify_local():
    # Coupled, non-product vacuum B/sqrt(Z), counting reference measures.
    B = [[3, 4], [5, 12]]
    Z = sum(x*x for row in B for x in row)
    assert B[0][0]*B[1][1] != B[1][0]*B[0][1]

    def power(r, n, i, j):
        return (1 + (1 if i == j else -1)*r**n)/2

    a, b = Q(1, 2), Q(3, 5)
    for i, y, j, z in product(range(2), repeat=4):
        split = power(a, 1, i, j)*power(b, 1, y, z)
        raw = Q(B[i][y]*B[j][z], Z)
        assert split/16 <= raw <= 16*split
    g, h = (1, 0), (5, 0)
    pg = Q(25, Z)
    for n in range(1, 9):
        # Test (10) and the localization involving W^n w_n. All slice
        # vectors carry sqrt(Z) and both original pairings carry Z.
        bn = sum(h[i]*h[j]*power(a, n, i, j)
                 for i, j in product(range(2), repeat=2))/Z
        assert pg*pg <= 16**n * bn
        w = [sum(h[i]*power(a, n, i, j)*B[j][y]
                 for i, j in product(range(2), repeat=2))
             for y in range(2)]
        lhs = sum(sum(power(b, n, y, z)*w[z] for z in range(2))**2
                  for y in range(2))
        q = [[sum(power(a, n, i, j)*B[j][z]*power(b, n, z, y)
                  for j, z in product(range(2), repeat=2))
              for y in range(2)] for i in range(2)]
        rhs = pg*Z*sum(g[i]*q[i][y]**2
                       for i, y in product(range(2), repeat=2))
        assert lhs <= rhs <= 16**(2*n)*pg*pg*Z**2
    # A first crossing strictly later than one with a long final wait.
    returns = [Q(1, 64)+Q(63, 64)*Q(1, 4)**n for n in range(81)]
    first = next(n for n in range(1, 81) if returns[n] > Q(1, 2)**n)
    assert first == 6 and returns[-1] <= Q(1, 2)**(first-1)
    assert returns[-1] > Q(1, 2)**79  # paying for all 80 steps fails
    print("Localization: 8 exterior propagations, first crossing", first)


if __name__ == "__main__":
    verify_joint_billing()
    verify_endpoint()
    verify_lags()
    verify_controls()
    verify_local()

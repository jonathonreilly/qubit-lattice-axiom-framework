"""Exact small controls for CP301. Run with Python 3, standard library only."""
from fractions import Fraction as Q
from itertools import product
from math import comb


def scored_law():
    # z(x) = exp(i*pi*x/6), x = +/-1.  All products below have real
    # part in this rational lookup table because the differences are even.
    N, gap = 4, Q(1, 3)
    cosines = [Q(1), Q(1, 2), Q(-1, 2), Q(-1), Q(-1, 2), Q(1, 2)]
    for score in (Q(0), Q(1, 3), Q(1)):
        r = score * (1 - gap)
        law = [(x, y, (1 + x*y*r)/4) for x in (-1, 1) for y in (-1, 1)]
        moment = Q(0)
        for rows in product(law, repeat=N):
            w = Q(1)
            power = 0
            for x, y, p in rows:
                w *= p
                power += (y - x)//2
            moment += w * cosines[power % 6]
        terms = [comb(N, j)*Q(3, 4)**(N-j)*(r/4)**j for j in range(N+1)]
        assert moment == sum(terms) == (1-(1-r)/N)**N
        if score == 1:
            assert terms[1] == Q(3, 4)**3 * (1-gap)
            assert terms[1] != Q(3, 4)**3 * (1-gap)/N
            repeated = sum(p*cosines[(N*(y-x)//2) % 6] for x, y, p in law)
            assert repeated != moment  # reusing the pair
            assert moment == (1-gap/N)**N
        print("four-slot score", score, "moment", moment)


def positive(a, b):
    """Exact sign of a + b sqrt(7), allowing equality."""
    if a >= 0 and b >= 0:
        return True
    if a <= 0 and b <= 0:
        return False
    return a*a >= 7*b*b if a >= 0 else 7*b*b >= a*a


def three_states():
    # Uniform states -1,0,1. Columns of nonconstant eigenfunctions
    # are u and w. The three gaps exercise all three ranges in (1).
    N, eps = 64, Q(1, 4)
    # z = (exp(-i theta),1,exp(i theta)), cos theta = c + d sqrt(7)
    c, d = Q(-1, 2), Q(9, 16)
    assert positive(1-c, -d) and positive(1+c, d)
    assert (1+2*c) == 0 and 7*(2*d/3)**2 == 1-Q(1, N)
    cosdiff = [(Q(1), Q(0)), (c, d), (2*(c*c+7*d*d)-1, 4*c*d)]
    u, w = (-1, 0, 1), (1, -2, 1)
    for gap in (Q(1, 4), Q(3, 5), Q(9, 10)):
        lam = 1-gap
        K = [[Q(1, 3) + lam*u[i]*u[j]/2 + lam*w[i]*w[j]/12
              for j in range(3)] for i in range(3)]
        for i, row in enumerate(K):
            assert min(row) > 0 and sum(row) == 1
            assert sum(x*y for x, y in zip(row, u)) == lam*u[i]
            assert sum(x*y for x, y in zip(row, w)) == lam*w[i]/2
            assert 4*3*row[i] <= N*eps
        # N times the one-slot Dirichlet energy by direct entries.
        a, b = Q(0), Q(0)
        for i, j in product(range(3), repeat=2):
            A, B = cosdiff[abs(i-j)]
            a += N*K[i][j]*(1-A)/3
            b -= N*K[i][j]*B/3
        assert positive(a-gap, b) and positive((1+eps)*gap-a, -b)
        assert b != 0  # a single phase need not attain the exact gap
        print("three-state gap", gap, "calibrated loss", a, "+", b, "* sqrt(7)")


def rare_pair():
    for k in (8, 10, 12, 14):
        E = 2**k
        p, gap, delta = Q(2, E), Q(1, E), Q(1, 8)
        other = (1+4*delta)*gap
        assert (1+delta)*gap < (1-delta)*other
        for h in (gap, other):
            for value in (h, h+(1-h)/p, h+(1-h)/(1-p)):
                assert Q(1, E) <= value <= E
        chi = Q(0)
        for mass in (p, 1-p):
            a, ap = gap*(1-mass), other*(1-mass)
            chi += mass*(a-ap)**2/(ap*(1-ap))
        assert chi <= 64*delta**2*p*gap
        # A square-root list cannot meet the calibrated variance.
        assert 4*p*(1-p) < Q(1, 2**(k//2)) < Q(1, 4)
        assert Q(1, 8*E) <= 4*p*(1-p)
        assert 4*p < Q(1, 4)  # even shared powers fail output balance
        print("rare inverse scale", E, "chi-square", chi)


def injective_reading():
    r = Q(3, 5)
    for n in range(1, 6):
        states = list(product((-1, 1), repeat=n))
        z = {x: sum(Q(v, 3**i) for i, v in enumerate(x)) for x in states}
        assert len(set(z.values())) == 2**n
        weights, affinity = Q(0), Q(0)
        for x, y in product(states, repeat=2):
            w = (z[x] - z[y])**2
            weights += w
            affinity += w*(1-r*r)**sum(a != b for a, b in zip(x, y))
        result = affinity/weights
        assert result == (1-r*r)*(1-r*r/2)**(n-1)
        if n > 1:
            assert result < 1-r*r  # keeping one digit would miss the decay
        print("encoded bits", n, "weighted exchange affinity", result)


if __name__ == "__main__":
    scored_law()
    three_states()
    rare_pair()
    injective_reading()

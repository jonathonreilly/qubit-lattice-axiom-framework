"""Exact finite controls for VE301. Run python3 edge301.py."""
from fractions import Fraction as Q
from itertools import product


def refresh(p, g):
    masses = [p, 1-p]
    K = [[(1-g)*(i == j)+g*masses[j] for j in range(2)] for i in range(2)]
    k = [[x/y for x, y in zip(row, masses)] for row in K]
    E = max(k[i][j]*k[a][b]/(k[i][b]*k[a][j])
            for i, j, a, b in product(range(2), repeat=4))
    assert E == (1-g*p)*(1-g*(1-p))/(g*g*p*(1-p))
    D = (1-p)/p
    assert Q(1, 4) <= D/(E*g*g) <= Q(4, 3)
    assert (1-p)*K[1][0]*D <= g
    assert 1/(4*p*(1-p)) >= E*g*g/4
    q = (g.denominator+g.numerator-1)//g.numerator
    assert Q(1, 25) < q*q*D*(1-g)**q/E < 2
    if g < Q(1, 8):
        assert D > E*g**3  # a third power fails
    # Both a single-row comparison and the stationary flow are charged.
    low = (1-p)*K[1][1]
    change = (1-p)*K[1][0]
    assert K[0][0]*low == E*K[0][1]*change


def spread():
    # A degenerate band. Evaluation norm squared sums over the full multiplicity.
    for n in (3, 7, 13):
        g = Q(1, 9)
        K = [[(1-g)*(i == j)+g/n for j in range(n)] for i in range(n)]
        E = (K[0][0]/K[0][1])**2
        f = [n*(i == 0)-1 for i in range(n)]
        assert sum(f) == 0 and Q(sum(x*x for x in f), n) == n-1
        assert all(sum(x*y for x, y in zip(row, f)) == (1-g)*z
                   for row, z in zip(K, f))
        assert n-1 <= 1600*E*g*g
        assert 1-K[0][0] <= 2*g and sum(row[0] for row in K[1:])/n <= 16*g/(n-1)


if __name__ == "__main__":
    assert __debug__
    for p, g in product([Q(1, 2), Q(1, 37), Q(1, 10**20)],
                        [Q(1, 4), Q(1, 7), Q(1, 101), Q(1, 500)]):
        refresh(p, g)
    spread()
    print("VE301 cross ratio, sharp powers, calibrated costs and band multiplicity passed")

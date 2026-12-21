"""Exact finite inequalities, gluing and adverse controls for raw142.md."""

from collections import defaultdict
from fractions import Fraction as Q
from itertools import product
from math import factorial


def poly(y):
    return 1 + 2*y + 3*y**2 + 4*y**3 + 5*y**4


def tail_certificate():
    """Right endpoints for positive monomials, left for decreasing factors."""
    rho = Q(96, 100)
    slack = Q(4, 75)
    margins = [Q(1), Q(1)]
    for i in range(1200):
        lo, hi = Q(i, 1000), Q(i + 1, 1000)
        if i < 400:
            c = Q(9, 15) + 3/poly(lo)
            v = rho*(1-5*slack)**2 - c*hi**3*(6-5*lo)
            margins[0] = min(margins[0], v)
        else:
            c = Q(9, 21) + 3/poly(lo)
            v = rho*((lo-slack)**2-c/50) - c*hi**5*(6-5*lo)
            margins[1] = min(margins[1], v)
    assert margins[0] > Q(73, 1000) and margins[1] > Q(33, 10000)
    # The cubic 40d^3-6d^2 has its positive local minimum at d=1/10.
    assert 40*Q(1, 10)**3 - 6*Q(1, 10)**2 == -Q(1, 50)
    print("tail certificate, minimum rational margins", *margins)


def crossing_bound():
    a, b = Q(1, 100), Q(1, 10**5)
    top = Q(4, 3)
    assert 4*(1+a)*(1+b)**5 < top**5

    def s5(u):
        return 4*u*(1+a)*(1+b)**4

    assert 5*s5(top) < 27
    assert (Q(".21")-4*top*a)**2 > Q(18, 5)*27*b/Q(4, 100)
    assert Q(".055")**2 > Q(".003") and poly(Q(".945")) > Q("12.5")
    assert Q(9, 15) + 3/Q("12.5") == Q(".84")
    tail = Q(".21")
    for m, h, new_top, new_tail, test in [
            (5, Q(".003"), Q("1.0142"), Q(".091"), None),
            (5, Q(".000244"), Q("1.00404"), Q(".055"), None),
            (5, Q(".000206"), Q("1.00371"), Q(".054"),
             (Q(".000754"), Q(".008295"), 108)),
            (6, Q(".000024"), Q("1.00127"), Q(".045"), None),
            (6, Q(".000022"), Q("1.00122"), Q(".045"),
             (Q(".00051"), Q(".003054"), 316))]:
        b = Q(1, 10**m)
        assert 5*b*s5(top) + 6*tail**5 < h
        assert 15*(new_top-1)**2 > h
        assert new_tail > 4*new_top*a
        assert (new_tail-4*new_top*a)**2 > Q(".84")*h
        top, tail = new_top, new_tail
        if test:
            second, upper, denominator = test
            assert Q(".015")**2 > h and poly(Q(".985")) > 14
            assert (h/14+2*b*s5(top)+2*tail**5+tail**2)/4 < second
            bound = (1+second)*top**2*(1+a**2)-1
            assert bound < upper < Q(1, denominator)
            assert 1 + 11*b < (1+b)**12/(1+Q(1, 4)**12)
            assert (1+a*a)/(1+a)**2 == Q(10001, 10201)
            assert (1+b*b)/(1+b)**2 == Q(10**(2*m)+1, (10**m+1)**2)
            print("orientation upper, exact", bound)

    # Variable estimate with b <= 10^-6 after the last round.
    assert 5*s5(top) < 21 and 4*top < Q("4.01")
    assert Q(".84")*21 == Q("4.2")**2
    assert Q(".84")*6*tail**3 < Q(".022")**2
    assert Q("4.01") < Q(".978")*Q("4.11")
    assert Q("4.2") < Q(".978")*Q("4.31")
    assert Q(21, 15) < Q("1.184")**2
    assert Q(6, 15)*tail < Q(".135")**2
    assert (Q(21, 14)+2*s5(top))/4 < Q("2.5")
    assert (1+(Q(6, 14)+2)*tail**3)/4 < Q(".251")
    assert top**2*(1+a*a) < Q("1.01") and top+1 < Q("2.01")
    v = Q("2.01")*Q(".135") + Q("1.01")*Q(".251")
    assert Q("1.01")+2*v*Q("4.11")**2 < 20
    assert Q("2.01")*Q("1.184") + (2*v*Q("4.31")**2+Q("2.525"))/1000 < 3


def trace_power(k, n):
    states = range(len(k))
    total = 0
    for word in product(states, repeat=n):
        term = 1
        for i in range(n):
            term *= k[word[i-1]][word[i]]
        total += term
    return total


def joined_pairs():
    # K is symmetric with strictly positive entries and eigenvalues.
    k = ((5, 1), (1, 2))
    z = trace_power(k, 2)
    for n in (2, 3, 4, 5):
        law = defaultdict(Q)
        expected = {}
        wrong = 0
        for xy in product(range(2), repeat=2*n):
            x, y = xy[:n], xy[n:]
            direct = crossed = 1
            for i in range(n):
                direct *= k[x[i]][y[i]]
                crossed *= k[x[i-1]][y[i]]
            joint = direct*crossed
            expected[xy] = Q(joint, 2*z**n)
            p = Q(direct**2, z**n)
            accept = p*Q(crossed, direct+crossed)
            law[xy] += accept/2
            law[y+x[-1:]+x[:-1]] += accept/2
            wrong += p*Q(crossed**2, direct**2+crossed**2)
        assert law == expected
        assert 2*sum(law.values()) == Q(trace_power(k, 2*n), z**n)
        assert wrong < sum(law.values())
    # Four magnetic priors must be reweighted before testing equality.
    kernels = [k, ((3, 1), (1, 2)), ((2, 1), (1, 4)), ((4, 1), (1, 1))]
    z1 = [trace_power(t, 2) for t in kernels]
    for j in (2, 5, 6):
        z2 = [trace_power(t, 2*j) for t in kernels]
        p = sum(Q(u, sum(z1))**j * Q(v, 2*u**j)
                for u, v in zip(z1, z2))
        desired = (Q(sum(z2), 4)/Q(sum(z1), 4)**j)
        assert p*2*4**(j-1) == desired
        flat = sum(Q(1, 4)**j * Q(v, 2*u**j)
                   for u, v in zip(z1, z2))
        assert flat != p
    # The score uses independent trials for the product and omits
    # factors exactly for joins with a single input.
    for d in (Q(1, 316), Q(1, 108)):
        for deviation in (Q(-1, 1000), Q(0), Q(1, 1000)):
            g12, g21 = Q(7, 8), Q(9, 10)
            g22 = g12*g21/(1+d+deviation)
            p12, p21, p22 = g12/8, g21/2, g22/32
            assert p12*p21 - 2*(1+d)*p22 == deviation*g22/16
    print("cyclic assignments and four reweighted priors OK")


def adverse():
    alpha, low = Q(29, 25), Q(87, 100)

    def u(j):
        return (alpha**j + 4*low**j)/4

    assert alpha*low > 1
    assert u(1) == alpha and u(6) > u(5) and u(5) < u(4)
    assert alpha**2/u(2)-1 == Q(3, 13)
    # At j=4 the derivative is negative by log alpha <= alpha-1
    # and log low <= low-1. This supports the continuous warning.
    assert alpha**4*(alpha-1) + 4*low**4*(low-1) < 0
    # Hidden state at arbitrarily small stationary mass.
    for m in (100, 10**4):
        w = Q(1, m**4)
        lam = 1-Q(1, m*m)
        p00, p11 = 1-(1-lam)*w, 1-(1-lam)*(1-w)
        assert p00+p11 == 1+lam and (1-p00)*(1-w) == (1-p11)*w
        assert 1-Q(1, m) > Q(1, 100)  # Bernoulli lower on lam^m.
    # Six oscillator modes give 21 two-boson levels. e^(2 pi)<e^7<3^7.
    assert 6*7//2 == 21 and Q(21, 3**7) > Q(1, 108) > Q(1, 316)
    # Massive single level with ME=16, followed by a multiplicity failure.
    assert sum(Q(16**i, factorial(i)) for i in range(18)) > 10**6
    # e < 3 follows from 1/k! <= 2^{1-k} after k=1, strictly for k>=3.
    assert 3**16 * Q(1, 3**16) == 1 > Q(1, 100)
    print("shorter interval, hidden, massless and gapped controls OK")


if __name__ == "__main__":
    tail_certificate()
    crossing_bound()
    joined_pairs()
    adverse()

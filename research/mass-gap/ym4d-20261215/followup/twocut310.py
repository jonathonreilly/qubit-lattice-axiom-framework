"""TC310. Exact scalar certificate and finite controls. No Wilson measurement."""
from fractions import Fraction as F
from itertools import product
from math import comb


def choose(n, i):
    return comb(n, i) if 0 <= i <= n else 0


def certificate(l, r, single=False):
    # Coefficients of [3(1+z)]^16 f((l+rz)/(3(1+z))).
    coeff = [
        11 * (choose(14, j) + choose(14, j-2)
              - 2 * choose(8, j) + (j == 0)) - 26 * choose(14, j-1)
        for j in range(17)
    ]
    if single:
        coeff = [
            19*(choose(14, j) + choose(14, j-2) + (j == 0))
            - 42*(choose(14, j-1) + choose(8, j))
            for j in range(17)
        ]
    return [
        sum(c * 3**(16-j) * sum(
            choose(j, h) * l**(j-h) * r**h * choose(16-j, i-h)
            for h in range(j+1))
            for j, c in enumerate(coeff))
        for i in range(17)
    ]


def difference(x, q, a, y):
    return 12*(1+x*x+q*q)-(1+y)**2-a*a-F(11, 2)*(1+x+q)**2


def collision(*weights):
    return (1+sum(x*x for x in weights))/(1+sum(weights))**2


def score(alpha, rho, d=11):
    return alpha+(alpha-rho)/d


def two_circles(b):
    labels = range(len(b))
    w = sum(b[i][j]**2 for i, j in product(labels, repeat=2))
    actual = alternative = wrong = F(0)
    for i, j, k, l in product(labels, repeat=4):
        direct = b[i][j]*b[k][l]
        r = F(b[i][l]*b[k][j], direct)
        p = F(direct**2, w**2)
        actual += p*2*r/(1+r*r)
        alternative += p*2*r/(1+r)
        wrong += p*2*r*r/(1+r*r)
    b2 = [[sum(b[i][j]*b[j][k] for j in labels)
           for k in labels] for i in labels]
    trace4 = sum(b2[i][j]**2 for i, j in product(labels, repeat=2))
    assert actual == F(trace4, w*w)
    assert alternative == actual  # A second inversion identity.
    assert wrong != actual




def pairings(legs):
    if not legs:
        yield ()
        return
    for k in range(1, len(legs)):
        if legs[0] == legs[k]:
            continue
        for rest in pairings(legs[1:k]+legs[k+1:]):
            yield ((legs[0], legs[k]),)+rest


def wick(times, signed=()):
    # Sum all pairings of labelled legs without using the cycle counts.
    n = len(times)
    value = F(0)
    for edges in pairings(tuple(i for i in range(n) for _ in range(2))):
        components = [{i} for i in range(n)]
        weight = F(1, 6**n)
        for i, j in edges:
            weight /= (times[i]-times[j])**4
            block = set().union(*(s for s in components if i in s or j in s))
            components = [s for s in components if not (s & block)]+[block]
        for block in components:
            degree = len(block)+len(block.intersection(signed))
            weight *= sum(9*sign**degree for sign in (-1, 1))
        value += weight
    return value


def product_check():
    for j in (3, 4, 7, 20):
        d = F(1, j)
        a, b = (1-d)/2, (1+d)/2
        x = F(1, 2)
        l, m = (1-d*d)**-4, (1-d*d/4)**-4
        v = wick((-x, x), (0, 1))
        cross = d**4 * wick((-x, a, b), (0,))
        norm = d**8 * (wick((-b, -a, a, b))-wick((a, b))**2)
        assert v == 1 and cross == 2*m/3
        assert d**4 * wick((-x, a, b)) == 0
        disconnected = d**8*(1+l*l)
        assert norm == F(2, 9)*(1+l)+disconnected+d**8*2*l/9
        assert norm-disconnected > F(4, 9)
        assert norm-4*cross/3+4*v/9 > F(5, 3)*d**4
    assert F(2, 9)*10*(1-F(4, 16)) == F(5, 3)
    print("Separated product controls passed.")


def main():
    product_check()
    for l, r in ((0, 1), (1, 3)):
        c = certificate(l, r)
        s = certificate(l, r, single=True)
        assert max(c) <= 0 and max(s) < 0
        # Reconstruct from the original vertex inequality at 17 points.
        for z in range(17):
            y = F(l+r*z, 3*(1+z))
            a = (1+y)**-7
            expected = 2*(1+y)**14*(3*(1+z))**16*difference(y, a, a, y)
            assert sum(v*z**i for i, v in enumerate(c)) == expected
            single = 40*(1+y*y+a*a)-21*(1+y+a)**2
            assert sum(v*z**i for i, v in enumerate(s)) == (1+y)**14*(3*(1+z))**16*single
        print("TC310 interval", (l, r), "coefficient maxima", max(c), max(s))
    assert F(1, 16)**2 * 2**7 <= 1
    assert F(33, 2)*F(1, 16) > 1
    assert F(11, 2) <= 10
    assert (22-F(13, 11))*F(1, 16) > 1
    assert 22-F(13, 11) >= 14
    # q>1 defeats the naive quadratic bound. The unit cap fixes it.
    q = F(13, 11)
    assert difference(0, q, 1, 0) > 0
    assert 12*(2+(q-1)**2)-2 < F(11, 2)*(1+q)**2
    for weights in product(range(5), repeat=5):
        u = sum(weights)
        assert sum(x*x for x in weights) <= 16*(u//4)+(u%4)**2
    assert score(F(49, 100), F(1, 4)) > F(1, 2)
    two_circles(((3, 1), (1, 2)))
    two_circles(((5, 1, 2), (1, 4, 1), (2, 1, 6)))
    x = F(2, 7)
    a = (1+x)**-7
    assert a+x < 1
    alpha = collision(x, a)
    rho = ((1+x)**2+a*a)/(1+x+a)**2
    assert F(1, 2) < alpha <= rho <= 1
    assert score(alpha, rho) < F(1, 2) < score(alpha, rho, 12)
    assert F(131, 250) < collision(F(1, 3), F(3, 4)**7) < F(21, 40)
    t = F(11, 12)
    half, early = (collision(t**k, t**k) for k in (16, 15))
    assert early < F(1, 2) < score(half, half)
    assert score(collision(1), collision(1)) == F(1, 2)
    # Physical size k^2, energies 2 log 2 and 2 log 2 / k.
    for k in (4, 8, 16):
        gapped, collapsing = F(1, 2)**(k*k), F(1, 2)**k
        assert score(collision(gapped, collapsing), F(1)) > F(1, 2)
        # At a wait of k^2 physical units an initial amplitude 2^-k
        # on the collapsing state outweighs an initial unit gapped amplitude.
        assert F(1, 2)**k * collapsing**2 > gapped**2
    z = F(1, 1024)
    assert 24*z*(1+z)/(1-z)**3+2*z/(1-z) < F(1, 32)
    assert score(F(15, 16), F(1)) > F(1, 2)
    print("Finite checks passed. Wrong read and denominator 12 rejected.")


if __name__ == "__main__":
    main()

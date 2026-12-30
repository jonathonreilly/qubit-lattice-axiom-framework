"""OC288. Run python3 -B -W error orbit288.py."""
from fractions import Fraction as F
from itertools import combinations, permutations, product
from math import factorial


def boundary(k, q, n):
    r = sum(2 * x % n == 0 for x in k)
    p = sum((k[i] - s * k[j]) % n == 0 and q[i] == q[j]
            for i, j in combinations(range(3), 2) for s in (-1, 1))
    return r, p, F(9, 25) + F(2, 25)*r + F(p, 15)


def classes():
    n = 8
    seen = set()
    perm = list(permutations(range(3)))
    signs = list(product((-1, 1), repeat=3))
    for k in product(range(n), repeat=3):
        for q in product((0, 1), repeat=3):
            orbit = {(tuple(s[j]*k[a[j]] % n for j in range(3)),
                      tuple(q[i] for i in a)) for s in signs for a in perm}
            N = len(orbit)
            r, p, d = boundary(k, q, n)
            seen.add((r, p, N))
            assert (N == 1 and d == 1) or (N >= 3 and N*d**4 >= F(3, 4))
    assert seen == {(0, 0, 48), (0, 1, 24), (0, 3, 8),
                    (1, 0, 24), (1, 1, 12), (2, 0, 12), (2, 2, 6),
                    (3, 0, 6), (3, 2, 3), (3, 6, 1)}


def assignments():
    # Period-three example. Direct L has nonconstant eigenvalues 1/3.
    # D has nonconstant eigenvalues 1/2. The posterior comparison
    # must use two independent D^2 labels, *not* a common shift.
    I = range(3)
    D = [F(2, 3), F(1, 6), F(1, 6)]
    DD = [sum(D[i]*D[(j-i) % 3] for i in I) for j in I]
    L = [F(5, 9), F(2, 9), F(2, 9)]
    Z = sum(L[(x-y) % 3]**2 for x,y in product(I, repeat=2))
    assert Z == 1 + F(2, 9)
    z = 1 + 2*F(1, 6)**2
    four = 1 + 2*F(1, 6)**4

    def prob(law, exchange, common=False):
        ans = F(0)
        for x,y,u,v in product(I, repeat=4):
            l = L[(x-y)%3]*L[(u-v)%3]
            y1,y2 = (v,y) if exchange else (y,v)
            for g,h in product(I, repeat=2):
                weight = law[g]*(int(g == h) if common else law[h])
                alt = L[(x-y1-g)%3]*L[(u-y2-h)%3]
                ans += weight*l*l*alt/(l+alt)
        return ans/Z**2

    ps, pd = prob(DD, True), prob(DD, False)
    assert 2*ps == four/Z**2
    assert 2*pd == (z/Z)**2
    P = (8*ps + 5*(1-pd))/13
    assert P == F(5,13)+F(4,13)*(z/Z)**2*(four/z**2-F(5,8))
    assert prob(DD, True, True) != ps
    assert prob(D, True) != ps
    for i in range(1, 101):
        u = F(i, 100)
        mass = 1+u*u if u >= F(1, 2) else u*u
        assert 2*u >= F(4, 5)*mass
        assert 1-2*u/(1+u*u) == (1-u)**2/(1+u*u)
    assert F(17,25) > F(5,8)
    assert (F(1,4)/F(3,4))**2 == F(1,9)
    assert 1-F(9,10)**2/2 < F(25,32)
    print("probability", P)


def controls():
    cut = F(5, 8)
    assert (1+F(3, 2)*F(81, 625))**(-2) > cut
    assert (1+F(3, 2)*F(9, 25))**(-2) < cut
    n = 24
    z = F(3, 2*(n**3-1))
    weighted = []
    first = []
    for k in product(range(n), repeat=3):
        if k == (0,0,0):
            continue
        r, p, d = boundary(k,(0,0,0),n)
        weighted.append(z*d*d)
        first.append(z*(F(9, 25) if r < 3 else F(1) if p == 6 else F(1,2)))

    def purity(x):
        return (1 + sum(t*t for t in x))/(1+sum(x))**2
    assert purity(first) < cut < purity(weighted)
    print("reset", purity(first), purity(weighted))
    x = F(22,7)
    upper = sum(x**i / factorial(i) for i in range(12))
    upper += x**12 / factorial(12) / (1-x/13)
    assert 3*(3+6*F(49,75)**2+12*F(38,75)**2) > upper
    assert (1+F(1,16))/(1+F(1,4))**2 > cut > F(1,2)


if __name__ == "__main__":
    classes()
    assignments()
    controls()
    print("OC288 checks passed")

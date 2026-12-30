"""SH287. Exact checks of shifts, flux, charge choice and discrimination."""
from fractions import Fraction as F
from itertools import combinations, product
from math import factorial

bits = list(product(range(2), repeat=3))
axes = range(3)


def dot(x, y):
    return sum(a*b for a, b in zip(x, y)) % 2


def pfaffian():
    for b, e in product(bits, repeat=2):
        A = [[0]*4 for _ in range(4)]
        for j in axes:
            A[0][1+j] = A[1+j][0] = e[j]
            a, c = sorted(set((1, 2, 3)) - {1+j})
            A[a][c] = A[c][a] = b[j]
        for i, j in product(range(4), repeat=2):
            if i == j:
                continue
            B = [r[:] for r in A]
            for k in range(4):
                B[i][k] ^= B[j][k]
            for k in range(4):
                B[k][i] ^= B[k][j]
            assert dot(B[0][1:], [B[2][3], B[1][3], B[1][2]]) == dot(e, b)
        assert sum((-1)**(dot(b, u)+dot(e, u)) for u in bits) == 8*(e == b)


def bounds():
    x = F(4, 25)
    p = F(657, 841)
    assert (1+2*x*x)/(1+x)**2 == p and 1/p-1 < F(5, 16)
    delta = 4*x
    r = F(84, 100)
    assert (1+delta)*r**3 < 1 and sum(r**i for i in range(4)) > 3
    D = 3*(1-r)
    for cap in (F(98, 1000), F(19, 1000)):
        T = delta + D
        y5 = (T+min(D,1-r))/2
        assert T*y5**3/3 < cap
        D = cap
    assert 2*(1-D)**4 > 1+delta**4
    assert delta+D < F(2, 3)
    assert (delta+D)**2/4 < F(1, 9)
    assert (1+F(1, 9)**2)/(1+F(1, 9))**2 == F(41, 50)
    z = F(22, 7)
    upper = sum(z**i/factorial(i) for i in range(20))
    upper += z**20/factorial(20)/(1-z/21)
    assert 21/upper > 1/p-1 > x
    assert (1+F(1, 8)**2)/(1+F(1, 8))**2 > p
    assert F(1, 2) < p


def shifts():
    # Add a nonconstant coboundary. The primitive strips must still glue.
    n = (4, 8, 4)
    sites = list(product(*(range(k) for k in n)))
    pairs = list(combinations(axes, 2))
    def move(x, j):
        return tuple((x[i]+(i == j)) % n[i] for i in axes)

    def cob(f, x, i, j):
        return f(x, i)^f(x, j)^f(move(x, j), i)^f(move(x, i), j)

    def edge(x, j):
        return (x[(j+2)%3] == 1 and x[j] == 0) ^ (x[1] == j)

    def walk(x, steps, f):
        v = 0
        for i in steps:
            v ^= f(x, i)
            x = move(x, i)
        return x, v

    nontrivial = missed = 0
    for b in bits:
        def face(x, i, j):
            if i == j:
                return 0
            return (b[3-i-j]*(x[i] == n[i]-1)*(x[j] == n[j]-1)) ^ cob(edge, x, i, j)

        def strip(x, j, path):
            return walk(x, path, lambda y, i:face(y, i, j))[1]

        for i in axes:
            period = [i]*n[i]
            row = [0 if k == i else b[3-i-k] for k in axes]
            assert not dot(row, b)
            nontrivial += sum(dot(row, q) for q in bits)
            for x in sites:
                for j in axes:
                    expected = row[j]*(x[j] == n[j]-1)
                    z = walk(x, period, edge)[1] ^ walk(move(x, j), period, edge)[1]
                    assert strip(x, j, period) == expected ^ z
        for h in bits:
            path = [j for j in axes for _ in range(h[j]*n[j]//2)]
            def seam(x, j):
                return strip(x, j, path)
            for x in sites:
                target = walk(x, path, edge)[0]
                for i, j in pairs:
                    diff = face(x, i, j)^face(target, i, j)
                    assert cob(seam, x, i, j) == diff
                    missed += diff
            for j in axes:
                cut = [j]*n[j]
                start = (0, 0, 0)
                torus = walk(start, cut, seam)[1]
                base = start
                for a in path:
                    torus ^= walk(base, cut, lambda x, k: face(x, k, a))[1]
                    base = move(base, a)
                assert not torus
        for i, j in pairs:
            for x, k in product(sites, axes):
                diff = strip(x, k, [i, j])^strip(x, k, [j, i])
                assert diff == face(x, i, j)^face(move(x, k), i, j)
    assert nontrivial and missed  # arbitrary charges or naked shifts can fail
    return nontrivial, missed


if __name__ == "__main__":
    pfaffian()
    bounds()
    print("SH287, nontrivial phases off the selected list and missing seam defects", shifts())

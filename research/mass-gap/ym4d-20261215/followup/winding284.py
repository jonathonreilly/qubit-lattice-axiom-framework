"""FW284. Exact finite first cycles, spectral integrals and adverse controls."""
from fractions import Fraction as F
from itertools import permutations, product
from math import factorial, prod


def det(a):
    n = len(a)
    def term(p):
        inv = sum(i < j and p[i] > p[j] for i in range(n) for j in range(n))
        return (-1)**inv * prod(row[p[i]] for i, row in enumerate(a))
    return sum(term(p) for p in permutations(range(n)))


def layered():
    # Every directed order of two two-vertex layers. Only eight arcs.
    edges = tuple((i, j) for i in range(4) for j in range(4) if i//2 != j//2)
    wind = [0, 0, 0]
    tied = 0
    for order in permutations(edges):
        a = [[0]*4 for _ in range(4)]
        for x, y in order:
            a[x][y] = 1
            j1 = sum(a[i][j]*a[j][i] for i in range(2) for j in (2, 3))
            j2 = sum(a[0][i]*a[i][1]*a[1][j]*a[j][0]
                     for i, j in ((2, 3), (3, 2)))
            if j1+j2 == 0:
                continue
            c = [[sum(a[i][l]*a[l][j] for l in (2, 3)) for j in range(2)]
                 for i in range(2)]
            for z in (-1, 2, 3):
                assert det([[int(i == j)-z*c[i][j] for j in range(2)]
                            for i in range(2)]) == 1-j1*z-j2*z*z
            if j1+j2 == 1:
                j = j1+2*j2
                wind[j] += 1
                singular = det([[int(i == j)+c[i][j] for j in range(2)]
                                for i in range(2)]) % 3 == 0
                assert singular == (j == 2)
            else:
                tied += 1
            break
    assert sum(wind)+tied == factorial(8) and min(wind[1], wind[2], tied) > 0
    print("unique first windings one, two and ties:", wind[1], wind[2], tied)


def polynomial(r):
    a = [F(1)]
    for x in r:
        a = [u-x*v for u, v in zip(a+[0], [0]+a)]
    return a


def integral(a, h):
    return sum(t/(i+h+1) for i, t in enumerate(a))


def laws():
    for r in ([1], [1,1], [1,F(1,9)], [1,F(4,5),F(1,4)], [1]+[F(1,7)]*10):
        z = sum(r)
        p = polynomial(r)
        survive = 1 - z*integral(p, 0)
        assert F(1,6)/z**2 <= survive <= F(1, z)
        if z >= F(10, 9):
            assert survive <= F(113,243)
        c = prod(1-x for x in r[1:])
        for h in (1, 5, 20, 100):
            s = sum(sum(x**j for x in r)*integral(p, j-1) for j in range(1, h+1))
            alt = sum(x**(h+1)*integral(polynomial(r[:i]+r[i+1:]), h)
                      for i, x in enumerate(r))
            assert alt == 1-s
            assert c <= (h+1)*alt <= min(1, c+F(4,h))
    assert 2*sum(F(1,(2*j+1)*3**(2*j+1)) for j in range(3)) > F(9,13)
    assert sum(F(7,10)**j/factorial(j) for j in range(5)) > 2
    print("Spectral survival, hidden level, and mod-three threshold checks passed")


def parity():
    # Sum disjoint even winding events in (2). The unresolved tail at
    # 2H is exact for either one or two unit weights.
    for m in (1, 2):
        h = 500
        val = sum(F(m, 2*j*(2*j+1)) if m == 1 else
                  F(2*m, 2*j*(2*j+1)*(2*j+2)) for j in range(1, h+1))
        tail = F(1, 2*h+1) if m == 1 else F(2, (2*h+1)*(2*h+2))
        if m == 1:
            assert val > F(3, 10)
        else:
            assert val + tail < F(3, 10)
    print("One and two vacuum parity budgets straddle three tenths")


if __name__ == "__main__":
    layered()
    laws()
    parity()

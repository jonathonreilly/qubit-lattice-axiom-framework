"""BC190. Tiny reversible chain and order checks, no Wilson simulation."""
from fractions import Fraction as Q
from itertools import product
from math import log, exp


def mul(a, b):
    return [[sum(x*y for x, y in zip(row, col)) for col in zip(*b)]
            for row in a]


def tr(a):
    return sum(row[i] for i, row in enumerate(a))


def powers(t, h):
    n = len(t)
    out = [[[Q(i == j) for j in range(n)] for i in range(n)]]
    for _ in range(h):
        out.append(mul(out[-1], t))
    return out


def test():
    # Symmetric PD transfer with nonconstant Perron eigenvector (2,1).
    t = [[Q(9, 10), Q(1, 5)], [Q(1, 5), Q(3, 5)]]
    j, a = 7, 2
    k = powers(t, 2*j)
    z = list(map(tr, k))
    pins = list(product(range(2), repeat=2))
    p = {(x, y): k[j][x][y]**2/z[-1] for x, y in pins}
    r = [k[-1][i][i]/z[-1] for i in range(2)]
    d = [k[2*a][i][i]/z[2*a] for i in range(2)]
    h = sum(v*log(k[2*a][x][x]*k[2*a][y][y]/k[j][x][y]**2)/2
            for (x, y), v in p.items())
    mi = sum(v*log(v/(r[x]*r[y])) for (x, y), v in p.items())
    kl = sum(u*log(u/w) for u, w in zip(r, d))
    assert min(mi, kl, h) > 0
    raw = log(z[2*a]) - log(z[-1])/2
    assert abs(h - (raw - mi/2 - kl)) < 2e-15
    assert raw - mi/2 > h + 1e-6
    # Anti-symmetric mark using three rows. Direct path enumeration.
    mark = lambda x, u, y: (y-x)*(1+u)
    ins = [[sum(t[x][u]*t[u][y]*mark(x, u, y) for u in range(2))
            for y in range(2)] for x in range(2)]
    assert ins[0][1] == -ins[1][0] != 0

    def corr(lag):
        return -tr(mul(mul(ins, k[lag-2]), mul(ins, k[2*j-lag-2])))/z[-1]

    for b in range(a+1, j-a):
        m2, reused = Q(0), Q(0)
        for (x, y), prob in p.items():
            m, sq = Q(0), Q(0)
            for mid in product(range(2), repeat=j-1):
                path = (x,) + mid + (y,)
                w = 1/k[j][x][y]
                for i, l in zip(path, path[1:]):
                    w *= t[i][l]
                v = mark(*path[b-1:b+2])
                m += w*v
                sq += w*v*v
            m2 += prob*m*m
            reused += prob*sq
        assert reused > m2 == corr(2*b) >= corr(j) > 0
    # Extra static direct summands multiply heat traces and pin MI.
    for copies in (2, 9):
        k_ext = [[k[j][x][y]*(u == v) for y, v in product(range(2), range(copies))]
                 for x, u in product(range(2), range(copies))]
        p_ext = [[w*w/(copies*z[-1]) for w in row] for row in k_ext]
        r_ext = list(map(sum, p_ext))
        i_ext = sum(w*log(w/(r_ext[x]*r_ext[y]))
                    for x, row in enumerate(p_ext) for y, w in enumerate(row) if w)
        assert abs(i_ext-mi-log(copies)) < 1e-13
        assert abs(raw+log(copies)/2-kl-i_ext/2-h) < 1e-13
    # Haar on a finite group, triangular updates versus a dependency cycle.
    states = list(product(range(5), repeat=2))
    assert len({((x+1) % 5, (y+x) % 5) for x, y in states}) == 25
    assert len({((x+y) % 5, (y+x) % 5) for x, y in states}) == 5
    for eps in (1e-3, 1e-6, 1e-9):
        prob = (1+exp(-eps*j))**2/(2*(1+exp(-eps*2*j)))
        info = log(2)+prob*log(prob)
        if prob < 1:
            info += (1-prob)*log(1-prob)
        cost = log(1+exp(-eps*2*a))-log(1+exp(-eps*2*j))/2-info/2
        assert -1e-14 <= cost <= 10*eps and exp(-eps) > .998
    print("BC190 finite identities passed", float(corr(j)), h, mi, kl)


if __name__ == "__main__":
    test()

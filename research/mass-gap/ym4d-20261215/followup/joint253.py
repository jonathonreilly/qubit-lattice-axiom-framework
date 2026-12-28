"""JH253 finite algebra controls. No Wilson limit or sampling inference."""
from fractions import Fraction as Q
from itertools import product
from math import exp, fsum


def torus_gram(side):
    """Ground the source, solve two discrete Poisson problems and compare flows."""
    vs = list(product(range(side), repeat=3))
    o = vs[0]
    sinks = [(1, 0, 0), (0, 1, 0)]
    edges = []
    for v in vs:
        for axis in range(3):
            w = list(v)
            w[axis] = (w[axis] + 1) % side
            edges.append((v, tuple(w)))
    n = len(vs) - 1
    rows = [[Q(0)] * (n + 2) for _ in range(n)]
    for a, b in edges:
        for x, y in ((a, b), (b, a)):
            if x != o:
                row = rows[vs.index(x) - 1]
                row[vs.index(x) - 1] += 1
                if y != o:
                    row[vs.index(y) - 1] -= 1
    for j, v in enumerate(sinks):
        rows[vs.index(v) - 1][n + j] = Q(-1)
    for i in range(n):
        pivot = rows[i][i]
        assert pivot > 0
        rows[i] = [x/pivot for x in rows[i]]
        for k in range(n):
            if k != i and rows[k][i]:
                c = rows[k][i]
                rows[k] = [x - c*y for x, y in zip(rows[k], rows[i])]
    pots = [{o: Q(0), **dict(zip(vs[1:], (r[n+j] for r in rows)))}
            for j in range(2)]
    gram = [[sum((p[a] - p[b])*(q[a] - q[b]) for a, b in edges)
             for q in pots] for p in pots]
    for i, j in product(range(2), repeat=2):
        assert gram[i][j] == -pots[i][sinks[j]]
    # Independently, translation symmetry and projection rank N-1.
    assert gram[0][0] == gram[1][1] == Q(n, 3*(n+1))
    assert 0 < gram[0][1] < gram[0][0]
    return gram


def doublet():
    # Integer complex entries represent Gaussian integers exactly at this size.
    axes = (((1j, 0), (0, -1j)), ((0, 1), (-1, 0)), ((0, 1j), (1j, 0)))
    basis = list(product(range(2), repeat=2))
    cross = [[sum(g[i][k]*g[j][l] for g in axes)
              for k, l in basis] for i, j in basis]
    # Cross term of K is minus R_12 times this matrix. Compare to the
    # alternating tensor and a basis of symmetric tensors independently.
    for lam, vector in ((3, (0, 1, -1, 0)), (-1, (1, 0, 0, 0)),
                        (-1, (0, 1, 1, 0)), (-1, (0, 0, 0, 1))):
        for i, row in enumerate(cross):
            assert sum(z*x for z, x in zip(row, vector)) == lam*vector[i]
    assert cross[1][2] != 0


def mul(p, q):
    a, b, c, d = p
    x, y, z, w = q
    return (a*x-b*y-c*z-d*w, a*y+b*x+c*w-d*z,
            a*z-b*w+c*x+d*y, a*w+b*z-c*y+d*x)


def inv(q):
    return (q[0], -q[1], -q[2], -q[3])


one = (1, 0, 0, 0)
units = [(Q(3, 5),) + tuple(Q(4, 5)*int(i == j) for j in range(3))
         for i in range(3)]
edges4 = ((0, 1), (1, 2), (0, 3), (3, 2))


def power(q, n):
    out = one
    for _ in range(n):
        out = mul(out, q)
    return out


def frame(row, g):
    return [mul(mul(g[v], x), inv(g[w])) for x, (v, w) in zip(row, edges4)]


def coords(row):
    p, q, r, s = row
    t = [one, p, mul(p, q), r]
    return t, mul(mul(r, s), inv(t[2]))


def increments(rows):
    trees, chords = zip(*(coords(row) for row in rows))
    return list(chords), [[mul(y, inv(x)) for x, y in zip(a, b)]
                          for a, b in zip(trees, trees[1:])]


def gauges():
    rows = [[power(units[(i + t) % 3], t + i + 1) for i in range(4)]
            for t in range(5)]
    c, w = increments(rows)
    for h in units:
        # Simultaneous frame depending on the X tree, at unequal powers.
        x, y = rows[:2]
        tx, cx = coords(x)
        g = [mul(mul(inv(a), power(h, i+1)), a) for i, a in enumerate(tx)]
        xx, yy = frame(x, g), frame(y, g)
        tz, cz = coords(xx)
        assert cz == mul(mul(h, cx), inv(h))
        assert tz == [mul(power(inv(h), i), a) for i, a in enumerate(tx)]
        for i in range(4):
            assert mul(x[i], inv(y[i]))[0] == mul(xx[i], inv(yy[i]))[0]
        for cut, v in product(range(4), range(1, 4)):
            a = coords(rows[cut])[0][v]
            gg = [one]*4
            gg[v] = inv(mul(mul(inv(a), h), a))
            future = rows[:cut+1] + [frame(row, gg) for row in rows[cut+1:]]
            cc, ww = increments(future)
            expected = [list(t) for t in w]
            expected[cut][v] = mul(w[cut][v], h)
            assert cc == c and ww == expected
        for t in range(5):
            a = coords(rows[t])[0][3]
            changed = [list(row) for row in rows]
            changed[t][3] = mul(mul(mul(inv(a), h), a), rows[t][3])
            cc, ww = increments(changed)
            assert ww == w and cc == c[:t] + [mul(h, c[t])] + c[t+1:]


def signs():
    # Exhaust orthogonal expansion of a sign-dependent tilt on 3 fair signs.
    values = list(product((-1, 1), repeat=3))
    chi = lambda s, k: (-1)**sum(s[i] < 0 and k & (1 << i) != 0 for i in range(3))
    f = {s: (2 + s[0]*s[1], 4*s[2] - s[1] + 2*s[0]*s[1]*s[2]) for s in values}
    rows = [[sum(Q(chi(s, k)*f[s][x], 8) for s in values) for x in (0, 1)]
            for k in range(8)]
    for x in (0, 1):
        assert sum(z[x]**2 for z in rows) == sum(Q(f[s][x]**2, 8) for s in values)
    # A finite illustration of normalized retention with and without a tower.
    def remaining(t, tower):
        return fsum(4.0**(-j)*exp(-2*t/(j if tower else 1)) for j in range(1, 101))
    assert remaining(301, True) / remaining(300, True) > 0.89
    assert remaining(301, False) / remaining(300, False) < 0.14


if __name__ == "__main__":
    print("side-three grounded flow Gram", torus_gram(3))
    doublet()
    gauges()
    signs()
    print("JH253 finite flow, charge, frame, mixed-gap and sign controls passed")


# JH253 §7 additional controls. Work on the infinite lattice with compact data.
def finite_walk_check():
    from collections import defaultdict

    def add(x, y):
        return tuple(a+b for a, b in zip(x, y))

    ds = [tuple(int(i == j) for i in range(3)) for j in range(3)]
    back = [tuple(-z for z in d) for d in ds]

    def lazy(x):
        out = defaultdict(Q)
        for v, q in x.items():
            out[v] += q/2
            for d in ds+back:
                out[add(v, d)] += q/12
        return out

    def div(x):
        out = defaultdict(Q)
        for j, part in enumerate(x):
            for v, q in part.items():
                out[v] += q
                out[add(v, ds[j])] -= q
        return {v: q for v, q in out.items() if q}

    for walk in ((0,), (0, 1, 2, 1), (2, 0, 0)):
        current = [defaultdict(Q) for _ in ds]
        v = (0, 0, 0)
        for axis in walk:
            current[axis][v] += 1
            v = add(v, ds[axis])
        b = div(current)
        a = b
        phi = defaultdict(Q)
        for j in range(1, 6):
            for v, q in a.items():
                phi[v] += q/12
            a = lazy(a)
            current = [lazy(x) for x in current]
            lifted = [x.copy() for x in current]
            for v, q in phi.items():
                for i in range(3):
                    lifted[i][v] += q
                    lifted[i][add(v, back[i])] -= q
            assert div(lifted) == b
            assert sum(abs(q) for x in lifted for q in x.values()) <= len(walk)+j

    # At the scale n=beta^(1/2400) only exponents are compared.
    assert -20 + 13 < -Q(3, 4)
    assert -Q(3, 8) + Q(3, 48) < -Q(1, 4)
    assert Q(2*8, 48) > Q(1, 4)
    assert Q(2400, 10000) < Q(1, 4)
    assert 40 + Q(2400, 10000) < Q(2400, 29)


if __name__ == "__main__":
    finite_walk_check()
    print("JH253 finite walk recovery and exponent controls passed")

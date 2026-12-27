"""GM219. Exact checks on the finite differences and the two spatial projections."""
from fractions import Fraction as Q
from itertools import combinations, product


def dot(a, b):
    return sum(x*y for x, y in zip(a, b))


def wedge_rows(z):
    return [[z[i]*(k == j)-z[j]*(k == i) for k in range(3)]
            for i, j in combinations(range(3), 2)]


def projections():
    # All nonzero Fourier modes of the two-site-per-axis torus.
    for magnetic in [False, True]:
        h = [[Q(0) for _ in range(3)] for _ in range(3)]
        for z in product((0, -2), repeat=3):
            d = dot(z, z)
            if not d:
                continue
            rows = wedge_rows(z) if magnetic else [[x] for x in z]
            p = [[Q(dot(a, b), d) for b in rows] for a in rows]
            assert [[dot(a, b) for b in p] for a in p] == p
            for i, j in product(range(3), repeat=2):
                h[i][j] += p[i][j]/8
        assert all(h[i][i] == Q(7, 12 if magnetic else 24) for i in range(3))
        assert h[0][1] != 0
        print("Spatial projection", "B" if magnetic else "E", *h[0])


def hessian():
    # A nonconstant spatial Fourier mode and a periodic speed profile.
    z = (0, -2, -2)
    a, b = (1, -4, 2), (3, 1, -2)
    u, v = (3, 2, -4, 1, 5), (2, 0, 1, 4, -5)
    n = len(u)

    def energy(f):
        # Direct sum of squared spatial and temporal curl components.
        return sum(sum(dot(row, w)**2 for row in wedge_rows(z))
                   + sum((s-t)**2 for s, t in zip(w, f[i-1]))
                   for i, w in enumerate(f))

    j = sum(dot(row, a)*dot(row, b) for row in wedge_rows(z))
    for w in [v, (1,)*n]:
        x = [[c*s for c in a] for s in u]
        y = [[c*s for c in b] for s in w]
        xy = [[p+q for p, q in zip(r, s)] for r, s in zip(x, y)]
        direct = Q(energy(xy)-energy(x)-energy(y), 2)
        same = dot(u, w)*(j+2*dot(a, b))
        adj = dot(a, b)*sum(u[i]*(w[i-1]+w[(i+1) % n]) for i in range(n))
        assert direct == same-adj
        assert direct != same
        assert (direct == j*dot(u, w)) == (w == (1,)*n)
    print("Spatial action Hessian agrees, dropping adjacent terms fails")


if __name__ == "__main__":
    projections()
    hessian()

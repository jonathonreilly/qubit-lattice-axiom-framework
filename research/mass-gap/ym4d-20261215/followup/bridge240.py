"""Exact finite controls for PB240. Run with Python 3 and no dependencies."""
from fractions import Fraction as Q
from itertools import product

ONE = (1, 0, 0, 0)
I, J, K = ((0, 1, 0, 0), (0, 0, 1, 0), (0, 0, 0, 1))
U = (Q(3, 5), Q(4, 5), 0, 0)
V = (0, 0, Q(5, 13), Q(12, 13))


def mul(q, r):
    a, b, c, d = q
    x, y, z, t = r
    return (a*x-b*y-c*z-d*t, a*y+b*x+c*t-d*z,
            a*z-b*t+c*x+d*y, a*t+b*z-c*y+d*x)


def star(q):
    a, b, c, d = q
    return (a, -b, -c, -d)


def dot(q, r):
    return sum(x*y for x, y in zip(q, r))


def sub(q, r):
    return tuple(x-y for x, y in zip(q, r))


def twist():
    # Realize a noncommuting sequence of exact six-link stars. Each pair
    # has one fixed reference, four terms q and one -1, hence sum 4q.
    g = [U, V, J, ONE]
    u = [ONE, I, J, K, V, U]
    r = bad = ONE
    detected = False
    for a, b, q in zip(g, g[1:], (I, U, V)):
        v = [ONE] + [mul(q, x) for x in u[1:5]] + [tuple(-t for t in u[-1])]
        left = [mul(a, x) for x in u]
        right = [mul(b, y) for y in v]
        original = sum(dot(star(x), star(y)) if j % 2 else dot(x, y)
                       for j, (x, y) in enumerate(zip(left, right)))
        assert original == 4 * dot(mul(a, r), mul(b, mul(q, r)))
        detected |= original != 4 * dot(mul(a, bad), mul(b, mul(bad, q)))
        r, bad, u = mul(q, r), mul(bad, q), v
    assert detected


def certificate():
    # Antipodal ends with two interior spins, couplings 6,5,6.
    a = U
    b = (-U[0], U[1], 0, 0)
    minus = (-1, 0, 0, 0)

    def energy(x, y):
        return -6*dot(ONE, x) - 5*dot(x, y) - 6*dot(y, minus)

    assert 6*dot(a, ONE)+5*dot(a, b) == 5*dot(a, b)+6*dot(b, minus) == 5
    trials = [ONE, minus, I, J, K, a, b, V, star(a), star(b)]
    signs = set()
    for x, y in product(trials, repeat=2):
        h = sub(sub(x, a), sub(y, b))
        assert energy(x, y)-energy(a, b) == Q(5, 2)*dot(h, h)
        if energy(x, y) == energy(a, b):
            signs.add(x[1])
    assert signs == {Q(-4, 5), Q(4, 5)}
    # A six-bond winding by pi/3 is a strict local minimum within S^1:
    # its angular Hessian is half the Dirichlet second difference.
    # In a transverse direction constant on the interior it is unstable.
    assert 5 * (2*Q(1, 2)) - 2*4 < 0 < 2*Q(1, 2)


def hybrid():
    # Exact inhomogeneous two-point path. This tests only the hybrid
    # identity, whose derivation does not need a sphere or homogeneity.
    n, d, k = 7, 3, 2
    paths = [(0,) + x + (1,) for x in product(range(2), repeat=n-1)]

    def weight(x, a, b):
        w = 1
        for i in range(a, b):
            w *= 2+i+3*x[i] if x[i] == x[i+1] else 1+x[i]
        return w

    mu = {x: Q(weight(x, 0, n)) for x in paths}
    total = sum(mu.values())
    mu = {x: value/total for x, value in mu.items()}
    prefix = {x[:k+1]: weight(x, 0, k) for x in paths}
    suffix = {x[k+d:]: weight(x, k+d, n) for x in paths}
    mass = {}
    for x in paths:
        pair = (x[:k+1], x[k+d:])
        mass[pair] = mass.get(pair, 0) + mu[x]
    kernels = {}
    for a, b in mass:
        kernels[a, b] = sum(weight(a+h+b, k, k+d)
                            for h in product(range(2), repeat=d-1))
    ratio = Q(max(kernels.values()), min(kernels.values()))
    avg = Q(total, sum(prefix.values())*sum(suffix.values()))
    wrong, normalization = 0, 0
    for (a, b), value in mass.items():
        joint = sum(mass[a, v] for v in suffix)*sum(mass[u, b] for u in prefix)
        ca = Q(sum(kernels[a, v]*suffix[v] for v in suffix), sum(suffix.values()))
        cb = Q(sum(kernels[u, b]*prefix[u] for u in prefix), sum(prefix.values()))
        assert joint/value == ca*cb/(avg*kernels[a, b]) <= ratio**2
        wrong += value*ca*cb/kernels[a, b]
        normalization += joint
    assert normalization == 1 != wrong


def costs():
    for n in range(2, 28):
        w = [i*(n-i) for i in range(1, n)]
        for d in range(1, n):
            t = [min(w[k:k+d]) for k in range(n-d)]
            assert sum(Q(1, v) for v in t) <= 2*sum(Q(1, v) for v in w)
            for i, v in enumerate(w):
                assert sum(x for k, x in enumerate(t) if k <= i < k+d) <= d*v
    # P projects to the first coordinate. B = [[2,1],[1,2]].
    # Exact inverse diagonal from solving B u=e_1, vs compressed inverse.
    x, y = Q(2, 3), Q(-1, 3)
    assert (2*x+y, x+2*y) == (1, 0)
    assert Q(1, 2) < x <= 1 <= x+x
    q = Q(1, 1000)
    sign = {(a, b): (1-q)/2 if a == b else q/2 for a, b in product((-1, 1), repeat=2)}
    residual = sum(p*(a-(1-2*q)*b)**2 for (a, b), p in sign.items())
    assert residual == 4*q*(1-q) < Q(1, 100)


if __name__ == "__main__":
    twist()
    certificate()
    hybrid()
    costs()
    print("PB240 exact checks: star, singular Hessian, hybrid, weights, projections")

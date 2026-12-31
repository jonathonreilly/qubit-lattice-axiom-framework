"""Exact finite controls for LS319. No Wilson path integral is evaluated."""
from fractions import Fraction as Q
from itertools import product


def prediction():
    # Positive reversible, nonproduct row law, laziness plus independent refresh.
    row = tuple(product((0, 1), repeat=2))
    pi = dict(zip(row, [Q(n, 12) for n in (5, 1, 1, 5)]))
    p = {(x, y): (Q(x == y) + pi[y]) / 2 for x, y in product(row, repeat=2)}
    f = {x: 2 * x[1] - 1 for x in row}
    assert sum(pi[x] * f[x] for x in row) == 0
    assert sum(pi[x] * f[x]**2 for x in row) == 1
    b = {}
    for d in (0, 1):
        mass = sum(pi[y] for y in row if y[0] == d)
        b[d] = sum(pi[x] * p[x, y] * f[x] for x, y in p if y[0] == d) / mass
    norm = sum(pi[y] * b[y[0]]**2 for y in row)
    assert 0 < norm < 1

    def joint(t):
        x, u, x2, y, v, y2 = t
        return pi[x] * p[x, u] * p[u, x2] * pi[y] * p[y, v] * p[v, y2]

    def flip(t):
        x, u, x2, y, v, y2 = t
        return x, (v[0], u[1]), x2, y, (u[0], v[1]), y2

    total = tilt = energy = reverse = lower = wrong = 0
    for t in product(row, repeat=6):
        x, u, _, y, v, _ = t
        assert flip(flip(t)) == t
        a, z = f[x] - f[y], b[u[0]] - b[v[0]]
        prob = joint(t)
        q = joint(flip(t)) / prob
        total += prob
        tilt += prob * Q(a*a, 2) * q
        energy += prob * (a-z)**2
        reverse += prob * q * (a+z)**2
        lower += prob * 2 * a*a * q/(1+q)
        wrong += prob * (a+z)**2
    assert total == tilt == 1
    assert energy == reverse == 2 * (1-norm)
    assert energy >= lower > 0
    assert wrong != energy  # drop the density ratio
    return norm, energy, lower


def mul(x, y):
    # Integer multiplication of unit quaternions.
    a, b, c, d = x
    e, f, g, h = y
    return (a*e-b*f-c*g-d*h, a*f+b*e+c*h-d*g,
            a*g+c*e+d*f-b*h, a*h+d*e+b*g-c*f)


def relative(g, u, h):
    return mul(mul(g, u), (h[0], -h[1], -h[2], -h[3]))


def join():
    # Two independent join gauges. Exchange the vertices at both ends of
    # the internal edge. Verify exact agreement even off the center group.
    group = tuple(tuple(s * int(i == j) for i in range(4))
                  for j in range(4) for s in (-1, 1))
    assert mul(group[3], group[5]) != mul(group[5], group[3])
    wrong = False
    for i, j, l in product(range(8), repeat=3):
        x, y = group[i], group[(3*i+1) % 8]
        g, h = group[j], group[l]
        a, b = group[(j+3) % 8], group[(l+5) % 8]
        left = (x, g, h, y, a, b)
        def restrict(t):
            u, ga, gb, v, ha, hb = t
            return relative(ga, u, gb), relative(ha, v, hb)
        def exchange(t):
            return t[3:] + t[:3]
        assert exchange(exchange(left)) == left
        assert restrict(exchange(left)) == restrict(left)[::-1]
        wrong |= relative(a, y, h) != relative(a, y, b)
    assert wrong  # omitting the second vertex fails


def sweep():
    # Exact marginal identity and path inequality for a nonproduct law.
    n = 4
    rows = tuple(product((0, 1), repeat=n))
    pi = {x: Q(3**sum(x) + 3**(n-sum(x)), 2*4**n) for x in rows}
    assert sum(pi.values()) == 1
    f = {x: 2*x[0] - 1 for x in rows}
    sums = [dict.fromkeys(rows, 0) for _ in range(n)]
    wrong = dict.fromkeys(rows, 0)
    lhs = rhs = 0
    for x, y in product(rows, repeat=2):
        prob = pi[x] * pi[y]
        h = [x[:j]+y[j:] for j in range(n+1)]
        weights = []
        for j, z in enumerate(h[:-1]):
            l = sum(pi[t] for t in rows if t[:j] == z[:j])
            r = sum(pi[t] for t in rows if t[j:] == z[j:])
            a = pi[z]/(l*r)
            weights.append(a)
            sums[j][z] += prob*a
            if j == n//2:
                wrong[z] += prob/a
        cost = sum(a*(f[h[j]]-f[h[j+1]])**2 for j, a in enumerate(weights))
        cut = min(weights) * (f[x]-f[y])**2
        assert n*cost >= cut
        lhs += prob * cost
        rhs += prob * cut
    assert all(d == pi for d in sums)
    assert wrong != pi  # inverse reweighting
    assert n*lhs >= rhs > 0

    # Exact likelihood at the two opposite modal counts of n/2 letters.
    for n in (8, 16, 32, 64, 128):
        def density(size, ones):
            return Q(3**ones + 3**(size-ones), 2*4**size)
        ratio = density(n//2, 3*n//8)*density(n//2, n//8)/density(n, n//2)
        a = 3**(n//4)
        assert ratio == Q((a+1)**2, 4*a)
        assert Q(a, 4) < ratio <= a
    return lhs, rhs


if __name__ == "__main__":
    join()
    print("projected norm squared, error, lower", *prediction())
    print("sweep energy, minimum-weight endpoint term", *sweep())

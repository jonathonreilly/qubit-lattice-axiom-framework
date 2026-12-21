"""ST138 finite proof diagnostics, runnable with python3 -I. No sampling."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product


def mul(x, y):
    a, b, c, d = x
    p, q, r, s = y
    return (a*p-b*q-c*r-d*s, a*q+b*p+c*s-d*r,
            a*r-b*s+c*p+d*q, a*s+b*r-c*q+d*p)


def star(x):
    return (x[0], -x[1], -x[2], -x[3])


one = (1, 0, 0, 0)


def power(x, n):
    y = one
    for _ in range(n):
        y = mul(y, x)
    return y


def face(x, y):
    return mul(mul(x, y), mul(star(x), star(y)))


def chord2(q):
    return sum((x-y)**2 for x, y in zip(q, one))


def row(h, weight):
    t = Q(weight, 2*h)
    c, s = (1-t*t)/(1+t*t), 2*t/(1+t*t)
    return (c, s, 0, 0), (c, 0, s, 0)


def geometry():
    for h in (1, 2, 3, 5, 8, 13):
        x, y = row(h, 1)
        assert mul(star(x), x) == one
        a, b = power(x, h), power(y, h)
        loop = face(a, b)
        assert chord2(loop) == 4*a[1]**4 > 1
        assert chord2(face(x, y)) == 4*x[1]**4 <= Q(4, h**4)
        assert chord2(face(a, a)) == 0  # commuting replacement fails
        # Evaluate an explicit rational path. The weights interpolate tan(theta/2).
        total = 0
        for k in range(h):
            u, v = row(h, Q(h-k-1, h))
            a, b = power(x, h), power(y, h)
            old = face(a, b)
            new = face(power(u, h), power(v, h))
            temporal = chord2(mul(star(x), u)) + chord2(mul(star(y), v))
            spatial = chord2(face(x, y))
            assert chord2(old) <= h**4 * spatial
            assert sum((p-q)**2 for p, q in zip(old, new)) <= 8*h*h*temporal
            total += (spatial+temporal)/2
            x, y = u, v
        assert x == y == one and Q(1, 64) <= h**3*total <= 3
        # Area and perimeter incidence with actual periodic wrapping.
        n = 4*h
        bases = product(range(n), repeat=2)
        area, rim = Counter(), Counter()
        for i, j in bases:
            for k in range(h):
                for ell in range(h):
                    area[(i+k) % n, (j+ell) % n] += 1
                for w in (0, h):
                    rim[0, (i+k) % n, (j+w) % n] += 1
                    rim[1, (i+w) % n, (j+k) % n] += 1
        assert len(area) == n*n and set(area.values()) == {h*h}
        assert len(rim) == 2*n*n and set(rim.values()) == {2*h}


def paths():
    # Coordinate factorization of the rounding map in (5).
    for n in (67, 96, 131):
        for m in (n-1, n, n+1):
            for i in range(max(n, m)+1):
                locations = Counter()
                for z in range(-n//32, n//32+1):
                    a = min(i, n)*z//n
                    b = 1+min(i, m)*(z-1)//m
                    assert abs(a-b) <= 3
                    assert abs(a-min(i+1, n)*z//n) <= 1
                    locations[a] += 1
                assert max(locations.values())*(i+1) <= 4*n
    # In a flat field the Gaussian discrepancy is four times the squared
    # weight difference. The two tents are translates and have equal norm.
    for r in (64, 96, 128):
        points = list(product(range(-5, 7), repeat=3))

        def tent(z, shift):
            return max(0, r-32*max(abs(z[0]-shift), abs(z[1]), abs(z[2])))

        norm = sum(tent(z, 0)**2 for z in points)
        cov = Q(sum(tent(z, 0)*tent(z, 1) for z in points), norm)
        shared = Q(4*sum((tent(z, 0)-tent(z, 1))**2 for z in points), norm)
        assert shared == 8*(1-cov) < 8  # independent sources give 8


def schedules():
    lost_support = False
    for h in (1, 3, 7, 16):
        for a, b in product((Q(1, 64), Q(1, 7), Q(1, 2), Q(2, 3), Q(1)), repeat=2):
            if a < b:
                continue

            def schedule(t):
                return [max(0, 1-Q(k, h)/t)**4 for k in range(h+1)]

            f, g = schedule(a), schedule(b)
            assert f[0] == 1 and f[-1] == 0
            assert sum((x-y)**2 for x, y in zip(f, f[1:])) <= 4/(h*a)
            assert sum(x > 0 for x in f[1:]) <= h*a
            assert max(abs(x-y) for x, y in zip(f, g)) <= 4*(a-b)/a
            lost_support |= sum(x > 0 for x in schedule(1)[1:]) > h*a
    assert lost_support


def perron():
    # Positive symmetric two-state toy on counting measure. The top vector
    # (1,2) is found directly from the two row equations. Work before
    # normalizing it, to expose the effect of omitting the squared norm.
    t = [[2, 2], [2, 5]]
    v = [1, 2]
    w = [sum(a*b for a, b in zip(row, v)) for row in t]
    rho = Q(w[0], v[0])
    assert w[1] == rho*v[1]
    norm = sum(x*x for x in v)
    pi = [Q(x*x, norm) for x in v]
    p = [[norm*t[i][j]/(rho*v[i]*v[j]) for j in range(2)] for i in range(2)]
    for row in p:
        assert sum(a*b for a, b in zip(row, pi)) == 1
        assert sum(a*b/norm for a, b in zip(row, pi)) != 1
    f = [2, Q(-1, 2)]
    assert sum(x*x*a for x, a in zip(f, pi)) == 1
    lam = sum(p[0][j]*pi[j]*f[j] for j in range(2))/f[0]
    energy = sum(pi[i]*pi[j]*p[i][j]*(f[i]-f[j])**2/2
                 for i, j in product(range(2), repeat=2))
    assert energy == 1-lam >= min(map(min, p))
    for m in (4, 9, 16):
        a = Q(1, 2**m)
        weights, sign = (a, 1-a), (1-a, -a)
        for step in (m, m*m):
            lam = 1-Q(1, step)
            transition = [[lam*(i == j)+(1-lam)*weights[j] for j in range(2)]
                          for i in range(2)]
            for wait in (0, m*m):
                z = [x*lam**wait for x in sign]
                y = list(z)
                for _ in range(m):
                    y = [sum(k*x for k, x in zip(row, y)) for row in transition]
                den = sum(w*x*x for w, x in zip(weights, z))
                corr = sum(w*x*t for w, x, t in zip(weights, z, y))/den
                assert corr == lam**m
                assert (corr < Q(1, 2)) == (step == m)
                assert den > 0 and corr < 1  # duplicating a record would give 1


if __name__ == "__main__":
    geometry()
    paths()
    schedules()
    perron()
    print("ST138 finite controls passed")

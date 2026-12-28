"""AC254. Finite proof diagnostics using the Python standard library."""
from fractions import Fraction as Q
from itertools import combinations, product
from math import erfc, exp, expm1, isclose, log, pi, sqrt
from random import Random


def frame():
    n = 5

    def step(x, i):
        return x[:i] + ((x[i]+1) % n,) + x[i+1:]

    pairs, faces, touched = {}, {}, {}
    for x in product(range(n), repeat=4):
        for i, j in combinations(range(4), 2):
            f = x, i, j
            pairs[f] = ((x, i), (step(x, j), i))
            faces[f] = pairs[f] + ((x, j), (step(x, i), j))
            for e in faces[f]:
                touched.setdefault(e, set()).add(f)
    claims = {f: set.union(*(touched[e] for e in p)) for f, p in pairs.items()}
    owners = {q: set() for q in faces}
    for f in claims:
        assert len(claims[f]) == 11
        for q in claims[f]:
            owners[q].add(f)
    graph = {f: set.union(*(owners[q] for q in c)) for f, c in claims.items()}
    # Six orthonormal rows, one per orientation. Fix just one priority order.
    order = list(faces)
    Random(76511).shuffle(order)
    index = {x: i for i, x in enumerate(order)}
    chosen = {f for f in faces if index[f] == min(map(index.get, graph[f]))}
    assert all(len(o & chosen) <= 1 for o in owners.values())
    assert any(len(o) > 1 for o in owners.values())  # no thinning fails
    k = list(combinations(range(4), 2))
    counts = [sum(f[1:] == v for f in chosen) for v in k]
    assert min(counts) > 0
    assert sum(counts) == len(chosen)
    print("frame diagonal numerators over", n**4, counts)


def solve(rows):
    a = [list(row) for row in rows]
    for i in range(len(a)):
        h = next(j for j in range(i, len(a)) if a[j][i])
        a[i], a[h] = a[h], a[i]
        a[i] = [v / a[i][i] for v in a[i]]
        for j in range(len(a)):
            if j != i:
                a[j] = [x - a[j][i]*y for x, y in zip(a[j], a[i])]
    return [v[-1] for v in a]


def coordinates():
    # Stereographic sampling of two spherical caps. The first tangent is common.
    grid = [(0,0,0), (1,0,0), (-1,0,0), (0,1,0), (0,0,1)]
    for lam in (1, 7, 103):
        def point(v):
            z = [Q(t, 20*lam) for t in v]
            d = 1 + sum(t*t for t in z)
            x = [2/d-1] + [2*t/d for t in z]
            assert sum(t*t for t in x) == 1
            basis = [Q(1)] + [lam*t for t in x[1:]] + [lam**2*(1-x[0])]
            return x, basis
        rows = []
        for v, w in product(grid, repeat=2):
            x, a = point(v)
            y, b = point(w)
            y[0], y[2] = y[2], y[0]
            # Wilson face with identity transverse factors on the other two edges
            # plus two independent linear staples. Recover the mixed coefficient.
            face = 1-sum(p*q for p, q in zip(x, y))
            h = 3*x[3] - 2*y[1]
            rows.append([t*u for t in a for u in b] +
                        [lam**2*(face+h), lam**2*h])
        assert solve([r[:-1] for r in rows])[6] == -1
        assert solve([r[:-2]+r[-1:] for r in rows])[6] == 0
    print("25-dimensional product basis and deleted mixed term")


def prune():
    # Rank-one summands on an anisotropic frame. Removing a large eigenvalue
    # in one common whitening can expose another in the next whitening.
    vv = [(64,0), (1,8), (10,1), (2,2)] + [(1,0),(0,1)] * 32

    def covariance(v):
        return sum(x*x for x,y in v), sum(x*y for x,y in v), sum(y*y for x,y in v)

    def det(z):
        a, b, c = z
        return a*c-b*b

    def leverage(x, y, z):
        a, b, c = z
        return Q(c*x*x-2*b*x*y+a*y*y, det(z))

    b = Q(1, 5)
    d0 = det(covariance(vv))
    start = covariance(vv)
    once = [v for v in vv if leverage(*v, start) <= b]
    assert max(leverage(*v, covariance(once)) for v in once) > b
    steps = 0
    while True:
        z = covariance(vv)
        v = max(vv, key=lambda u: leverage(*u, z))
        h = leverage(*v, z)
        if h <= b:
            break
        vv.remove(v)
        steps += 1
        d = det(covariance(vv))
        assert d == (1-h)*det(z)
        assert log(det(z)/d) >= b
    assert det(z) >= 32**2
    assert steps * b <= log(d0/det(z))
    assert sum(leverage(*v, z) for v in vv) == 2
    print("iterated whitening removals", steps)


def layers():
    # A finite max of affine functions. Check distances to the actual level
    # boundaries by solving the halfspace inequalities, also at ties.
    pieces = [(-2, 1, 3), (0, -4, 0), (3, 1, 0), (0, 0, -3)]
    for i, j in product(range(-20, 21), repeat=2):
        vals = [(a*i+b*j)/8+c for a,b,c in pieces]
        val = max(vals)
        upper = (int(val//log(2))+1)*log(2)
        distance = min((upper-v)/sqrt(a*a+b*b)
                       for v,(a,b,c) in zip(vals, pieces) if a*a+b*b)
        assert -1e-12 <= distance <= log(2)/2 + 1e-12
    # The dyadic second moment estimate must work at every intercept scale.
    for p in (1e-7, .03, .4):
        for q in (1e-10, .08, 20, 1e8):
            cost = sum(min(2.**(j+1)*p, 2.**(-j)*q) for j in range(-80,81))
            assert cost <= 6*sqrt(p*q)
    print("polyhedral layers and conditional dyadic sum")


def centered_and_schur():
    slopes = [(-3, 1), (1.5, 0), (0, .125), (-1, -1)]
    masses = [1.25, .75, 16, 2]
    center = 16
    sq = lambda v: sum(t*t for t in v)
    dot = lambda v,x: sum(t*z for t,z in zip(v,x))

    def reading(x):
        return sum(m*exp(dot(t,x)) for m,t in zip(masses, slopes))-center

    h0 = reading((0,0))
    trace = sum(m*sq(t) for m,t in zip(masses, slopes))
    diff = sum(reading(x)-h0 for x in ((0,1),(0,-1),(1,0),(-1,0)))
    assert 0 < trace < diff
    assert reading((0,1))+reading((1,0))-2*h0 < trace  # omitted negatives
    # Test the centered low part after dropping all high slopes.
    for x in product(range(-3,4),repeat=2):
        g = sum(m*exp(dot(t,x)) for m,t in zip(masses,slopes) if sq(t)>4)
        adjusted = sum(m*dot(t,x) for m,t in zip(masses,slopes) if sq(t)<=4)
        adjusted -= sum(m for m,t in zip(masses,slopes) if sq(t)>4)
        err = reading(x)-g-h0-adjusted
        assert -1e-8 < err <= .5*trace*sq(x)*exp(2*sqrt(sq(x)))+1e-8
    # A conditional density constant on each unit cell, sampled with unequal
    # exterior weights. Verify the normalized integral kernel cell by cell.
    pin = [Q(1,128), Q(3,128), Q(124,128)]
    f = [[Q(3,4),Q(1,4),0], [0,Q(7,8),Q(1,8)], [0,0,Q(1)]]
    mean = [sum(p*r[i] for p,r in zip(pin,f)) for i in range(3)]
    def pair(i,j):
        return sum(p*r[i]*r[j] for p,r in zip(pin,f))
    for i,j in product(range(3), repeat=2):
        assert pair(i,j) <= min(mean[i],mean[j])
    assert pair(0,0) > mean[0]**2  # replacing the pin mixture by a product
    print("centered exponential remainder and normalized density kernel")


def biased():
    q = 1-exp(-1)
    sf = lambda x: erfc(x/sqrt(2))/2
    phi = lambda x: exp(-x*x/2)/sqrt(2*pi)
    for length in (8, 16, 32, 50):
        p = exp(-length**2/4)
        u = 2*p*(1-p)*q
        threshold = length*.9
        d0, d1 = threshold+u*length, threshold-(1-u)*length
        ordinary = (1-u)*sf(d0) + u*sf(d1)
        biased = (1-q*(1-p))*sf(d0) + q*(1-p)*sf(d1)
        assert biased > 100*ordinary
        assert isclose(ordinary, (1-p)*((1-q*p)*sf(d0)+q*p*sf(d1))+p*biased)
        levels = [((1-u)*phi(x+(1+u)*length)+u*phi(x+u*length))
                  for x in (0,.125,.25,.375,.5)]
        assert min(levels)*2 > max(levels)
        # Closed-form truncated exponential integration for (G-1) and (G-1)^2.
        def moments(d):
            def tilt(t):
                return exp(t*t/2-t*d)*sf(d-t)
            t = 1/length**2
            a = tilt(t)-tilt(0)
            b = tilt(2*t)-2*tilt(t)+tilt(0)
            return a,b
        a0,b0 = moments(d0)
        a1,b1 = moments(d1)
        var = (1-u)*b0 + u*b1 - ((1-u)*a0+u*a1)**2
        explained = p*(1-p)*(q*(1-2*p)*(a1-a0))**2
        assert 0 < explained < var
        print("L, ordinary, biased, explained fraction", length, ordinary, biased,
              explained/var)
    assert abs(explained/var-q/2) < .02
    # The mixed gapped levels include arbitrarily slow visible components.
    for stride in (1, 4, 16, 64):
        ret = sum(3*4.**(-j)*(-expm1(-1/j))/2*exp(-stride/j)
                  for j in range(1, 80))
        assert ret > (3/4)*q/2*exp(-stride)
    assert ret > exp(-stride)
    print("visible tower and one fixed gap separated at long waits")


if __name__ == "__main__":
    frame()
    coordinates()
    prune()
    layers()
    centered_and_schur()
    biased()

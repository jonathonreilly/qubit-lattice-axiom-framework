"""ET323 finite challenges. Python 3.12, standard library, assertions enabled."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import comb, factorial, log, sqrt


def dot(x, y):
    return sum(a*b for a, b in zip(x, y, strict=True))


def transpose(a):
    return tuple(zip(*a, strict=True))


def mul(a, b):
    return tuple(tuple(dot(x, y) for y in transpose(b)) for x in a)


def power(a, n):
    assert n > 0
    return a if n == 1 else mul(a, power(a, n-1))


def trace(a):
    return sum(a[i][i] for i in range(len(a)))


def arc():
    # A nontrivial averaging projection, distinct from the unprojected kernel.
    h = ((6, 2, 1, 2), (2, 6, 2, 1), (1, 2, 5, 1), (2, 1, 1, 5))
    rows = range(4)
    projection = tuple(tuple(F((i ^ j) < 2, 2) for j in rows) for i in rows)
    t = mul(projection, h)
    assert t == mul(h, projection) and t != h
    assert all(2*h[i][i] > sum(h[i]) for i in rows)
    f = ((1, -2), (3, 4), (1, 1), (2, -1))
    eye = ((1, 0), (0, 1))
    rot = ((0, -1), (1, 0))
    flip = ((0, 1), (1, 0))
    minus = ((-1, 0), (0, -1))

    def q(i, j):
        if i == j:
            return minus if i == 0 else eye
        if i > j:
            return transpose(q(j, i))
        return rot if (i+j) % 2 else flip

    assert mul(rot, flip) != mul(flip, rot)
    jmat = tuple(tuple(h[i][j]*q(i, j)[a][b] for j in rows for b in range(2))
                 for i in rows for a in range(2))
    assert transpose(jmat) == jmat and jmat[0][0] < 0
    col = tuple(tuple(f[i][a]*(i == j) for j in rows)
                for i in rows for a in range(2))
    n = 6
    empty = trace(mul(power(t, n), mul(transpose(col), col)))
    costs = []
    for l in (1, 2, 4):
        outer = power(t, n-l)
        matrix = mul(transpose(col), mul(power(jmat, l), col))
        cross = trace(mul(outer, matrix))
        direct = wrong = 0
        for x in product(rows, repeat=l+1):
            weight = outer[x[-1]][x[0]]
            u = v = f[x[-1]]
            for i, j in reversed(list(zip(x, x[1:]))):
                weight *= h[i][j]
                u = tuple(dot(r, u) for r in q(i, j))
                v = tuple(dot(r, v) for r in q(j, i))
            direct += weight*sum((a-b)**2 for a, b in zip(f[x[0]], u))
            wrong += weight*sum((a-b)**2 for a, b in zip(f[x[0]], v))
        assert direct == 2*(empty-cross) and 0 <= direct
        if l == 1:
            assert wrong != direct
        costs.append(direct)
        assert direct <= l*costs[0]
    print("Projected circle, enumerated squared costs times partition", *costs)


def feature():
    # Differentiate the finite feature first. In the paired formula the
    # exponential cutoff must also decrease by the number of used slots.
    n = 12
    points = [-1, F(1, 3), 1]
    coeff = {x: (1-x, 2*x, 1, x*x-2) for x in points}

    def slots(k, a):
        return comb(k, a)*factorial(a) if a <= k else 0

    def evaluate(x, k):
        return sum(c*slots(k, a)*x**(k-a)
                   for a, c in enumerate(coeff[x]) if k >= a)

    def paired(x, y, swap):
        u, v = (x, y) if swap else (y, x)
        return sum(c*d*comb(a, l)*comb(b, l)*factorial(l)*u**(a-l)*v**(b-l)
                   * sum(F(1, factorial(k))*(x*y)**k for k in range(n-a-b+l+1))
                   for a, c in enumerate(coeff[x]) for b, d in enumerate(coeff[y])
                   for l in range(min(a, b)+1))

    for x, y in product(points, repeat=2):
        gram = sum(F(1, factorial(k))*evaluate(x, k)*evaluate(y, k)
                   for k in range(n+1))
        assert gram == paired(x, y, False)
    assert paired(-1, 1, True) != paired(-1, 1, False)
    print("Opposite argument and repeated derivative slots match the finite feature")


def scale(c, q):
    return tuple(c*x for x in q)


def add(*q):
    return tuple(map(sum, zip(*q, strict=True)))


def star(q):
    return (q[0], -q[1], -q[2], -q[3])


def times(x, y):
    a, b, c, d = x
    e, f, g, h = y
    return (a*e-b*f-c*g-d*h, a*f+b*e+c*h-d*g,
            a*g-b*h+c*e+d*f, a*h+b*g-c*f+d*e)


def tangent(q, dq):
    return add(dq, scale(-dot(q, dq), q))


def frames():
    # All aligned products coincide at the test point. Differentiate one
    # shared rail while keeping every fan and horizontal line fixed.
    e = (1, 0, 0, 0)
    a = (F(3, 5), F(4, 5), 0, 0)
    k = (0, F(3, 5), F(4, 5), 0)
    d = (0, 0, F(5, 13), F(12, 13))
    assert times(a, k) != times(k, a)
    j, line = times(a, d), times(star(d), k)
    assert times(j, star(d)) == a and times(d, line) == k
    for dq in (e, a, k, d):
        change = tangent(d, dq)
        # The polar Taylor polynomial has derivative tangent at a unit.
        dg = tangent(a, scale(F(1, 3), times(j, star(change))))
        dh = tangent(k, scale(F(1, 3), times(change, line)))
        assert not any(add(times(dg, k), times(a, dh)))
        if dq == e:
            assert any(dh)
    # A joint of two unnormalized end factors would retain a radial term.
    assert not any(tangent(d, d))
    assert add(times(d, star(d)), times(d, star(d))) == scale(2, e)
    print("Shared rail cancels with both factors, radial mutation survives")


def bands():
    # Enumerate the path schedule before putting matrices on its edges.
    for n in (8, 9, 12, 16, 21, 32):
        d = 1 << ((n//2).bit_length()-1)
        sizes = [1 << i for i in range(d.bit_length()-1)]
        loads = Counter()
        count = 0
        for choices in product(*(product(range(2*j), range(j, 2*j)) for j in sizes)):
            switches = {column: height for height, column in choices}
            edges, y = [], 0
            for x in range(d):
                ny = switches.get(x, y)
                edges.extend(('v', x, z) for z in range(min(ny, y), max(ny, y)))
                y = ny
                edges.append(('h', x, y))
            central = [('h', x, y) for x in range(d, n-d)]
            tail = [(a, n-x-(a == 'h'), z) for a, x, z in reversed(edges)]
            path = edges + central + tail
            assert len(path) == len(set(path)) <= 4*n
            assert all(1 <= x < n for a, x, _ in path if a == 'v')
            assert sum(a == 'h' for a, x, z in path) == n
            loads.update(path)
            count += 1
        s = sum(F(m, count)**2 for m in loads.values())
        assert s <= 8*(1+len(sizes))
        if n == 32:
            print("Grid schedule, length, paths, squared loads", n, count, s)


def pins():
    # A positive full transfer with one nonconstant ground state. Direct
    # opposite-row density and all three choices of input normalization.
    omega = [float(i) for i in range(1, 10)]
    omega = [x / sqrt(dot(omega, omega)) for x in omega]
    indices = range(len(omega))

    def r(j):
        a = .996**j
        return [[a*(i == k)+(1-a)*omega[i]*omega[k] for k in indices]
                for i in indices]

    t = 24
    z = trace(r(t))
    assert log(z) > 2
    mu = [row[i]/z for i, row in enumerate(r(t))]
    w2 = [[x*x/z for x in row] for row in r(t//2)]
    assert all(abs(sum(row)-m) < 1e-13 for row, m in zip(w2, mu))
    g = list(map(sqrt, mu))
    observations = []
    for l in (1, 3, 6, 4000):
        kernel = r(l)
        v = g
        for _ in range(100):
            v = [sqrt(m*x/dot(row, v)) for x, m, row in zip(v, mu, kernel)]
        scaled = [dot(row, v) for row in kernel]
        assert max(abs(x*y-m) for x, y, m in zip(v, scaled, mu)) < 1e-13
        for f in (g, omega, scaled):
            average_b = result = 0.
            for m, row in zip(mu, kernel):
                col = [x/y for x, y in zip(row, f)]
                a = dot(col, mu)
                b = a*dot(row, f)/m
                average_b += m*b
                d = dot(col, [dot(q, col) for q in w2])/a**2
                result += m*min(log(d), 4.)
                if 4*l <= t:
                    assert d*b**2 >= z-1e-11
            assert average_b <= 1+1e-12
            if 4*l <= t:
                assert result >= 2
                observations.append(result)
            elif f == omega:
                assert abs(result) < 1e-10
    print("Nine cap-four readings, minimum %.9f, long-lag Perron control near zero"
          % min(observations))


def exponents():
    # Units of .001. Compute each contribution before taking the worst one.
    one, h, r, d, b, w, short, side = 1000, 60, 440, 580, 820, 1004, 996, 2001
    k = w-b
    assert h < r < d < b < short < one < w
    thin = [d-one, w-one-h, w+h+d-2*one, w+b+2*h-2*one]
    detour_squared = [b-one, 2*k+d+b-2*one]
    joints = [w-one-h, w+k+b-2*d-one, w+k-d-one,
              w+k+d-2*one, w+k+2*b-2*d-2*one, w+2*k-2*one]
    frozen = [w+h+c-2*one for c in (b, h, d, k)]
    assert k+d < one and 2*r <= one and w-r < one
    square = max(thin+detour_squared+joints+frozen)
    assert square == -56
    assert 10000*(short-one) < -30*one
    num = w-short
    separation = square+2*num
    rare = num-one
    damping = -990
    assert separation == -40 and 2*rare < -one and rare < damping
    assert damping+separation == -1030
    assert side-w+rare > 0  # loss without damping
    final = max(side-w-one, r-one, side-w+damping+separation)
    assert final == -3
    assert 2*w-one-2*500 > 0  # width beta^.5 would break the line term
    print("Worst squared powers in thousandths", square, separation, final)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Assertions required")
    arc()
    feature()
    frames()
    bands()
    pins()
    exponents()
    print("Finite controls only. No proof or continuum verification.")

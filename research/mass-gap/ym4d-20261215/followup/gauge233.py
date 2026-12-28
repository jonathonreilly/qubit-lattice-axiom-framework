"""Exact finite controls for GV233. Run with Python 3 and SymPy."""
from itertools import combinations, product
from fractions import Fraction as Q
from sympy import Matrix, Rational, eye, zeros


def mul(x, y):
    a, b = Matrix(x[1:]), Matrix(y[1:])
    return [x[0]*y[0]-a.dot(b), *list(x[0]*b+y[0]*a+a.cross(b))]


def loop(xs):
    z = [1, 0, 0, 0]
    for x in xs:
        z = mul(z, x)
    return z


basis = [[0, *list(v)] for v in eye(3).columnspace()]


def inv_frame(x):
    y = [x[0], *[-t for t in x[1:]]]
    return -Matrix.hstack(*(Matrix(loop([y, v, x])[1:]) for v in basis))


def cmat(a):
    return Matrix.hstack(*(v.cross(a) for v in eye(3).columnspace()))


def inner(a, b):
    return (a.T*b).trace()


def raw_face():
    # A single plaquette reading -Re(U0 U1 U2 U3), using cyclic link
    # orientations. Six other links at each vertex have zero derivatives.
    xs = [[Rational(n, d) for n in nums] for nums, d in
          [((1, 1, -1, 1), 2), ((3, 0, 4, 0), 5),
           ((1, -2, 2, 0), 3), ((0, 0, 5, 12), 13)]]
    assert all(sum(t*t for t in x) == 1 for x in xs)

    def d(changes):
        return -loop([mul(changes[k], x) if k in changes else x
                      for k, x in enumerate(xs)])[0]

    a = [Matrix([d({i: e}) for e in basis]) for i in range(4)]
    k = {(i, j): (Matrix([[d({i: e, j: f}) for f in basis] for e in basis])
                  if i != j else -d({})*eye(3))
         for i, j in product(range(4), repeat=2)}
    w = sum(x.dot(x) for x in a)
    assert w > 0
    pair = total = transposed = diagonal = wrong = 0
    for p in range(4):
        j = (p-1) % 4
        frame = {p: eye(3), j: inv_frame(xs[j])}
        b = [frame[i]*a[i] for i in frame] + [zeros(3, 1)]*6
        assert sum(b, zeros(3, 1)) == zeros(3, 1)
        for i in range(4):
            derivative = sum((k[i, z]*frame[z].T for z in frame), zeros(3))
            if i in frame:
                block = frame[i]*derivative
                expected = cmat(frame[i]*a[i])
                assert block == expected
                assert block != 2*expected
                # Deliberately remove the inversion sign on the input.
                wrong += int(frame[i]*(k[i, p]-k[i, j]*frame[j].T) != expected)
            else:
                assert derivative == zeros(3)
        for i, z in product(range(8), repeat=2):
            m = cmat(b[i])
            if i < 2 and z < 2:
                ii, zz = (p, j)[i], (p, j)[z]
                h = frame[ii]*k[ii, zz]*frame[zz].T
                if i == z:
                    diagonal += inner(m, h)
                else:
                    pair += inner(m, h)
            if i != z:
                total += inner(m, m)
                transposed += inner(m, cmat(b[z]).T)
    assert wrong > 0 and diagonal == 0
    assert (pair, total, transposed) == (4*w, 28*w, 4*w)
    print("Raw quaternion derivatives and ordered block counts passed")


def remote_vertices():
    def step(axis, amount):
        return tuple(amount*int(i == axis) for i in range(4))

    def add(x, y):
        return tuple(a+b for a, b in zip(x, y))

    def near(x, y):
        return sum(abs(a-b) for a, b in zip(x, y)) == 1

    for axis in range(4):
        ends = (step(axis, 0), step(axis, 1))
        layers = []
        for r in (1, 2):
            rays = [add(x, step(k, r*s)) for x in ends
                    for k, s in product(range(4), (-1, 1))
                    if add(x, step(k, s)) not in ends]
            assert len(set(rays)) == len(rays) == 14
            edges = [(x, y) for x, y in combinations(rays, 2) if near(x, y)]
            assert len(edges) == 6 and len(set(sum(edges, ()))) == 12
            layers.append(rays)
        first, second = layers
        assert [(x, y) for x, y in product(first, second) if near(x, y)] == list(zip(first, second))
        assert sum(near(x, y) for x, y in product(ends, first)) == 14
        assert not any(near(x, y) for x, y in product(ends, second))
    improved = Q(8) - 2*Q(1, 9) + 9*Q(1, 9)**2
    factor = 1 / (1 - 1/improved)
    assert factor == Q(71, 62) > Q(8, 7)
    assert (2+factor)/6 == Q(65, 124)
    rough = Q(9)-Q(1, 9)
    assert 2+1/(1-1/rough) == Q(222, 71)
    print("Both layers, matching, strict gain and normalization passed")


def transported_square():
    # Nontrivial flat link frames. Pull both remote colors to the same
    # vertex along the opposite link. Test the reversed transport as well.
    gauges = [[Rational(n, k) for n in a] for a, k in
              [((3, 4, 0, 0), 5), ((0, 1, 2, -2), 3),
               ((1, -1, 1, 1), 2), ((12, 0, 0, 5), 13)]]
    rot = [-inv_frame(x).T for x in gauges]
    adj = [rot[i]*rot[(i+1) % 4].T for i in range(4)]
    velocities = [Matrix(z) for z in [(2, 3, 5), (1, 0, -4), (0, 1, 3), (7, -1, 6)]]
    v = [r*a for r, a in zip(rot, velocities)]
    total = wrong = 0
    for i in range(4):
        j, k = (i+1) % 4, (i+2) % 4
        ti, tp = -adj[i].T, -adj[i-1].T
        source = cmat(v[i]-tp*v[i-1])*tp/2
        target = ti.T*cmat(ti*v[i]-v[j])*(-adj[j])/2
        total += inner(source, target*adj[k])
        wrong += inner(source, target*adj[k].T)
    curl = sum(velocities, zeros(3, 1))
    assert 2*total == curl.dot(curl)
    assert total != wrong
    print("Matching in transported frames passed, reversed transport rejected")


def cyclic_check():
    # Test the quadratic identity by polarization on all 12 standard basis
    # inputs and their pairwise sums. Each block comes from its local frame.
    basis12 = eye(12).columnspace()
    wrong = 0
    for x, y in combinations([zeros(12, 1)]+basis12, 2):
        z = x+y
        v = [z[3*i:3*i+3, :] for i in range(4)]
        total = 0
        for i in range(4):
            a, b, d = v[i], v[(i+1) % 4], v[(i-1) % 4]
            left = -(cmat(a)-cmat(-d))/2
            right = (cmat(-a)-cmat(b))/2
            total += inner(left, right)
        curl = sum(v, zeros(3, 1))
        assert 2*total == curl.dot(curl)
        wrong += int(-2*total != curl.dot(curl))
    assert wrong
    print("Cyclic face tested on a polarizing set and wrong sign rejected")


if __name__ == "__main__":
    raw_face()
    remote_vertices()
    transported_square()
    cyclic_check()

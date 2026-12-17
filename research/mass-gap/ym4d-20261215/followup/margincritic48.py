"""Exact local tests for OC48 §2. No sampling and no Wilson limit."""
from fractions import Fraction as F
from itertools import product


def neighbors(x):
    for i, d in product(range(4), (-1, 1)):
        yield x[:i] + (x[i] + d,) + x[i+1:]


def laplace(f, x):
    return 8*f(x) - sum(f(y) for y in neighbors(x))


def projection():
    # All tested sites are interior for one component of an open
    # one-form. Solve for the energy projection supported in I.
    inside = list(product((2, 3), repeat=4))

    def project(f):
        rows = [[F(8*(x == y) - (y in set(neighbors(x)))) for y in inside]
                + [F(laplace(f, x))] for x in inside]
        for j in range(len(rows)):
            pivot = rows[j][j]
            rows[j] = [a/pivot for a in rows[j]]
            for i, row in enumerate(rows):
                if i != j:
                    rows[i] = [a-row[j]*b for a, b in zip(row, rows[j])]
        return {x: row[-1] for x, row in zip(inside, rows)}

    def w(x):
        a, b, c, d = x
        return a**3 + a*b - b*c*d + d**2 + 3

    def cut(x, collar):
        dist = sum(max(2-i, i-3, 0) for i in x)
        return max(0, min(1, 1-F(dist-collar, 2)))

    p = project(w)
    h = lambda x: w(x) - p.get(x, 0)
    assert all(laplace(h, x) == 0 for x in inside)
    assert p == project(lambda x: cut(x, 1)*w(x))
    assert all(laplace(lambda z: cut(z, 1)*h(z), x) == 0 for x in inside)
    wrong = project(lambda x: cut(x, 0)*w(x))
    defect = max(abs(p[x]-wrong[x]) for x in inside)
    assert defect > 0
    print("projection sites", len(p), "correct defect 0, missing collar", defect)


def thin(k):
    u, t = k, k*k
    s = F(u, u+1)
    c = 1-F(1, u*(u+1))
    cosines = [F(1), c]
    for j in range(8):
        cosines.append(2*c*cosines[-1]-cosines[-2])

    def h(x):
        a, b, z, _ = x
        return s**(abs(a)+abs(b))*cosines[abs(z)]/u

    for x in product((1, u, 2*u), (1, u, 2*u), range(-6, 7), (0,)):
        assert laplace(h, x) == 0

    def scaled(depth):
        a, b, d = [h((depth+i, depth, 0, 0)) for i in range(3)]
        return [t*a, t**2*(a-b), t**3*(d-2*b+a)]

    near, far = scaled(u), scaled(t//4)
    for degree, val in enumerate(near):
        assert val == k**(degree+1)*s**(2*u+degree)
        assert val > F(k**(degree+1), 32)
        if k > 4:
            assert val > far[degree]
    print("K", k, "floors of scaled value, first and second differences",
          [int(v) for v in near], "broad", [int(v) for v in far])


if __name__ == '__main__':
    projection()
    for k in (4, 8, 16, 32, 64):
        thin(k)

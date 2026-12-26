"""Exact finite self-tests for FA209b. No Wilson sampling."""
from fractions import Fraction as Q
from itertools import combinations, product


def multiply(x, y):
    a, b, c, d = x
    e, f, g, h = y
    return (a*e-b*f-c*g-d*h, a*f+b*e+c*h-d*g,
            a*g+c*e+d*f-b*h, a*h+d*e+b*g-c*f)


def dot(x, y):
    return sum(a*b for a, b in zip(x, y))


def scale(t, x):
    return tuple(t*a for a in x)


def four_shifts():
    base = [tuple(int(i == j) for i in range(4)) for j in range(4)]
    x = (Q(3, 5), Q(4, 5), 0, 0)
    y = scale(Q(1, 2), (1, 1, -1, 1))
    z = (Q(5, 13), 0, Q(12, 13), 0)
    sine, cosine = Q(7, 25), Q(24, 25)

    def rotate(v):
        return multiply(z, v)

    def step(i, sign, v):
        return multiply((cosine,) + scale(sign*sine, i[1:]), v)

    def f(u, v):
        return 7 - 11*dot(u, rotate(v)) + 13*u[0] - 21*v[3]

    total = 0
    lost = 0
    for i, j in product(base[1:], repeat=2):
        g = dot(multiply(i, x), rotate(multiply(j, y)))
        values = {(s, t): f(step(i, s, x), step(j, t, y))
                  for s, t in product((-1, 1), repeat=2)}
        mixed = sum(s*t*v for (s, t), v in values.items())
        assert mixed == -44*sine*sine*g
        total += g*g
        lost += (mixed - values[(1, 1)])**2
    assert total == 2 + dot(x, rotate(y))**2
    assert lost != 44**2*sine**4*total


def diagonal_alias():
    # Fourier polynomial on the two swapped axes. The pushforward at p=0
    # retains exactly modes with k1-k2 even. Both preimages contribute.
    coefficients = {(0, 0): Q(3), (1, 0): Q(1, 3), (-1, 0): Q(1, 3),
                    (0, 1): Q(1, 3), (0, -1): Q(1, 3),
                    (4, -4): -Q(1, 5), (-4, 4): -Q(1, 5)}
    at_zero = sum(coefficients.values())
    alias = sum(v * (-1)**((i+j) % 2)
                for (i, j), v in coefficients.items())
    pushed = {}
    for (i, j), v in coefficients.items():
        if (i-j) % 2 == 0:
            k = (i-j)//2
            pushed[k] = pushed.get(k, 0) + v
    assert sum(pushed.values()) == (at_zero+alias)/2
    assert sum(pushed.values()) != at_zero
    for k in (5, 10, 100, 1000):
        mean = sum((1-Q(abs(n), k+1))*v for n, v in pushed.items())
        assert mean <= pushed[0]
        assert 2*pushed[0]-mean > pushed[0]  # reverse the tail signs


def geometry():
    # Each oriented plane is recovered by its pair of outgoing directions.
    planes = list(combinations(range(4), 2))
    assert len(planes) == 6 and len(set(planes)) == len(planes)
    a = Q(99, 101)
    assert (1+a)/2 > Q(1, 2)
    assert (1+Q(-1))/2 == 0  # an omitted-axis pi mode cannot be inverted


if __name__ == "__main__":
    four_shifts()
    diagonal_alias()
    geometry()
    print("FA209b rational controls passed. No Wilson limit tested.")

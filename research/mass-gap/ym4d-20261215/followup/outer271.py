"""Finite checks for OB271. No numerical Wilson pressure inference."""
from fractions import Fraction as F
from itertools import combinations, product


def determinant(matrix):
    # Bareiss elimination. All leading minors must be positive for this Gram matrix.
    previous = 1
    for i, row in enumerate(matrix):
        pivot = row[i]
        assert pivot > 0
        for j in range(i + 1, len(matrix)):
            for k in range(i + 1, len(matrix)):
                num = pivot * matrix[j][k] - matrix[j][i] * row[k]
                matrix[j][k], residual = divmod(num, previous)
                assert residual == 0
        previous = pivot
    return previous


def boundary(h):
    def step(x, i):
        return x[:i] + (x[i] + 1,) + x[i+1:]

    def fixed(x, i):
        return any(x[j] in (0, h) for j in range(4) if j != i)

    def free(x, i):
        return not fixed(x, i) and (i != 0 or x[0] == h - 1)

    vertices = list(product(range(h+1), repeat=4))
    edges = [(x, i) for x in vertices for i in range(4) if x[i] < h]
    assert sum(fixed(*e) for e in edges) == 24*h**3 + 8*h
    columns = {e: j for j, e in enumerate(e for e in edges if free(*e))}
    dim = len(columns)
    assert dim == (3*h+1)*(h-1)**3
    gram = [[0]*dim for _ in range(dim)] if h <= 3 else None
    touch = 0
    energy = F(0)
    for x in vertices:
        for i, j in combinations(range(4), 2):
            if x[i] == h or x[j] == h:
                continue
            face = [(x, i), (step(x, i), j), (step(x, j), i), (x, j)]
            num_fixed = sum(fixed(*e) for e in face)
            if num_fixed == 4:
                continue
            touch += num_fixed > 0
            energy += F(num_fixed**2, 2)
            if gram is not None:
                incidences = [(columns[e], s) for e, s in zip(face, [1, 1, -1, -1])
                              if e in columns]
                for a, sa in incidences:
                    for b, sb in incidences:
                        gram[a][b] += sa*sb
    assert touch == 24*(h-1)**3
    assert energy <= 8*touch <= 192*h**3
    if gram is not None:
        assert all(gram[j][j] == 6 for j in range(dim))
        det = determinant(gram)
        assert 1 <= det**3 <= 6**(3*dim)
        return touch, det
    return touch, None


def scales(k):
    beta = k**200
    side = k*k
    assert 8 < side**6
    assert side**37 * k**26 == k**100
    assert side**26 * k**26 <= beta
    assert side**11 < k**100
    assert side**4 * (200*k.bit_length()+1) < side**14 < side**16
    # For the third side, test k = b^8 separately below.
    # Test imperfect tiling on even tori with sizable leftovers.
    for s in [8*(side**2+1), 8*(side**3+7)]:
        for h in (k, side):
            cells = ((s-1)//h)**4
            b = F(3*cells*(3*h+1)*(h-1)**3, 2*s**4)
            retained = 4*s**4 - 4*cells*h*(h-1)**3
            assert 0 < F(9, 2)-b <= F(32, h)
            assert retained*h <= 32*s**4
    # Squared dyadic radii for shells starting at k^(-1/2).
    radius2 = F(1, k)
    tail = F(0)
    while radius2 < F(1, 64):
        tail += 1/(k*k*radius2)
        radius2 *= 4
    assert tail <= F(4, 3*k)


if __name__ == "__main__":
    for h in range(2, 8):
        print("side, incident faces touching boundary, one-color determinant", h, *boundary(h))
    for k in [2, 3, 9, 64, 81, 256, 65537, 10**24]:
        scales(k)
    for b in (2, 3, 19, 237):
        k, h = b**8, b**3
        assert h**5 * b == k**2 and h**100 <= k**100
        assert F((3*h+1)*(h-1)**3, h**4) <= 3
    print("Auxiliary powers, tilings, coefficients and dyadic tail passed")

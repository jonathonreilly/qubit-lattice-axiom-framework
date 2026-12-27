"""MC219. Discrete Hodge identity on forms, and cancellation of stencil slots."""
from itertools import combinations, product
from math import comb


def d(f, k, n):
    out = {}
    for x in product(range(n), repeat=3):
        for face in combinations(range(3), k+1):
            z = 0
            for i, axis in enumerate(face):
                sub = face[:i]+face[i+1:]
                y = tuple((v+(j == axis)) % n for j, v in enumerate(x))
                z += (-1)**i*(f.get((y, sub), 0)-f.get((x, sub), 0))
            out[x, face] = z
    return out


def adjoint(f, n):
    out = {}
    for (x, face), val in f.items():
        for i, axis in enumerate(face):
            sub = face[:i]+face[i+1:]
            y = tuple((v+(j == axis)) % n for j, v in enumerate(x))
            for point, sign in [(x, -1), (y, 1)]:
                key = (point, sub)
                out[key] = out.get(key, 0)+sign*(-1)**i*val
    return out


def check():
    n = 5
    for face in combinations(range(3), 2):
        b = {((2, 2, 2), face): 1}
        curl = d(adjoint(b, n), 1, n)
        rest = adjoint(d(b, 2, n), n)
        assert sum(v*v for v in rest.values()) > 0
        for (x, h), v in curl.items():
            r = sum(abs(t-2) for t in x)
            assert v+rest[x, h] == (h == face)*(6*(r == 0)-(r == 1))
    print("All three face impulses reconstruct the spatial Laplacian")

    def diff(v):
        return [v[i-1]-z for i, z in enumerate(v)]

    def slot(v, j):
        for _ in range(j):
            v = diff(v)
        return v

    v = [1, 4, 6, -3, 0, -2, 8]
    contributions = [comb(4, j)*sum(x*y for x, y in zip(
        slot(v, j), slot(v[-j:]+v[:-j], 4-j))) for j in range(5)]
    assert sum(contributions) == 0 and any(contributions)
    assert 12*(2-3)+12*(4-3) == 0
    print("Fourth stencil with translated second slots:", contributions)


if __name__ == "__main__":
    check()

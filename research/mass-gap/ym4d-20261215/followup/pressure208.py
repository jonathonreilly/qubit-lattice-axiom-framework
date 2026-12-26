"""HP208. Build the coboundaries and check a flat projective flux by quaternion products."""
from itertools import combinations, product
from math import prod


def rank(rows):
    pivot = {}
    for r in rows:
        while r:
            k = r.bit_length()
            if k not in pivot:
                pivot[k] = r
                break
            r ^= pivot[k]
    return len(pivot)


def multiply(a, b):
    w, x, y, z = a
    t, u, v, r = b
    return (w*t-x*u-y*v-z*r, w*u+x*t+y*r-z*v, w*v-x*r+y*t+z*u, w*r+x*v-y*u+z*t)


def inverse(a):
    return (a[0], *(-x for x in a[1:]))


def inspect(sides):
    axes = range(4)
    sites = list(product(*(range(s) for s in sides)))
    links = {(p, i): 4*t+i for t, p in enumerate(sites) for i in axes}
    pairs = list(combinations(axes, 2))
    faces = {(p, ij): 6*t+h for t, p in enumerate(sites) for h, ij in enumerate(pairs)}

    def step(p, i):
        return tuple((x + (j == i)) % sides[j] for j, x in enumerate(p))

    def lift(p, i):
        if i < 2 and p[i] == sides[i]-1:
            return tuple(int(j == i+1) for j in axes)
        return (1, 0, 0, 0)

    edges = [0] * len(links)
    flux = 0
    for (p, (i, j)), f in faces.items():
        path = [(p, i), (step(p, i), j), (step(p, j), i), (p, j)]
        value = (1, 0, 0, 0)
        for r, e in enumerate(path):
            edges[links[e]] ^= 1 << f
            z = lift(*e)
            value = multiply(value, z if r < 2 else inverse(z))
        assert abs(value[0]) == 1
        if value[0] < 0:
            flux |= 1 << f

    cubes = []
    for p in sites:
        for ijk in combinations(axes, 3):
            cube = 0
            for i in ijk:
                jk = tuple(j for j in ijk if j != i)
                for q in (p, step(p, i)):
                    cube ^= 1 << faces[q, jk]
            cubes.append(cube)
    sheets = [sum(1 << faces[p, ij] for p in sites if all(
        p[a] == 0 for a in axes if a not in ij)) for ij in pairs]
    assert all((flux & row).bit_count() % 2 == 0 for row in cubes)
    assert [(flux & row).bit_count() % 2 for row in sheets] == [1, 0, 0, 0, 0, 0]
    assert flux.bit_count() == sides[2]*sides[3]
    assert all((e & row).bit_count() % 2 == 0 for e in edges for row in cubes + sheets)
    r = rank(edges)
    assert r == 3*prod(sides)-3
    assert rank(edges + [flux]) == r + 1
    assert rank(cubes) == len(faces) - r - 6
    assert rank(cubes + sheets) == len(faces) - r
    print(f"{sides} rank {r}, six independent periods, twist size {flux.bit_count()}")


if __name__ == "__main__":
    inspect((3, 3, 4, 4))
    inspect((4, 4, 4, 4))

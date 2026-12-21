"""NW124. Exact seam placement and cohomology checks, Python standard library."""
from fractions import Fraction as Q
from itertools import product


def seam_check():
    # One observable bit and three independent charges. A positive joint kernel.
    rates = [Q(2, 3), Q(3, 5), Q(5, 7), Q(7, 9)]

    def kernel(i, j, lag, twist=0):
        v = 1
        for bit, r in enumerate(rates):
            s = -1 if (i ^ j ^ twist) & (1 << bit) else 1
            v *= (1 + s*r**lag)/2
        return v

    group = list(range(0, 16, 2))
    # Summing different seam signs versus a single seam on the return arc.
    z = Q(0)
    mismatch = False
    for i, j in product(range(16), repeat=2):
        weights = [kernel(i, j, 3, g) for g in group]
        neutral = sum(weights)/8
        p = sum(u*v for u in weights for v in weights)/64
        assert p == neutral**2
        assert neutral == (1 + (-1)**((i ^ j) & 1)*rates[0]**3)/16
        mismatch |= p != weights[0]*neutral
        z += p
    assert z == 1+rates[0]**6 and mismatch
    # Moving both seams by the same sign carries an entire band with it.
    for i, j, g in product(range(16), range(16), group):
        assert kernel(i, j, 1, g) == kernel(i ^ 6, j, 1, g ^ 6)
    print("Neutral heat", z, "single seam changes antipodal pair")


def rank(rows):
    pivots = {}
    for x in rows:
        while x:
            j = x.bit_length()-1
            if j not in pivots:
                pivots[j] = x
                break
            x ^= pivots[j]
    return len(pivots)


def grid_check():
    # Fine spatial T^3 of side four, walls at 0 and 2. Removing the 3-cells
    # leaves the coarse two-skeleton subdivided into elementary faces.
    def step(x, d):
        y = list(x)
        y[d] = (y[d]+1) % 4
        return tuple(y)

    vertices = [x for x in product(range(4), repeat=3) if any(t%2 == 0 for t in x)]
    edges = [(x, i) for x in vertices for i in range(3)
             if any(x[j]%2 == 0 for j in range(3) if j != i)]
    index = {e: 1 << a for a, e in enumerate(edges)}
    gauges = [sum(index[x, i] for x, i in edges if v in (x, step(x, i)))
              for v in vertices]
    faces = []
    for x in vertices:
        for i, j, k in ((0, 1, 2), (1, 2, 0), (2, 0, 1)):
            if x[k]%2 == 0:
                faces.append(index[x, i] ^ index[step(x, i), j] ^
                             index[step(x, j), i] ^ index[x, j])
    flips = [sum(index[x, i] for x, i in edges if i == j and x[j] == 3)
             for j in range(3)]
    assert all((f & h).bit_count() % 2 == 0 for f in faces for h in gauges + flips)
    dim = len(edges) - rank(faces)
    assert rank(gauges) == len(vertices)-1
    assert rank(gauges + flips) == dim == rank(gauges)+3
    assert rank(gauges + flips[:-1]) < dim
    print("Wall closed signs", dim, "vertex rank", rank(gauges), "three flips needed")


if __name__ == "__main__":
    seam_check()
    grid_check()

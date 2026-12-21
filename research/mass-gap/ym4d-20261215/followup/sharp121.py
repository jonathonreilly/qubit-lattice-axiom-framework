"""SH121. Integer power checks using functions invariant under permutations
of all indices except the first on each side. No floating point.
"""
from collections import defaultdict
from fractions import Fraction
from itertools import product


def check(d, u):
    length = 8*d
    n = u**(2*d)
    root = u**d
    # Store n^12 times the unnormalized transfer. lambda = 1/u.
    scale = n**12
    g = scale//u
    sizes = (1, n-1)
    count = {k: 1 for k in range(2*d)}
    for side, i, r in product(range(2), range(2), range(d)):
        count[side, i, r] = sizes[i]
    for i, j in product(range(2), repeat=2):
        count[i, j] = sizes[i]*sizes[j]
    assert sum(count.values()) == n*n+2*d*n+2*d

    def step(f, perturb):
        z = defaultdict(int)
        for k in range(2*d):
            z[k] += scale*((10 if k == d-1 else 3)*f[k]
                           + f.get(k-1, 0) + f.get(k+1, 0))
        for side, k in [(0, 0), (1, 2*d-1)]:
            total = sum(sizes[i]*f[side, i, 0] for i in range(2))
            z[k] += (scale//root)*total
            for i in range(2):
                z[side, i, 0] += (3*scale//n)*total+(scale//root)*f[k]
                for r in range(d-1):
                    a, b = (side, i, r), (side, i, r+1)
                    z[a] += g*(f[a]+f[b])
                    z[b] += g*(f[a]+f[b])
                end = (side, i, d-1)
                cells = [(i, j) if side == 0 else (j, i) for j in range(2)]
                row = sum(f[x]*w for x, w in zip(cells, sizes))
                z[end] += g*f[end] + (g//root)*row
                for x in cells:
                    z[x] += (g//root)*f[end] + (g//n)*row
        if perturb:
            total = sum(f[x]*w for x, w in count.items())
            for x in count:
                z[x] += total+f[x]
        return z

    a, b, x = (0, 0, 0), (1, 0, 0), (0, 0)
    def propagate(start, perturb, stop):
        f = {y: int(start == y) for y in count}
        out = {}
        for k in range(1, stop+1):
            f = step(f, perturb)
            if k in {d, 2*d-1, 2*d, length-2*d, length}:
                out[k] = f
        return out

    raw = propagate(a, False, 2*d)
    assert raw[d][x]*n == scale**d
    assert raw[2*d][b]*n*n == scale**(2*d)
    cols = {}
    trace = defaultdict(int)
    # All individual diagonal entries of a type are equal.
    roots = [(k, 1) for k in range(2*d)]+[(x, n*n)]
    roots += [((side, 0, r), n) for side, r in product(range(2), range(d))]
    for y, multiplicity in roots:
        cols[y] = propagate(y, True, length)
        for k, f in cols[y].items():
            trace[k] += multiplicity*f[y]
    assert cols[a][d][x] == cols[b][d][x] == cols[x][d][a]
    assert cols[b][2*d][a] == cols[a][2*d][b]
    # Top^k >= tr(H^L)/tr(H^(L-k)). Upper bound the normalized short heat.
    k = 2*d
    heat_bound = Fraction(trace[k]*trace[length-k], trace[length])
    assert 1 <= heat_bound < 2
    s = cols[a][d][x]
    longer = cols[a][length-2*d][b]
    joint = Fraction(n*n*s*s*longer, trace[length])
    prod = Fraction(n*n*cols[x][length][x]*cols[a][2*d][b]*longer,
                    trace[length]**2)
    assert 0 < prod < joint < 1
    assert joint >= Fraction(1, 2*n*21**length)
    if u >= 10**10:
        # For order 3/2, exp(D) >= joint^3/product by event Jensen.
        assert joint**3 > 10**6*prod
    print(f"d={d}, u={u}, L={length}: paths, short heat and rare event pass")


for d, u in [(2, 2), (4, 2), (2, 10**12)]:
    check(d, u)

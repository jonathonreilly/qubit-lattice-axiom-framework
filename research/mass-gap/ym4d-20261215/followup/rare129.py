"""Finite controls for RE129. No phase or continuum simulation."""
from fractions import Fraction as F
from itertools import product
from math import comb, isclose, sqrt


def posterior(table):
    # Joint masses by middle and gate, in arbitrary common units.
    rows = list(map(sum, table))
    cols = list(map(sum, zip(*table)))
    mu = [F(a, sum(rows)) for a in rows]
    kernel = [[sum(F(x*y, a*b) for x, y, b in zip(u, v, cols))
               for v in table] for u, a in zip(table, rows)]
    assert all(sum(k) == 1 for k in kernel)
    assert all(a*k[j] == mu[j]*kernel[j][i]
               for i, (a, k) in enumerate(zip(mu, kernel))
               for j in range(len(mu)))
    return mu, kernel


def spread(mu, kernel, A):
    p = sum(mu[i] for i in A)
    z = [sum(k[j] for j in range(len(k)) if j not in A) for k in kernel]
    mean = sum(mu[i]*z[i] for i in A)/p
    val = sum(mu[i]*mu[j]*min(z[i], z[j]) for i in A for j in A)/(p*p)
    assert mean*mean <= val <= mean
    # Independent computation by thresholding the lazy kernel.
    prob = [(int(i in A)+sum(k[j] for j in A))/2
            for i, k in enumerate(kernel)]
    grid = sorted({F(0), F(1), *prob})
    root = 0
    square = 0
    for l, r in zip(grid, grid[1:]):
        q = sum(a for a, x in zip(mu, prob) if x >= r)
        root += float(r-l)*sqrt(q/p)
        square += float(r-l)*(1-sqrt(q/p))**2
    assert isclose(1-root, square/2, abs_tol=2e-15)
    assert square/2 + 2e-15 >= float(val)/16
    return mean, val


def finite_levels():
    weights = [[5, 2, 0], [3, 1, 4], [1, 4, 3], [0, 1, 5]]
    mu, kernel = posterior(weights)
    sets = {}
    for bits in product((0, 1), repeat=len(mu)):
        A = tuple(i for i, x in enumerate(bits) if x)
        if A:
            sets[A] = spread(mu, kernel, A)[1]
    # Use the pair Dirichlet cost and separately the posterior variance.
    for g in product((0, 1, 3, 11), repeat=len(mu)):
        if not max(g):
            continue
        energy = sum(mu[i]*k[j]*(g[i]-g[j])**2/2
                     for i, k in enumerate(kernel) for j in range(len(g)))
        variance = F(0)
        for col in zip(*weights):
            center = F(sum(a*x for a, x in zip(col, g)), sum(col))
            variance += sum(a*(x-center)**2 for a, x in zip(col, g))
        assert variance/sum(map(sum, weights)) == energy
        d = min(sets[tuple(i for i, x in enumerate(g) if x >= v)]
                for v in set(g) if v > 0)
        assert energy >= d*sum(a*x*x for a, x in zip(mu, g))/8
    # Omitting the gate normalizers must change the transition law.
    wrong = [[sum(x*y for x, y in zip(u, v)) for v in weights]
             for u in weights]
    assert any(F(k[j], sum(k)) != kernel[i][j]
               for i, k in enumerate(wrong) for j in range(len(k)))


def strides():
    # Nonlinear thresholds test concavity and cost after undoing normalization.
    a = ((1, F(3, 5)), (2, F(2, 5)))
    w = sum(p/b for b, p in a)
    n = 15
    for b, _ in a:
        for j in range(1, n+1):
            # A single orthogonal drop generates every decreasing budget.
            q = [int(i < j) for i in range(n+1)]
            total = sum(q[i-b]-q[i+b] for i in range(2, n-1))
            assert total <= 2*b*(q[0]-q[n])
            if b == 2 and j == 8:
                assert total > 2*(q[0]-q[n])  # omitting stride fails
    z = {1: [F(1, 10), F(3, 4)], 2: [F(3, 4), F(1, 10)]}
    mixed = [sum(p*z[b][i]/b for b, p in a)/w for i in range(2)]
    assert w*min(mixed) > sum(p*min(z[b])/b for b, p in a)


def bit(m):
    # Rare mass 1/m^2 and erasure probability 1/m.
    mu, k = posterior([[(m*m-1)*(m-1), 0, m*m-1], [0, m-1, 1]])
    mean, val = spread(mu, k, (1,))
    assert val == mean == (1-mu[1])/m
    assert k[1][1]-k[0][1] == F(m-1, m)
    assert mean*mean < val/m
    return float(m*val)


def cycle(m):
    # The interval fits in the cycle without wrap inside m steps.
    assert m**25 > 3*m
    g = [0]+[min(i, m+1-i) for i in range(1, m+1)]+[0]
    dirichlet = F(sum((x-y)**2 for x, y in zip(g, g[1:])), 4)
    rayleigh = dirichlet/sum(x*x for x in g)
    means, spreads = [], []
    for level in set(g)-{0}:
        A = [i for i, x in enumerate(g) if x >= level]
        # Draw one of two incident edges then one of its two endpoints.
        exit_count = [sum(g[j] < level for j in (i-1, i, i, i+1)) for i in A]
        means.append(F(sum(exit_count), 4*len(A)))
        spreads.append(F(sum(min(x, y) for x in exit_count for y in exit_count),
                         4*len(A)**2))
    assert min(spreads) == F(1, m*m)
    assert min(means) == F(1, 2*m)
    assert rayleigh >= min(spreads)/8
    assert rayleigh < min(means)/8  # planted unsquared mean in (3)
    # m lazy steps are a centered binomial with 2m fair trials.
    d = F(sum(comb(2*m, j)*abs(j-m) for j in range(2*m+1)), m*4**m)
    assert d*d <= F(1, 2*m)
    return float(m*min(spreads)), float(d), float(rayleigh)


if __name__ == "__main__":
    finite_levels()
    strides()
    print("m, bit m*S, cycle m*S, cycle escape, tent Rayleigh cost")
    for m in (64, 128):
        print(m, bit(m), *cycle(m))

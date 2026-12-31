"""Test the two transfer scales on finite symmetric kernels.

Direct sums use counting measure. For the product chain, group the
entries in a row by Hamming distance. This evaluates an operator norm
without diagonalizing the exponentially large inflated kernel.
These are auxiliary models, without Wilson or continuum assumptions.
"""
from decimal import Decimal as R, localcontext
from fractions import Fraction as F
from itertools import product
from math import comb
from random import Random
from resource import RUSAGE_SELF, getrusage


def dec(x):
    return R(x.numerator) / x.denominator


def edge(d, length, seed):
    rng = Random(seed)
    states = range(d)
    entries = {(a, b): rng.randint(1, 10) for a, b in product(states, repeat=2)}
    transfer = [[F(entries[min(a, b), max(a, b)], 6*d) for b in states] for a in states]
    f = [F(rng.randint(1, 10), 20) for _ in states]
    k = 4*length
    power = [[[F(i == j) for j in states] for i in states]]
    for _ in range(2*k+4):
        power.append([[sum(power[-1][i][w]*transfer[w][j] for w in states)
                       for j in states] for i in states])
    v = [[sum(row[j]*f[j] for j in states) for row in matrix] for matrix in power]
    mass = [sum(g[j]*f[j] for j in states) for g in v]
    variation = sum(abs(power[k][x][y]-power[k+2][x][y])*f[x]*f[y]
                    for x, y in product(states, repeat=2))

    def entropy(i):
        return sum(dec(f[x]*power[i][x][u]*v[k-i][u]) *
                   dec(power[i][x][u]/(f[x]*v[k-i][u])).ln()
                   for x, u in product(states, repeat=2))

    for i in range(length, 3*length):
        s = t = error = reduced = F(0)
        ent = R(0)
        for x, u in product(states, repeat=2):
            delta = F(0)
            for w in states:
                h = f[x]*transfer[u][w]
                a = h*power[i][x][u]*v[k-i-1][w]
                b = h*power[i+1][x][w]*v[k-i][u]
                s += a
                t += b
                error += abs(a-b)
                delta += a-b
                ent += dec(a)*dec(a/b).ln() + dec(b-a)
            assert delta == f[x]*v[k-i][u]*(power[i][x][u]-power[i+2][x][u])
            reduced += abs(delta)
        assert variation <= reduced <= error
        assert s == mass[k] and t == mass[k+2]
        assert abs(ent-entropy(i)+entropy(i+1)-dec(t-s)) < R("1e-40")
        assert dec(error**2) <= 2*dec(s+t)*ent + R("1e-40")
    assert length*(mass[k+2]-mass[k]) <= max(mass[::2])
    print("edge", seed, d, length, float(variation))
    assert getrusage(RUSAGE_SELF).ru_maxrss < 2_000_000_000


def cube(dim, length, z, n, damping):
    # The eigenvalues of one binary symmetric channel are 1 and lam.
    k = 4*length+2
    period = 12*n*k
    lam = (-R(damping)/k).exp()
    bulk = (1+lam**period).ln()*dim / period

    def mass(i):
        return (-i*bulk).exp()

    def log_hs(i):
        return dim*(1+lam**(2*i)).ln() - 2*i*bulk

    def row(i):
        p = (1-lam**i)/2
        return [mass(i)*comb(dim, j)*p**j*(1-p)**(dim-j) for j in range(dim+1)]

    old, new = row(k-2), row(k)
    tol = R("1e-40")
    assert abs(sum(new)-mass(k)) < tol
    log_b, log_e = log_hs(length), log_hs(n*k)
    assert log_b >= log_e >= -tol
    assert z*z*max(R(1), log_b) <= length
    for i, values in ((k-2, old), (k, new)):
        hs = sum(x*x/comb(dim, j) for j, x in enumerate(values)) * 2**dim
        assert abs(hs.ln()-log_hs(i)) < tol
    variation = sum(abs(y-x) for x, y in zip(old, new))
    # For a symmetric nonnegative matrix with constant row sum the
    # constant vector attains the operator norm by the row sum bound.
    expanded = sum(min(x, y)+z*(y-min(x, y)) for x, y in zip(old, new))
    assert z*variation <= 14*(log_e/n).exp()
    assert expanded**n <= 60**n*log_e.exp()
    print("cube", dim, length, z, n, damping, "log B", float(log_b),
          "log E", float(log_e), "inflated norm", float(expanded))
    assert getrusage(RUSAGE_SELF).ru_maxrss < 2_000_000_000


if __name__ == "__main__":
    with localcontext() as ctx:
        ctx.prec = 60
        for seed in range(18):
            edge(2+seed % 4, 1+seed % 3, seed)
        for damping in ("0.01", "0.5", "2"):
            for n in (4, 32):
                cube(100, 2048, 4, n, damping)
                cube(1000, 16384, 4, n, damping)

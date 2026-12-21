"""Exact finite controls for RG141.  Run python3 -B -W error tensor141.py."""
from fractions import Fraction as F
from itertools import product
from math import isqrt


def transpose(a):
    return tuple(zip(*a))


def times(a, b):
    return tuple(tuple(sum(x*y for x, y in zip(r, c)) for c in transpose(b))
                 for r in a)


def add(*aa):
    return tuple(tuple(map(sum, zip(*rr))) for rr in zip(*aa))


def scale(a, v):
    return tuple(tuple(v*x for x in row) for row in a)


def identity(n):
    return tuple(tuple(F(i == j) for j in range(n)) for i in range(n))


def power(a, n):
    b = identity(len(a))
    while n:
        if n % 2:
            b = times(b, a)
        a = times(a, a)
        n //= 2
    return b


def tensor(a, b):
    return tuple(tuple(x*y for x in u for y in v) for u in a for v in b)


def trace(a):
    return sum(a[i][i] for i in range(len(a)))


def sqroot(a):
    z = F(isqrt(a.numerator), isqrt(a.denominator))
    assert z*z == a
    return z


def four(a):
    return trace(power(times(a, transpose(a)), 2))


def row_block(a, i, factor):
    return tuple(tuple(factor*x if j == i else F(0) for x in row)
                 for j, row in enumerate(a))


def table(aa, z, reverse):
    bb = [times(transpose(a), a) if reverse else times(a, transpose(a))
          for a in aa]
    return tuple(tuple(trace(times(a, b))/z for b in bb) for a in bb)


def wrong_orientation(f, target):
    # Using the same Gram twice can produce irrational values. Bound the
    # incorrect trace by rational intervals instead of rounding its inputs.
    d = [f[i][i] for i in range(len(f))]
    n = 10**40
    floor = 0
    for i, j, k, l in product(range(len(f)), repeat=4):
        part = f[i][j]*f[j][k]*f[k][l]*f[l][i]/sqroot(d[i]*d[j]*d[k]*d[l])
        floor += isqrt(n*n*part.numerator//part.denominator)
    assert floor > n*target or floor+len(f)**4 < n*target


def collision_trace(f, g):
    # Expand Tr[(G+ G-)^2] from probabilities only. Each 4-cycle is rational.
    diag = [f[i][i] for i in range(len(f))]
    v = F(0)
    for i, j, k, l in product(range(len(f)), repeat=4):
        den = sqroot(diag[i]*diag[j]*diag[k]*diag[l])
        v += sqroot(f[i][j]*g[j][k]*f[k][l]*g[l][i]/den)
    return v


def recover(a, f, g, z):
    # Choose a rational gauge for the two Grams for the high moments.
    # Changing the diagonal gauge conjugates their product.
    n = len(a)
    left = [sum(row[0]**2 for row in u) for u in a]
    right = [sqroot(z*f[i][i])/left[i] for i in range(n)]
    def gram(t, norms):
        return tuple(tuple(sqroot(z*t[i][j]/(norms[i]*norms[j]))
                           for j in range(n)) for i in range(n))
    return times(gram(f, right), gram(g, left))


def mark_check(projected):
    u = ((F(3, 4), F(1, 4)), (F(1, 4), F(3, 4)))
    v = ((F(9, 10), F(1, 10)), (F(1, 10), F(9, 10)))
    r = tensor(u, v)
    p = tensor(identity(2), ((F(1, 2),)*2,)*2) if projected else identity(4)
    assert times(p, r) == times(r, p) and times(p, p) == p
    rates = [F(i, 32) for i in (1, 2, 3, 4)]
    bad = add(*(row_block(r, i, x) for i, x in enumerate(rates)))
    good = [row_block(r, i, 1-x) for i, x in enumerate(rates)]
    assert add(bad, *good) == r
    if projected:
        assert times(bad, p) != times(p, bad)
    # Two unpadded one-step attempts and one step of padding at either end.
    pad = times(p, r)
    aa = [times(times(pad, s), times(r, pad)) for s in good]
    aa += [times(times(times(pad, bad), s), pad) for s in good]
    miss = times(times(pad, power(bad, 2)), pad)
    x = times(p, power(r, 4))
    y = add(*aa)
    assert add(y, miss) == x and transpose(y) != y
    z = trace(times(p, power(r, 16)))
    assert z == (1 + F(1, 2)**16)*(1 if projected else 1 + F(4, 5)**16)
    assert four(x) == z
    f, g = (table(aa, z, rev) for rev in (False, True))
    assert all(f[i][i] == g[i][i] for i in range(len(aa))) and f != g
    assert collision_trace(f, g) == four(y)/z
    wrong_orientation(f, four(y)/z)
    h = recover(aa, f, g, z)
    yy = times(y, transpose(y))
    assert all(trace(power(h, j)) == trace(power(yy, j)) for j in range(1, 9))
    assert trace(power(h, 4))/z**2 < trace(power(x, 8))/z**2 <= 1
    for ell in range(1, 9):
        true_heat = trace(power(x, 2*ell))
        trunc = trace(power(h, ell))
        assert (1-3*max(rates)**2)**(2*ell)*true_heat <= trunc <= true_heat
        ordinary = trace(power(r, 8*ell))
        missing = trace(power(times(miss, transpose(miss)), ell))
        assert missing <= max(rates)**(4*ell)*ordinary
    # No independence of a sampled magnetic label and its sign.
    weights = [F(8), F(3), F(1)]
    signs = [1, 1, -1]
    mean = sum(a*b for a, b in zip(weights, signs))/sum(weights)
    pi0 = weights[0]/sum(weights)
    assert mean/pi0 == F(5, 4) and mean != F(sum(signs), len(signs))
    assert four(miss) <= max(rates)**8 * trace(power(r, 16))
    # Singular norms of the missed operator are bounded by its largest
    # absolute row/column sums. Both must be checked for a directed rule.
    assert max(sum(row) for row in miss + transpose(miss)) <= max(rates)**2
    assert sum(map(sum, f)) < 1
    assert four(y) < z  # conditioning on retained paths changes the mass
    return 'projected' if projected else 'ordinary'


def rare_check():
    for m in (64, 128, 256):
        # Rational positive Perron vector, rare mass = tiny^2.
        t = F(1, 2**m)
        main, tiny = (1-t*t)/(1+t*t), 2*t/(1+t*t)
        omega = ((main,), (tiny,))
        top = times(omega, transpose(omega))
        rest = add(identity(2), scale(top, -1))
        for rate in (1-F(1, m*m), F(m, m+10)):
            r = add(top, scale(rest, rate))
            x = power(r, m//4)
            assert four(x) == 1+rate**m
            assert times(x, rest) == scale(rest, rate**(m//4))
            assert times(top, x) == top
            if rate == F(m, m+10):
                assert 1/four(x) > F(625, 626)
            else:
                assert rate**m >= 1-F(1, m) and 1/four(x) < F(51, 100)
        assert tiny*tiny <= 4*t*t
    # Identical copies of the same failure indicator miss the exponent.
    assert F(1, 4) > F(1, 4)**4


if __name__ == '__main__':
    assert __debug__
    print('RG141 reflected traces and projection', mark_check(False), mark_check(True))
    rare_check()
    print('RG141 rare and massive controls, failure product and wrong-order test passed')

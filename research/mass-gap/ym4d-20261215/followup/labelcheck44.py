"""Finite controls for DL44. Exact probabilities, no Wilson sampling."""
from fractions import Fraction as F
from itertools import product
from math import prod


def overlap_control():
    # Orbit kernel values on one representative, no independent-bit structure.
    v = [F(t) for t in (11, 2, 5, 1, 7, 8, 4, 3)]
    norm = sum(t*t for t in v)
    p = [t*t / norm for t in v]
    q = [sum(v[x]*v[x ^ y] for x in range(8))/norm for y in range(8)]
    # Invert the displacement table via the half-period Fourier amplitudes.
    for e in range(8):
        sign = [(-1)**((e & y).bit_count()) for y in range(8)]
        assert sum(a*b for a, b in zip(sign, q)) == sum(a*b for a, b in zip(sign, v))**2/norm
    h, d = 1-max(p), sum(q[1:])
    assert 2*h <= d and max(0, d-7*h)**2 <= 28*h
    assert q[1] != sum(p[x]*p[x ^ 1] for x in range(8))
    print("orbit h", h, "sum of nonzero overlaps", d)


def rare(d):
    # Even block is the projection onto constants. Odd block is rank one.
    w, v = [1-d, d], [1-d*d, F(1, 2)]
    m, ell = sum(a*b for a, b in zip(w, v)), sum(a*b*b for a, b in zip(w, v))
    loss = 1-ell
    assert d/2 < loss < 2*d
    def step(row, bit, k):
        if k == 0:
            return [z*(1-bit) for z in row]
        # This formula uses a whole lag, including unobserved intermediates.
        return [w[j] * sum(row[i]*(1+(-1)**bit * v[i]*v[j]*ell**(k-1))
                           for i in range(2))/2 for j in range(2)]
    def law(word, gaps):
        r = w
        for y, k in zip(word, gaps):
            r = step(r, y, k)
        return sum(r)
    def tv(gaps):
        words = list(product((0, 1), repeat=len(gaps)))
        marginal = [[law([y], [k]) for y in (0, 1)] for k in gaps]
        a = [law(word, gaps) for word in words]
        b = [prod(dist[y] for dist, y in zip(marginal, word)) for word in words]
        assert sum(a) == sum(b) == 1
        return sum(abs(x-y) for x, y in zip(a, b))/2
    exact = tv([1, 1])
    assert exact == m*m*(ell-m*m)/2
    assert d/16 <= exact <= d
    assert tv([1, 0, 1]) == exact
    # A genuine rapid reversal, with hidden environment A,B,A.
    flip_twice = w[0]**2 * w[1] * ((1-v[0]*v[1])/2)**2
    assert law([1, 1], [1, 1]) >= flip_twice >= d/32
    assert law([1], [1])**2 < flip_twice
    # Raw one-step excess over the best charged loss. Lazy perturbation
    # keeps every eigenvalue positive and preserves the relative loss.
    assert law([1], [1])-loss/2 == (ell-m*m)/2
    c = F(2, 3)
    def lazy_step(row, bit):
        return [c*x+(1-c)*(1-bit)*z for x, z in zip(step(row, bit, 1), row)]
    lazy_one = sum(lazy_step(w, 1))
    lazy_two = sum(lazy_step(lazy_step(w, 1), 1))
    assert lazy_one-c*loss/2 == c*(ell-m*m)/2
    assert 2*(lazy_two-lazy_one**2) == c*c*exact
    # Each omitted double reversal contributes two to the count excess.
    assert 2*law([1], [1])-law([1], [2]) == 2*law([1, 1], [1, 1])
    gaps = [1, 3, 17, 2, 18]
    record = tv(gaps)
    assert 0 < record < len(gaps)*loss
    print("rare", d, "TV2/d %.6f" % (exact/d), "irregular TV/d %.6f" % (record/d))


if __name__ == '__main__':
    overlap_control()
    for scale in (64, 256, 1024):
        rare(F(1, scale))

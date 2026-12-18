"""Exact, small controls for SG65. No sampling or physical rate estimate."""

from fractions import Fraction as F
from itertools import product
from math import prod
import resource
import sys

assert __debug__
pm = (1, -1)


def qmul(x, y):
    # Signed integers encode 1,i,j,k in the quaternion group, in that order.
    table = ((1, 2, 3, 4), (2, -1, 4, -3), (3, -4, -1, 2), (4, 3, -2, -1))
    return (1 if x*y > 0 else -1)*table[abs(x)-1][abs(y)-1]


def inv(x):
    return x if abs(x) == 1 else -x


def tr(x):
    return x if abs(x) == 1 else 0


def face(x):
    return tr(qmul(qmul(x[0], x[1]), inv(qmul(x[3], x[2]))))


def four_links():
    # beta = log 2, unnormalized weights multiplied by 2.
    group = tuple(i*s for i in range(1, 5) for s in pm)
    dot = {(x, a): tr(qmul(x, inv(a))) for x in group for a in group}
    total = sum(2**(1+dot[x, 1]) for x in group)
    r = F(sum(x*2**(1+dot[x, 1]) for x in pm), total)
    assert r == F(3, 17)
    # Two opposite holonomies, transported in unrelated frames.
    g = (2, -3, 4, 2)
    y = (2, 3, 1, 4)
    assert face(y) == 1
    for sig in pm:
        b = (sig*y[0], *y[1:])
        a = tuple(qmul(qmul(g[i], b[j]), inv(g[k])) for j, (i, k) in
                  enumerate(((0, 1), (1, 2), (3, 2), (0, 3))))
        assert face(a) == sig
        num = den = wrong = 0
        for x in product(group, repeat=4):
            raw = 2**(4+sum(dot[u, v] for u, v in zip(x, a)))
            # One spatial face and four incoming terms.
            w = 2**(5+face(x)+sum(dot[u, 1] for u in x))
            den += raw*w
            num += raw*face(x)
            wrong += raw*w*face(x)
        assert num == sig*total**4*r**4
        assert wrong > 0  # Omitting W^{-1} loses the negative sign.
        print("orientation", sig, "corrected mean", F(num, den),
              "uncorrected", F(wrong, den))


def cyclic():
    # Enumerate maps, not only permutations. Input (-) uses the second slot.
    for n in (4, 5, 6):
        bad = 0
        for maps in product(tuple(product(pm, repeat=2)), repeat=n):
            ans = set()
            for init in pm:
                v = init
                parity = 1
                for f in maps:
                    v = f[v == -1]
                    parity *= v
                if v == init:
                    ans.add(parity)
            bad += len(ans) > 1
        assert bad == (2**(n-1) if n % 2 else 0)
        print("period", n, "ambiguous products", bad)


def sign_masses(k):
    # Small rows, two dissimilar spatial coordinates, integrated separately.
    # Independent check of the determinant expansion by enumerating sign paths.
    n = 4
    states = tuple(product((0, 1), repeat=2))
    seen = tuple(product(range(len(k)), repeat=2))
    u = ((3, 1), (1, 2))
    rows = tuple(product((0, 1), repeat=n))
    def part(mat, length):
        return sum(prod(mat[x[t-1]][x[t]] for t in range(length))
                   for x in product(range(len(mat)), repeat=length))
    def mass(mat, x, y, swap):
        return mat[x[0]][y[swap]]*mat[x[1]][y[1-swap]]
    # One independent, hidden coordinate summed out. One observed coordinate.
    plus = minus = absolute = 0
    with_early_abs = 0
    for x in product(seen, repeat=n):
        straight = crossed = 0
        for signs in rows:
            parity = sum(signs) % 2
            hidden = part(u, 2*n) if parity else part(u, n)**2
            wt = hidden*prod(mass(k, x[t-1], x[t], signs[t]) for t in range(n))
            if parity:
                crossed += wt
            else:
                straight += wt
        plus += straight
        minus += crossed
        absolute += abs(straight-crossed)
        for z in product(states, repeat=n):
            value = prod(mass(k, x[t-1], x[t], 0)*mass(u, z[t-1], z[t], 0)
                         - mass(k, x[t-1], x[t], 1)*mass(u, z[t-1], z[t], 1)
                         for t in range(n))
            with_early_abs += abs(value)
    assert plus == 2**(n-1)*(part(k, n)*part(u, n))**2
    assert minus == 2**(n-1)*part(k, 2*n)*part(u, 2*n)
    if len(k) == 2:
        assert plus-minus == absolute
    else:
        assert plus-minus < absolute
    assert absolute < with_early_abs < plus+minus
    print("signed, projected absolute, full absolute, total", plus-minus,
          absolute, with_early_abs, plus+minus)


if __name__ == "__main__":
    four_links()
    cyclic()
    sign_masses(((4, 1), (1, 3)))
    sign_masses(((4, 1, 1), (1, 4, 1), (1, 1, 4)))
    peak = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    assert peak * (1 if sys.platform == "darwin" else 1024) < 2_000_000_000
